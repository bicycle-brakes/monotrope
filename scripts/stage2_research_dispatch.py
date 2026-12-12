"""Cancellable stage dispatcher with provider-wide queues for the research swarm.

Pure orchestration: no model knowledge, no network and no file writes. The caller
supplies the gate (declaration validation plus exact-prompt leak check, one prompt
per call) and a launcher that starts a child with ``start_new_session=True``. The
dispatcher owns queueing, deadlines, timeout, cancellation and reaping, and returns
immutable results plus audit records; only the caller writes research.
"""

from __future__ import annotations

import contextlib
import os
import signal
import subprocess
import threading
import time
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

PER_PROVIDER_LIMIT = 4
TICK = 0.05

OUTCOMES = ("ok", "failed", "timed-out", "cancelled", "not-started-deadline", "refused")


@dataclass(frozen=True)
class Slot:
    """One planned call. ``identity`` carries run id, input state, role, topic, endpoint, model."""

    slot_id: str
    provider: str
    required: bool
    order: tuple
    role_allowance: float
    identity: dict
    prompt: str
    payload: Any = None


@dataclass(frozen=True)
class GateVerdict:
    blocked: bool
    record: Any = None
    skip_reason: str | None = None


@dataclass(frozen=True)
class SlotResult:
    slot_id: str
    identity: dict
    required: bool
    outcome: str
    started: bool
    returncode: int | None
    stdout: str
    stderr: str
    gate_record: Any
    allowance: float | None


@dataclass(frozen=True)
class DispatchResult:
    results: tuple
    audit_records: tuple
    exit_code: int
    stopped: bool = field(default=False)
    reason: str | None = field(default=None)
    detail: str | None = field(default=None)


def _own_group(proc):
    """Find the child's own process group, including descendants of an already reaped leader."""
    try:
        return os.getpgid(proc.pid) == proc.pid and proc.pid != os.getpgrp()
    except ProcessLookupError:
        # The leader may already have been reaped while descendants retain its PGID.
        # A live group with this id cannot be reassigned to a different leader.
        if proc.pid != os.getpgrp():
            try:
                os.killpg(proc.pid, 0)
                return True
            except (ProcessLookupError, PermissionError):
                pass
        return False
    except PermissionError:
        return False


def _signal_child(proc, sig, group):
    """Signal the child's group when it has one, otherwise the child process itself."""
    with contextlib.suppress(ProcessLookupError, PermissionError):
        if group:
            os.killpg(proc.pid, sig)
        else:
            proc.send_signal(sig)


def _stop_and_reap(proc, grace):
    """Terminate the child (its whole group when it has one), kill after the grace, reap."""
    group = _own_group(proc)
    _signal_child(proc, signal.SIGTERM, group)
    leader_exited = True
    try:
        proc.wait(timeout=grace)
    except subprocess.TimeoutExpired:
        leader_exited = False
    # After the grace the whole launched group is killed, also when the leader already exited on
    # SIGTERM: a descendant that ignores SIGTERM must not outlive a cancellation (F-34). A group
    # with no member left makes the call a no-op.
    if group or not leader_exited:
        _signal_child(proc, signal.SIGKILL, group)
    if not leader_exited:
        try:
            proc.wait(timeout=max(grace, 5.0))
        except subprocess.TimeoutExpired:  # pragma: no cover - SIGKILL was sent to a live child
            return "", ""
    try:
        return proc.communicate(timeout=max(grace, 1.0))
    except subprocess.TimeoutExpired:
        return "", ""


def _text(value):
    if value is None:
        return ""
    return value if isinstance(value, str) else value.decode("utf-8", "replace")


def dispatch(
    slots,
    *,
    gate: Callable[[Slot], GateVerdict],
    launcher: Callable[[Slot, float], Any],
    audit: Callable[[Slot, GateVerdict], None] | None = None,
    on_terminal: Callable[[Slot, SlotResult], None] | None = None,
    stop: threading.Event | None = None,
    deadline: float | None = None,
    reserve: float = 0.0,
    clock: Callable[[], float] = time.monotonic,
    per_provider_limit: int = PER_PROVIDER_LIMIT,
    grace: float = 2.0,
) -> DispatchResult:
    """Run one stage. Each slot ends with exactly one terminal outcome.

    ``on_terminal(slot, result)`` is called once per slot, in the thread that set the outcome and
    before that thread takes its next slot (launched, cancelled, refused and not-started slots
    alike). An exception from it, or from ``audit`` carrying a ``stage_stop_reason`` attribute,
    is a stage stop without a security refusal: queued slots are cancelled, running children
    are stopped and reaped with their output kept, no further callback runs (the store it
    writes to is the thing that failed) and the exit code is 1 unless a security refusal makes
    it 2. The dispatcher knows nothing about what the callbacks write.
    """
    stop = stop if stop is not None else threading.Event()
    ordered = sorted(slots, key=lambda s: (not s.required, s.order))
    queues: dict[str, deque] = {}
    for slot in ordered:
        queues.setdefault(slot.provider, deque()).append(slot)
    gate_lock = threading.Lock()
    results: dict[str, SlotResult] = {}
    sequence: list[str] = []
    security = threading.Event()
    failure: list = []  # the first (reason, detail) of a failed callback
    pending = threading.local()

    def finish(slot, outcome, *, started=False, rc=None, out="", err="", record=None, allowance=None):
        results[slot.slot_id] = SlotResult(
            slot.slot_id, dict(slot.identity), slot.required, outcome, started, rc, out, err, record, allowance
        )
        if not hasattr(pending, "slots"):
            pending.slots = []
        pending.slots.append(slot)

    failure_lock = threading.Lock()
    reported: set[str] = set()

    def stage_stop(exc):
        with failure_lock:
            if not failure:
                reason = getattr(exc, "stage_stop_reason", None) or "state-store-unwritable"
                failure.append((reason, f"{type(exc).__name__}: {exc}"))
        stop.set()

    def report_terminal():
        """Run the callback for each outcome this thread just set, before it takes another slot."""
        slots, pending.slots = getattr(pending, "slots", []), []
        for slot in slots:
            if slot.slot_id in reported:
                continue
            reported.add(slot.slot_id)
            if on_terminal is None or failure:
                continue
            try:
                on_terminal(slot, results[slot.slot_id])
            except Exception as exc:
                stage_stop(exc)

    def remaining():
        return None if deadline is None else deadline - reserve - clock()

    def out_of_time():
        left = remaining()
        return left is not None and left <= 0

    def launch_next(queue):
        """Pop, gate, audit and launch under the one lock; return (slot, proc, allowance) or None."""
        with gate_lock:
            if not queue:
                return "done"
            # Required-first holds across providers (F-54): a free slot waits until every
            # required slot of every provider has been taken from its queue.
            if not queue[0].required and any(q and q[0].required for q in queues.values()):
                return "wait"
            slot = queue.popleft()
            sequence.append(slot.slot_id)
            if stop.is_set():
                finish(slot, "cancelled")
                return None
            if out_of_time():
                finish(slot, "not-started-deadline")
                return None
            try:
                verdict = gate(slot)
            except Exception as exc:  # fail closed: an unreadable gate is a refusal
                verdict = GateVerdict(blocked=True, record={"error": f"{type(exc).__name__}: {exc}"})
            if verdict.skip_reason is not None:
                finish(slot, "cancelled", err=verdict.skip_reason, record=verdict.record)
                return None
            if verdict.blocked:
                security.set()
                stop.set()
                finish(slot, "refused", record=verdict.record)
                return None
            if audit is not None:
                try:
                    audit(slot, verdict)
                except Exception as exc:  # an unauditable call must not start
                    if getattr(exc, "stage_stop_reason", None):  # the state store, not a security refusal
                        stage_stop(exc)
                        finish(slot, "cancelled", record=verdict.record)
                        return None
                    security.set()
                    stop.set()
                    finish(slot, "refused", record={"audit_error": f"{type(exc).__name__}: {exc}"})
                    return None
            if stop.is_set():
                finish(slot, "cancelled", record=verdict.record)
                return None
            if out_of_time():
                finish(slot, "not-started-deadline", record=verdict.record)
                return None
            left = remaining()
            allowance = slot.role_allowance if left is None else min(slot.role_allowance, left)
            try:
                proc = launcher(slot, allowance)
            except Exception as exc:
                finish(slot, "failed", record=verdict.record, err=f"launch failed: {exc}", allowance=allowance)
                return None
            return slot, proc, allowance, verdict.record

    def supervise(slot, proc, allowance, record):
        def finish_exited(out, err):
            rc = proc.returncode
            finish(
                slot,
                "ok" if rc == 0 else "failed",
                started=True,
                rc=rc,
                out=_text(out),
                err=_text(err),
                record=record,
                allowance=allowance,
            )

        began = clock()
        while True:
            try:
                out, err = proc.communicate(timeout=TICK)
                finish_exited(out, err)
                return
            except subprocess.TimeoutExpired:
                pass
            cancelled = stop.is_set()
            if cancelled or clock() - began >= allowance:
                # A child that had already exited when the stop is observed keeps its own outcome,
                # provided its output closes within one more tick; nothing is signalled then.
                if cancelled and proc.poll() is not None:
                    try:
                        out, err = proc.communicate(timeout=TICK)
                    except subprocess.TimeoutExpired:
                        pass
                    else:
                        finish_exited(out, err)
                        return
                out, err = _stop_and_reap(proc, grace)
                finish(
                    slot,
                    "cancelled" if cancelled else "timed-out",
                    started=True,
                    rc=proc.returncode,
                    out=_text(out),
                    err=_text(err),
                    record=record,
                    allowance=allowance,
                )
                return

    def worker(queue):
        while True:
            launched = launch_next(queue)
            report_terminal()
            if launched == "done":
                return
            if launched == "wait":
                time.sleep(0.01)
                continue
            if launched is not None:
                try:
                    supervise(*launched)
                    report_terminal()
                except Exception as exc:
                    slot, proc, allowance, record = launched
                    out, err = _stop_and_reap(proc, grace)
                    finish(
                        slot,
                        "failed",
                        started=True,
                        rc=proc.returncode,
                        out=_text(out),
                        err=_text(err) + f"\nsupervision failed: {type(exc).__name__}: {exc}",
                        record=record,
                        allowance=allowance,
                    )
                    report_terminal()

    # Workers report completion through a semaphore, not Thread.join: CPython 3.12 marks a thread stopped
    # when an interrupt lands inside join(), so a later join() would return while the worker still runs (F-57).
    finished = threading.Semaphore(0)

    def run_worker(queue: deque) -> None:
        try:
            worker(queue)
        finally:
            finished.release()

    started = 0
    waited = 0
    try:
        for queue in queues.values():
            for _ in range(max(1, min(per_provider_limit, len(queue)))):
                threading.Thread(target=run_worker, args=(queue,), daemon=True).start()
                started += 1
        while waited < started:
            finished.acquire()
            waited += 1
    except BaseException:
        # An interrupt (Ctrl-C) must not leave model children running (F-57): stop the stage so each
        # worker reaps its child, wait for them with a bound, then let the interrupt continue.
        stop.set()
        patience = time.monotonic() + 2 * max(grace, 5.0) + 10.0
        while waited < started:
            if not finished.acquire(timeout=max(0.0, patience - time.monotonic())):
                break
            waited += 1
        raise

    # Final guard: a worker lost to an unexpected error never leaves a slot without an outcome.
    for slot in ordered:
        if slot.slot_id not in results:
            finish(slot, "failed" if slot.slot_id in sequence else "cancelled", err="worker lost before an outcome")
            if slot.slot_id in sequence:
                security.set()
    for slot in ordered:
        if slot.slot_id not in sequence:
            sequence.append(slot.slot_id)
    report_terminal()
    ordered_results = tuple(results[sid] for sid in sequence)
    records = tuple(
        {
            "slot_id": r.slot_id,
            **r.identity,
            "required": r.required,
            "leak_check": r.gate_record,
            "outcome": r.outcome,
            "started": r.started,
            "returncode": r.returncode,
        }
        for r in ordered_results
    )
    if security.is_set():
        code = 2
    elif failure or any(r.required and r.outcome != "ok" for r in ordered_results):
        code = 1
    else:
        code = 0
    reason, detail = failure[0] if failure else (None, None)
    return DispatchResult(ordered_results, records, code, stop.is_set(), reason, detail)
