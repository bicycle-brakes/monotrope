---
title: "Decisions — central-model-pi-changes"
class: feature
status: draft
implementation_status: none
date: 2026-12-18
created: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-dra6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — central-model-pi-changes

All five questions were answered by the maintainer on 2026-12-18, and so was
the ADR question: "no" (`decisions/answers/central-model-pi-changes/adr.yaml`).
His word for the whole change, the same day: "Bitte einfach halten, keine
Extra-Komplexität". Every measurement they cite
stands in `research.md` (read on `origin/main` `a751dbb79`, 2026-12-18).

The ADR question of this feature is not a record here. The first draft
proposed "yes" (an amendment of ADR 0019). The maintainer answered no on
2026-12-18, verbatim: "Nein — ADR 0019 bleibt im Kern unverändert (Pi bleibt
lokal gepinnt und offline getestet; nur der Vertragstest prüft keine konkreten
Live-Modell-IDs mehr im Pi-Bundle). Reicht in Spec und Code." It is recorded
with `python3 scripts/harness.py decide adr`; the spec claims no ADR file.

## Q-1 · One file, or two files with one clear split

asked: 2026-12-18
answer: 'Wähle Option 1 (ggf. mit dem kurzen Zusatz: „1 – und mittelfristig die 10 Stellen innerhalb von model-endpoints.yaml abbauen, sodass Sitze/Pools nur noch in model-registry.yaml stehen.“).' (dialog, 2026-12-18, relayed by the orchestrating session; option 1 is option A as shown)
answered_by: maintainer
status: answered
context: |
  Topic: what "central" means for models: one file that holds everything, or the two existing files with one rule for what goes where.
  Intention: you asked on 2026-12-18 to change models and Pi versions "leicht und einfach zentral". Before a command can write a model in "the one place", the place must be named.
  Today: two files. `model-endpoints.yaml` (910 lines) says what may be called: endpoints, each Go model's data terms with dates, the Go address. `model-registry.yaml` (313 lines) says who does which step. The split is not clean: three seat blocks (review loop, research swarm, spec review) still sit in the first file, so one paid Go model stands in ten places of it (measured for `hy4-flash`). The runner does not read the registry at all yet; its routes are constants in `scripts/stage2.py`. The Pi version has its own source, `tools/pi/package.json`, because npm installs from it. Your earlier answers point the same way as the recommendation: the registry change (2026-12-07, Q-40 of model-registry-core) kept the two files, and the central-configuration bead (coding-harness-twvx, 2026-11-10) moves all such files into one directory later.
  Repository change: with the recommendation, a model's definition (its wire API, the protocol Pi speaks to it) becomes a field of its record in `model-endpoints.yaml`; the seat blocks move to `model-registry.yaml` in a later slice; the commands of this change hide the two files behind one call. With option B, one new file replaces both and every reader, test and ADR reference moves.
  Architecture change: with the recommendation none; the rule "admission and terms in one file, seats and routes in the other" is written down once. With option B, a break of the declaration both readers use, and the change becomes `architectural`.
  Options:
    A (recommended): two files, one split. `model-endpoints.yaml`: what may be called (endpoint, model definition, terms, purposes, address). `model-registry.yaml`: who sits where (steps, seats, pools, counts). `tools/pi/package.json`: the Pi version. One command per kind of change writes all of them. Downside: "central" is one command and one check, not one file; until the seat blocks have moved, a model still stands in several places of the first file.
    B: one new file for models, seats and the Pi version. Downside: a large move of files that are both held, which collides with the parked registry slice (bead coding-harness-psfl) and anticipates the central-configuration bead; Ember waits for it.
  Question: Ja (A: two files with the split above), or B?

In the context of a requirement to change models and Pi versions centrally, facing two declaration files whose split is not clean, we decided to keep two files with one split (`model-endpoints.yaml`: what may be called; `model-registry.yaml`: who sits where; `tools/pi/package.json`: the Pi version) and, in the medium term, to remove the ten places inside `model-endpoints.yaml` so that seats and pools stand only in `model-registry.yaml`, to achieve one place per kind of fact behind one command, accepting that "central" is one command and one check, not one file, and that until the seat blocks have moved a model still stands in several places of the first file. — 2026-12-18

## Q-2 · A definition held in the repository may stand in for the one Pi ships

asked: 2026-12-18
answer: |
  Nein zur strengen Kopie, Ja zum Wegfall des Pi-Pakets als Modellquelle: 1. Der Vertragstest prüft nicht mehr konkrete Modell-IDs im ausgelieferten Pi-Paket (sondern nur das Pi-Protokoll / den Katalog-Lader offline gegen ein Fixture). 2. Keine vollständige pi.dev-Kopie im Repo, die bei harmlosen Feld-Änderungen (cost, contextWindow, name, Pfad auf opencode.ai) Modelle überspringt. 3. Sicherheitsgrenze bleibt stage2_go.py + model-endpoints.yaml: Im Repo stehen nur erlaubter Host (opencode.ai), zugelassene Modell-ID und Datenbedingungen; technische Aufrufdaten kommen frisch aus dem Live-Katalog. Übersprungen wird nur bei fremdem Host, fehlender Zulassung, nicht unterstütztem Protokoll oder wenn das Modell im Live-Katalog verschwunden ist. (Maximal: nur api + Host prüfen, nie den ganzen Eintrag.)
answered_by: maintainer
status: answered
context: |
  Topic: what proves that the runner may call a Go model with a given protocol at a given address: the file the pinned Pi package ships, or a checked record in this repository.
  Intention: Ember (`muse-ember-1.1`) cannot be admitted today, and no Pi update can change that. The newest Pi, 1.10.0 of 2026-12-11, ships only the dead id `muse-ember-1.1-free`; the provider renamed the model on 2026-12-16 (both package files read on 2026-12-18).
  Today: an offline test (`test_real_opencode_provider_contracts`, part of the Pi contract suite) demands for every admitted paid Go model an exact definition inside the installed Pi package. Its purpose, as its change of 2026-11-06 wrote it, is that no model runs on a protocol the real Pi was never exercised on. The runner itself does not use the package for this: every run fetches the Go catalog fresh, checks each row against the admitted address, and refuses a model the fresh catalog lacks. So the test asks for something the runner does not need, and it blocked pull request 591.
  Repository change: with the recommendation, a Go model's record states its wire API; the contract checks the record instead of the package: the API must be one of the measured ones (those the real pinned Pi completes natively in the offline suite), and the real pinned Pi must resolve the declared definition offline. The record carries a dated measurement, the day a fresh catalog row and a runner probe confirmed it. At a run, a fresh row that disagrees with the record (other API, other base path) skips the model with a notice. Where the package does ship the id, a disagreement between package and record stays red. The same check closes a gap: today the review loop lets a model run on an unmeasured API with only a notice.
  Architecture change: the proof of a model's definition moves from the pinned package to the declaration plus the run's own fresh catalog. ADR 0019 (the runner owns its pinned Pi and measures it with offline contracts) gets a dated amendment saying so; its other contracts are untouched.
  Options:
    A (recommended): the repository-held, checked definition counts. Downside: the offline suite no longer shows that the pinned package knows each id by itself; a mistyped id or a model the provider withdrew is found at the probe before a run, not in CI.
    B: keep the rule and wait for a Pi release that ships `muse-ember-1.1`. Downside: no such release exists, nobody here controls when one comes, and every future rename at the provider repeats this.
    C: keep the rule and name single exempt ids in the test. Downside: a list of exceptions in a test file, edited for every new model, which is the "hin und her" you asked to end.
  Question: Ja (A: the checked record counts, ADR 0019 is amended), or B or C?

Recorded on 2026-12-18 as relayed by the orchestrating session: the maintainer
first asked back ("gibt es eine zentrale und zuverlässige quelle für diese
infos?") and then pasted the text above as his answer. His reasons in the same
paste, as relayed: a strict copy would switch models off overnight on any
harmless pi.dev field change until a pull request merges, and the address
policy in `scripts/stage2_go.py` already blocks foreign hosts. The answer
takes option A's direction and narrows it: the record gains no copy of the
catalog entry and no dated measurement per model; the context above still
shows the wider form that was asked.

In the context of a Go model the provider serves and no Pi release ships, facing an offline contract that demands each admitted id inside the pinned Pi package, we decided that the Pi package is no longer the source of model definitions: the contract checks the Pi protocol and the catalog loader offline against a fixture and no concrete model id in the shipped package; the repository holds only the admitted host, the admitted model id and its data terms, and the technical call data come fresh from the live catalog; a model is skipped only for a foreign host, a missing admission, an unsupported protocol or its absence from the live catalog, checking at most the wire API and the host and never the whole entry, to achieve admission of a served model without a Pi move and without models switching off on a harmless catalog field change, accepting that the offline suite no longer shows that the pinned package knows each id by itself, so a mistyped id or a model the provider withdrew is found at the probe before a run, not in CI. — 2026-12-18

## Q-3 · What a lean pull request may contain, and whether a Pi move is one

asked: 2026-12-18
answer: "Grenze wie beschrieben, mit Pi (Empfohlen)" (dialog, 2026-12-18, relayed by the orchestrating session; option A as shown)
answered_by: maintainer
status: answered
context: |
  Topic: the limits of the short way you agreed to on 2026-12-15 ("Ja, kurzer Weg": admission check, one probe call, the fast tests, your merge; no review loop, no phase 6; a gate checks that no code is touched).
  Intention: the short way needs an exact border before a gate can enforce it, and its rule text changes `AGENTS.md` and `docs/WORKFLOW.md`, which are yours; so the path itself arrives as a decision pull request.
  Today: every model or Pi change is a change folder with bead, spec, review loop and phase 6. Measured: admitting `hy4-flash` took 4 commits over two days for one file; the last Pi move took 65 commits, 11 answered questions and four spec-review rounds for a two-command version change.
  Repository change: with the recommendation, a pull request is lean when a command of this change wrote it and it touches nothing but `model-endpoints.yaml`, `model-registry.yaml`, `tools/pi/package.json` and its lock file. It has no bead, no spec, no review loop and no phase 6; you merge every one. It may: admit a model on an endpoint that is already admitted, with terms no worse than the worst you already accepted there (30 days retention, no training) and a wire API that is already measured; strike or skip a model; renew a terms reading whose terms are unchanged; change a seat or a route to an admitted model; move the Pi version when the whole contract suite passes without any test edit. It may not, and then the full way applies: a new endpoint or provider, terms that train on request data or keep it longer than 30 days, a new data class, a new wire API, a new purpose, a Pi move that needs a test or declaration edit, any code, test, prompt or rule text. CI checks in place of the review loop: the declaration validators, the admission check, the path gate, the Pi contract suite and the full test suite as on every pull request; the pull request body carries the dated terms source and the probe's job id.
  Architecture change: one new entry class of pull request beside "change" and "decision"; the merge rule (ADR 0008: your merge is the decision) is unchanged.
  Options:
    A (recommended): the border above, Pi moves included. Downside: a new Pi version runs the reviewer calls after the contract suite and CI alone, with no review of what else changed in Pi; and a model with terms inside the accepted range needs no question, only your merge.
    B: the same border, Pi moves excluded (a Pi move stays a full change). Downside: the "hin und her" stays for Pi versions, the part that cost most.
    C: lean only for strikes, skips and renewals; every new model stays a full change. Downside: a new model keeps its change folder and interview.
  Question: Ja (A), or B or C, or a changed border ("change the border to …")?

In the context of the short way agreed on 2026-12-15, facing the need for an exact border a gate can enforce, we decided that a lean pull request is one a command of this change wrote, touching only `model-endpoints.yaml`, `model-registry.yaml`, `tools/pi/package.json` and its lock, inside the border shown with the question, Pi moves included when the whole contract suite passes without a test edit, to achieve model and Pi changes without bead, spec, review loop or phase 6 and with the maintainer's merge, accepting that a new Pi version runs the reviewer calls after the contract suite and CI alone, with no review of what else changed in Pi, and that a model with terms inside the accepted range needs no question, only the merge. — 2026-12-18

## Q-4 · Model names in accepted ADRs

asked: 2026-12-18
answer: |
  Kein neues ADR und keine 10 alten ADR-Dateien anfassen. ADR 0027 (`docs/adr/0027-one-model-registry.md`) existiert schon und ergänzt die alten Routing-ADRs bereits — dort reicht ein klarer Satz: „Konkrete Modellnamen in älteren ADRs sind historische Momentaufnahmen; verbindlich ist allein model-registry.yaml / model-endpoints.yaml.“
answered_by: maintainer
status: answered
context: |
  Topic: accepted ADRs (architecture decision records under `docs/adr/`) name models; the question is what happens to those names when a model changes.
  Intention: a central change stops being central if every swap also owes an ADR edit; an ADR edit owes five answered questions whatever the size of the change.
  Today: eleven ADR files name at least one model id (measured 2026-12-18), among them 0007, 0011, 0015, 0016, 0017, 0020, 0021, 0027 and 0030. Pull request 591 amended ADR 0030, but for a rule (a fixed second seat), not for a name. Two open beads already ask this for parts: "ADR 0007, 0016 and 0017 state the routing without Codex" (coding-harness-363r.8, amend or one new ADR) and the registry's part 2 (coding-harness-1nuy, amendments of six routing ADRs).
  Repository change: with the recommendation, one new ADR states: an ADR decides roles and rules; which model fills a role stands in the declaration and changes there. The older ADRs keep their text as dated records and each gets one dated pointer line to the new ADR. After that a model swap touches no ADR. It is a late slice and does not hold up Ember.
  Architecture change: none in code; the ADR set gains the rule that a model name in an ADR is history, not a requirement.
  Options:
    A (recommended): one new ADR supersedes the naming passages; the old texts stay, each with a pointer line. Downside: a reader of an old ADR must follow the pointer to learn who runs today, and the one pull request edits about ten ADR files at once.
    B: amend each ADR so it names roles in place of models. Downside: about ten amendments of dated records, and the next ADR that names a model starts it again.
    C: leave the ADRs as they are and treat their names as history without saying so. Downside: an agent reading ADR 0011 or 0016 cannot tell a stale name from a rule, as happened with the Codex routes.
  Question: Ja (A), or B or C?

Recorded on 2026-12-18 as relayed by the orchestrating session; the answer is
the maintainer's own fourth way, none of the options A, B or C shown above,
sent with the preface "Bitte einfach halten, keine Extra-Komplexität". No
downside was shown for this way and he stated none.

In the context of model names standing in eleven accepted ADR files, facing the choice between a new ADR, amending each ADR and leaving them unmarked, we decided to write no new ADR and to touch none of the older ADR files, and to add one clear sentence to ADR 0027 (one model registry) saying that concrete model names in older ADRs are historical snapshots and that `model-registry.yaml` and `model-endpoints.yaml` alone are binding, to achieve that a model swap touches no ADR with the least possible edit, accepting no downside the maintainer stated: none was shown for this way, and the older ADR files themselves carry no pointer to that sentence. — 2026-12-18

## Q-5 · The order of the slices and the beads this change takes over

asked: 2026-12-18
answer: "1 bis 5, mit Kartenvorschlägen (Empfohlen)" (dialog, 2026-12-18, relayed by the orchestrating session; option A as shown)
answered_by: maintainer
status: answered
context: |
  Topic: in which order the parts are built, and which open beads (tracker cards) are closed or folded in so that one card carries the topic.
  Intention: Ember is waiting, and fourteen open beads touch this topic (all read on 2026-12-18; the table is in `research.md`). Without an order each of them could start a lane of its own.
  Today: bead coding-harness-dra6 carries your requirement; its child coding-harness-ykd7 (fast path) and bead coding-harness-zypf (lean catalog pull request) describe parts of it; two beads name the dead id `muse-ember-1.1-free` (coding-harness-gvgw, coding-harness-mwzv.10); the registry's second slice (coding-harness-psfl) is parked until the runner split.
  Repository change: with the recommendation, five slices, each its own pull request. Slice 1: the checked definition of Q-2, and with it Ember's skip mark can be lifted in the change `ember-lens-seat`. Slice 2: the Pi tests lose the version from names and literals and derive from the declaration and the manifest; tests stop reading real terms dates (bead coding-harness-r5nb closes). Slice 3: the two commands (admit or strike a model; move the Pi pin), each printing what is still missing. Slice 4: the lean path of Q-3 with its gate and your rule text (beads coding-harness-ykd7 and the lean-pull-request part of coding-harness-zypf close). Slice 5: names leave ADRs, prompts and documents (Q-4; beads coding-harness-73gi.3 and coding-harness-363r.8 fold in). Not in this change: the runner reading the registry (coding-harness-psfl stays its own lane, verb by verb as you said on 2026-12-15), the catalog-sync verb (the rest of coding-harness-zypf), the central configuration (coding-harness-twvx). Bead proposals: close coding-harness-gvgw as overtaken (Ember is paid; no free seat applies); retitle coding-harness-mwzv.10 to the paid id; close coding-harness-1hq7 as done by the registry change after one check of its acceptance.
  Architecture change: none; this is order and bookkeeping.
  Options:
    A (recommended): the five slices in that order. Downside: the commands come third, so slices 1 and 2 are still made by hand as ordinary changes; and "one edit changes a step's model" is complete only after the registry lane (coding-harness-psfl), which this change does not speed up.
    B: commands first (slice 3 before 1 and 2). Downside: Ember waits longer, and the commands would be built against tests that still hold version literals.
    C: slice 1 only now, everything else back to the backlog. Downside: Ember runs, but the next Pi move is a full lane again.
  Question: Ja (A, with the three bead proposals), or B or C?

In the context of fourteen open beads on one topic and a model that is waiting, facing the risk of a lane per bead, we decided to build the five slices in the order shown, with the three bead proposals, to achieve Ember first and one card for the topic, accepting that the commands come third, so slices 1 and 2 are still made by hand as ordinary changes, and that "one edit changes a step's model" is complete only after the registry lane (bead coding-harness-psfl), which this change does not speed up. — 2026-12-18

Applied by the orchestrating session on 2026-12-18 (relayed): bead coding-harness-gvgw closed as superseded; bead coding-harness-mwzv.10 renamed to the paid id. Bead coding-harness-1hq7 stays open until its acceptance is checked; that check is part of slice 2 (D-7).

## Recorded for information (no defensible alternative)

- **The Pi version keeps its source in `tools/pi/package.json`.** npm installs
  from that file and the runner already reads the pin from it
  (`scripts/stage2.py`, `_pi_pin`). A second place could only repeat it.
- **Earlier answers that stay in force and are not asked again:** the short
  way for a pure model swap exists (maintainer, 2026-12-15, bead comment on
  coding-harness-dra6); a model switch needs no research phase (maintainer,
  2026-12-10); a struck record stays, marked `uebersprungen`, with its dated
  evidence (pi-pin-1-8-0 Q-9); the runner never admits a model on its own
  (bead coding-harness-3g53).

## Decisions taken by the agent ([DETAIL])

- **D-1 · Class `feature`.** The change alters how the system is checked
  (the Pi contract) and adds entry points, which is a feature by
  `docs/WORKFLOW.md`; it founds no subsystem and breaks no interface (Q-1
  keeps the two files). The maintainer answered the ADR question with no, so
  the change claims no ADR file and edits none.
- **D-2 · Phase 1 by hand.** A `feature` would explore through the research
  swarm (ADR 0020). It did not: the maintainer's standing rule is to measure
  the facts of a model switch directly, and the orchestrating session
  instructed so on 2026-12-18. `research.md` says what was read and measured.
- **D-3 · The one test that keeps reading the real pinned Pi.** Tests of the
  runner's own logic use synthetic records (`tests/terms_fixtures.py`). One
  contract keeps the real installation and the real declaration together
  without asking the package for an id: for every admitted Go model id of
  `model-endpoints.yaml` it writes a fixture catalog row with that id, a wire
  API the address record maps and that API's recorded base, sends it through
  the production activation path, and the real pinned Pi must resolve
  `opencode-go/<id>` offline to exactly that API and base. Where the installed
  package ships the id, the row takes the shipped API, so real package data
  stays in the test; where it does not, the case runs once per mapped API.
  A new model adds its cases without a test edit. This keeps the lesson of
  bead coding-harness-z4oo (synthetic worlds hid two real Pi format failures)
  with no literal id. Revisable; rewritten on 2026-12-18 after the answer to
  Q-2.
- **D-4 · One change, several pull requests.** The slices of Q-5 ship as
  separate pull requests of this one change, as `routes-without-codex` does;
  only the last one closes bead coding-harness-dra6.
- **D-5 · `model-endpoints.yaml` is treated as the maintainer's.**
  `provenance.yaml` has no entry for it, but it is runner-held and every pull
  request that changed it this month was a decision pull request. This change
  keeps that practice and proposes the missing provenance entry in slice 4,
  in the same decision pull request as the rule text.
- **D-6 · Where the addition to Q-1 is built.** The maintainer's addition
  (seats and pools leave `model-endpoints.yaml`) is a named sixth slice of
  this change, after slice 5 and outside slice 1. Reason: the seat blocks are
  read by the review policy and the research preparation and named by ADR
  0030 and `AGENTS.md` as living in `model-endpoints.yaml`, so the move edits
  readers, held rule text and an ADR; slice 5 settles first how ADRs point to
  the declaration. It is not folded into bead coding-harness-psfl, which
  moves routes of runner verbs and is parked. The `flash_swarm` removal of
  bead coding-harness-1nuy goes with it.
- **D-7 · The acceptance check of bead coding-harness-1hq7 is part of slice
  2.** Slice 2 already rewrites the tests of the free rule
  (`tests/test_pi_pin_1_9_0.py`); it adds the witness that the review loop's
  free round and the research swarm's free seats read the one exclusion list,
  and the bead closes with that slice if the witness holds.
- **D-8 · "Supported protocol" means a wire API the address record maps.**
  Q-2 names "nicht unterstütztes Protokoll" as a skip reason and allows at
  most a check of API and host. The address record (`adresse.apis` in
  `model-endpoints.yaml`) already lists the wire APIs with their dated
  sources, and the offline suite exercises each natively on the real Pi; no
  per-model API field is added. Q-1's context sentence that a model's wire API
  becomes a field of its record is superseded by Q-2. Measured on
  `a751dbb79`: the research swarm already skips such a row
  (`stage2_swarm.py`, reason `wire-api-not-measured`); the review loop, the
  probes of `prepare-loop` and the session do not, because
  `stage2_go.assess` admits an explicit on-host base on an unmapped API with
  a notice. Slice 1 turns that notice into a skip at the one shared check.
- **D-9 · The sentence for ADR 0027 is not written by this change.** Q-4
  asks for one sentence in `docs/adr/0027-one-model-registry.md`. That is an
  edit under `docs/adr/`, and the gate `interview-minimums` holds a feature
  whose ADR answer is "no" to claiming no ADR file, while an ADR edit no
  change claims is a finding too (ADR 0014; `scripts/check_interview_minimums.py`,
  `_disagreement`). So this change, answered "no", cannot carry it. The
  sentence is handed to the change of bead coding-harness-363r.8 (ADR 0007,
  0016 and 0017 state the routing without Codex), which already is an ADR
  amendment and a decision pull request. Reported to the orchestrating
  session as a collision on 2026-12-18; the maintainer may place it
  elsewhere. Slice 5 keeps only the texts outside `docs/adr/`.
- **D-10 · No gate ties the contract test to an ADR.** Checked on
  `a751dbb79`: the gates read ADR claims from paths under `docs/adr/` in the
  diff; none refuses a change to what `tests/test_pi_contract.py` proves
  without an ADR claim. Slice 1 therefore needs none.
