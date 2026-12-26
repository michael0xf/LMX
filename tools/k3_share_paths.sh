#!/bin/sh
# tools/k3_share_paths.sh MESSAGE-FILE PATH... : commits the named PATHs of the shared checkout on top of origin/main, pushes them,
# and takes what main changed (tools/k3_take.sh), as tools/k3_share.sh does for a folder. PATHs are relative to the top of the
# checkout. A PATH is taken from disk and must be there: a PATH that is not on disk is refused before anything is done, unless it
# is given as -PATH, which commits the deletion of that file on main (refused when main has no such file). To name a file whose
# name starts with a dash, give it as ./-name.
# A PATH that main changed since this checkout's HEAD is judged as tools/k3_share.sh judges a file of its folder: where the disk
# already holds main's version nothing is added; where it holds HEAD's version main's version is kept (the take brings it here);
# where it holds anything else the share stops and nothing is pushed. A -PATH that main changed stops the same way.
# A PATH under docs/spec is checked first: the manifest of its sums (tools/docs_spec_manifest.py) must be right on disk, or the share
# stops; run that tool with `fix` and name the manifest too. Its Python: K3_PYTHON, else the checkout's venv, else python3.
# Exit codes: 2 refused, 3 lock held, 4 fetch failed, 5 not on top of main, 6 index or commit failed, 7 not pushed (or the manifest
# of docs/spec is stale), 8 stopped (changed here and on main), 9 take failed. K3_WHO names the author (default: git's user.name).
set -u
[ $# -ge 2 ] && [ -f "$1" ] || { echo "usage: tools/k3_share_paths.sh MESSAGE-FILE PATH... (-PATH: a wanted deletion)"; exit 2; }
M=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); shift
cd "$(git rev-parse --show-toplevel)" || exit 2
. tools/k3_take.sh || { echo "no tools/k3_take.sh"; exit 2; }
refused=
for p in "$@"; do
  # a PATH is a name of the tree, from the root of the checkout: another writing of it (absolute, ./, .., \) is not found in H and in origin/main, and the disk would be laid over the work of another
  case ${p#-} in /*|?:*|./*|../*|*/./*|*/../*|*/..|*/.|.|..|*//*|*\\*) echo "REFUSED, nothing is done: $p is not a plain path from the root of the checkout (dev/k3-work/<agent>/file)"; refused=1; continue ;; esac
  case $p in -?*) ;; *) [ -e "$p" ] || [ -L "$p" ] || { echo "REFUSED, nothing is done: $p is not on disk (give -$p to commit its deletion)"; refused=1; } ;; esac
done
[ -z "$refused" ] || exit 2
G=$(git rev-parse --git-dir); L=$G/k3-share.lock; n=0
until mkdir "$L" 2>/dev/null; do n=$((n+1)); [ $n -gt 60 ] && { echo "STOP: $L is held; remove it if nobody runs this"; exit 3; }; sleep 1; done
T=$G/k3-share.$$; trap 'rm -f "$T" "$T".*; rmdir "$L" 2>/dev/null' EXIT
trap 'exit 129' HUP; trap 'exit 130' INT; trap 'exit 143' TERM
H=$(git rev-parse HEAD)
: > "$T.adds"; : > "$T.dels"
for p in "$@"; do
  case $p in -?*) printf '%s\n' "${p#-}" >> "$T.dels" ;; *) printf '%s\n' "$p" >> "$T.adds" ;; esac
done
# a PATH under docs/spec: the manifest of its sums must be right on disk before the commit
k3_spec_check() {
  grep -Eq '^docs/spec(/|$)' "$T.adds" "$T.dels" || return 0
  k3_py=${K3_PYTHON:-}
  if [ -z "$k3_py" ]; then for k3_c in .venv/lmx-dev/Scripts/python.exe .venv/lmx-dev/bin/python; do if [ -x "$k3_c" ]; then k3_py=$k3_c; break; fi; done; fi
  [ -n "$k3_py" ] || k3_py=python3
  "$k3_py" -I tools/docs_spec_manifest.py "$(pwd)" && return 0
  echo "STOP: the manifest of docs/spec is stale; run: $k3_py -I tools/docs_spec_manifest.py $(pwd) fix, then name the manifest too; nothing is pushed"
  return 1
}
C=; for n in 1 2 3 4 5; do
  g fetch -q origin main || exit 4
  O=$(git rev-parse origin/main)
  git merge-base --is-ancestor HEAD $O || { echo "STOP: the shared checkout has a commit that is not on main: $(git log --oneline -1)"; exit 5; }
  : > "$T.clash"
  ok=; for r in 1 2 3 4; do i read-tree "$O" && { ok=1; break; }; echo "index try $r failed"; sleep 2; done
  [ -n "$ok" ] || exit 6
  while IFS= read -r p; do
    h=$(g rev-parse -q --verify "$H:$p" 2>/dev/null) || h=absent
    m=$(g rev-parse -q --verify "$O:$p" 2>/dev/null) || m=absent
    if [ "$m" = "$h" ]; then i --literal-pathspecs add -A -- "$p" || exit 6
    elif [ "$(k3_here "$p" norm)" = "$m" ]; then :
    elif [ "$(k3_here "$p" raw)" = "$h" ]; then :
    else printf '%s\n' "$p" >> "$T.clash"; fi
  done < "$T.adds"
  while IFS= read -r p; do
    h=$(g rev-parse -q --verify "$H:$p" 2>/dev/null) || h=absent
    m=$(g rev-parse -q --verify "$O:$p" 2>/dev/null) || m=absent
    if [ "$h" = absent ] && [ "$m" = absent ]; then echo "REFUSED, nothing is done: -$p is not on main, nothing to delete"; exit 2; fi
    if [ "$m" = absent ]; then :
    elif [ "$m" = "$h" ]; then i update-index --force-remove -- "$p" || exit 6
    else printf '%s\n' "$p" >> "$T.clash"; fi
  done < "$T.dels"
  [ -s "$T.clash" ] && { echo "STOP: changed here AND on main, nothing is pushed; merge these first:"; sed 's/^/  /' "$T.clash"; exit 8; }
  X=$(i write-tree) || exit 6
  [ "$X" = "$(git rev-parse "$O^{tree}")" ] && { echo "nothing new in the named paths"; C=$O; break; }
  k3_spec_check || exit 7
  K=$(g -c user.name="${K3_WHO:-$(git config user.name)}" commit-tree "$X" -p "$O" -F "$M") || exit 6
  g push -q origin "$K:refs/heads/main" 2>/dev/null && { C=$K; g fetch -q origin main; break; }
  sleep 1
done
[ -n "$C" ] || { echo "STOP: main moved five times, nothing is pushed"; exit 7; }
k3_take "$H" "$C" || exit 9
echo "ON MAIN $(git rev-parse --short "$C")"
