#!/bin/bash
# Shared tracker trust and executable selection (bead coding-harness-5ane.2).
#
#   tracker-trust.sh <tracker-root>
#
# Prints three shell assignments on stdout (for the caller to eval):
#   tt_state=<trusted|untrusted|unavailable|wrapperless>
#   tt_bd=<absolute wrapper path, only when trusted>
#   tt_list=<path of the tracker trust list>
# The tt_ prefix keeps the caller's own namespace intact under eval.
#
# A wrapper repository — its tracker root (repository top, or the main
# worktree's top when the tracker lives there) holds an executable `tools/bd` —
# runs its own tracker wrapper only when its Git origin URL is on the trust
# list: `coding-harness/trusted-repositories` under an absolute, nonempty
# XDG_CONFIG_HOME, else `$HOME/.config`; entries are compared literally
# (trimmed, blank and `#` lines skipped), never as regular expressions.
# Everything else fails closed:
#   - list missing or unreadable, or this helper unusable → unavailable,
#   - no matching entry, no entry at all, or no origin       → untrusted,
# and an untrusted wrapper repository runs no `bd` at all — neither its own
# wrapper nor one from the PATH. A repository without an executable `tools/bd`
# is wrapperless and keeps today's behaviour: the `bd` on PATH decides.
#
# Callers resolve this helper beside themselves (repository start hook) or
# under their own directory's hooks/ (installed scripts) — never from the
# repository being displayed.

set -u

root=${1:-}
tt_state=unavailable
tt_bd=
tt_list=

# %q keeps every value a safe assignment for the caller's eval — paths with
# spaces or metacharacters must not turn the selection into shell code.
say() {
  printf 'tt_state=%q\n' "$tt_state"
  printf 'tt_bd=%q\n' "$tt_bd"
  printf 'tt_list=%q\n' "$tt_list"
}

[ -n "$root" ] && [ -d "$root" ] || { say; exit 0; }

wrapper=$root/tools/bd
if [ ! -x "$wrapper" ]; then
  # Wrapper-less: the bd on PATH decides, but never one from inside the
  # repository being displayed (a PATH holding `.` or a repository directory)
  # and never a relative hit — the one choke point for both callers (phase-6 F-1).
  tt_state=wrapperless
  found=$(command -v bd 2>/dev/null || true)
  case $found in
    /*)
      real="$(CDPATH= cd -- "$(dirname -- "$found")" 2>/dev/null && pwd -P)/$(basename -- "$found")"
      rootp=$(CDPATH= cd -- "$root" 2>/dev/null && pwd -P)
      case $real in
        "$rootp"/*) tt_state=unavailable ;;
        *) tt_bd=$found ;;
      esac
      ;;
    */*) tt_state=unavailable ;;
    *) ;;
  esac
  say
  exit 0
fi

# Unset, empty or relative XDG_CONFIG_HOME falls back to $HOME/.config — a
# relative setting is repository-controlled and must never decide trust.
xdg=${XDG_CONFIG_HOME:-}
case $xdg in
  '' | [^/]*) base=${HOME:-}/.config ;;
  *) base=$xdg ;;
esac
tt_list=$base/coding-harness/trusted-repositories

# The list comes first: a missing or unreadable list is the unavailable report,
# whatever the origin says.
if [ ! -f "$tt_list" ] || [ ! -r "$tt_list" ]; then
  tt_state=unavailable
  say
  exit 0
fi

origin=$(git -C "$root" remote get-url origin 2>/dev/null) || origin=
if [ -z "$origin" ]; then
  tt_state=untrusted
  say
  exit 0
fi

tt_state=untrusted
while IFS= read -r line || [ -n "$line" ]; do
  entry=${line#"${line%%[![:space:]]*}"}
  entry=${entry%"${entry##*[![:space:]]}"}
  [ -z "$entry" ] && continue
  case $entry in \#*) continue ;; esac
  if [ "$entry" = "$origin" ]; then
    tt_state=trusted
    tt_bd=$wrapper
    break
  fi
done < "$tt_list"
say
exit 0
