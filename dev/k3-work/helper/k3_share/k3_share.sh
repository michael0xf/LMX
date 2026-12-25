#!/bin/sh
# tools/k3_share.sh AGENT "message" : commits dev/k3-work/AGENT/ to main from the shared checkout and pushes it.
# Only that folder is taken. The commit is made on origin/main through an index of its own, so the files and the index
# of the others are not touched by it. Then the checkout takes what main changed since its HEAD, where the disk still
# holds HEAD's version byte for byte (or has no file, where HEAD had none). A file that already holds main's version is
# left alone. Anything else that differs from main stays as it is and is named, one line per file.
# The reset below also drops whatever is staged in the shared index; nobody stages (the shares go by exact paths), so it stays.
set -u
A=${1:-}; M=${2:-}; D=dev/k3-work/$A
[ -n "$A" ] && [ -n "$M" ] || { echo "usage: tools/k3_share.sh AGENT \"message\""; exit 2; }
cd "$(git rev-parse --show-toplevel)" || exit 2
[ -d "$D" ] || { echo "no folder $D"; exit 2; }
G=$(git rev-parse --git-dir); L=$G/k3-share.lock; n=0
until mkdir "$L" 2>/dev/null; do n=$((n+1)); [ $n -gt 60 ] && { echo "STOP: $L is held; remove it if nobody runs this"; exit 3; }; sleep 1; done
T=$G/k3-share.$$; trap 'rm -f "$T" "$T".*; rmdir "$L" 2>/dev/null' EXIT
trap 'exit 129' HUP; trap 'exit 130' INT; trap 'exit 143' TERM
# git quotes a name with a non-ASCII letter (octal escapes inside quotes) unless core.quotePath is false
g() { git -c gc.auto=0 -c maintenance.auto=false -c core.safecrlf=false -c core.quotePath=false "$@"; }
# the same with the index of this commit; env, not a prefix of g: sh keeps a variable set before a function
i() { env GIT_INDEX_FILE="$T" git -c gc.auto=0 -c core.safecrlf=false "$@"; }
# a file here: its blob id ("norm": as git stores it; "raw": its bytes as they are), "absent", or "other" (a folder, a link)
here() {
  if [ -L "$1" ]; then echo other
  elif [ -f "$1" ]; then if [ "$2" = raw ]; then g hash-object --no-filters "$1"; else g hash-object --path="$1" "$1"; fi
  elif [ -e "$1" ]; then echo other
  else echo absent; fi
}
C=; for n in 1 2 3 4 5; do
  g fetch -q origin main || exit 4
  O=$(git rev-parse origin/main)
  git merge-base --is-ancestor HEAD $O || { echo "STOP: the shared checkout has a commit that is not on main: $(git log --oneline -1)"; exit 5; }
  i read-tree "$O" && i add -A -- "$D" || exit 6
  # what others changed in this folder since the checkout's HEAD is theirs: a file that is untouched here keeps the form of main, or this commit would take their change back; one
  # changed on both sides is for its owner to merge (24 December 2026: a share put an old copy over the author's patch)
  g diff --no-renames --name-only HEAD "$O" -- "$D" > "$T.theirs"; : > "$T.clash"
  while IFS= read -r f; do
    W=; [ -f "$f" ] && W=$(git hash-object --path="$f" "$f")
    [ "$W" = "$(git rev-parse -q --verify "$O:$f" 2>/dev/null)" ] && continue
    if [ "$W" = "$(git rev-parse -q --verify "HEAD:$f" 2>/dev/null)" ]; then
      if git cat-file -e "$O:$f" 2>/dev/null; then g ls-tree "$O" -- "$f" | i update-index --index-info; else i update-index --force-remove -- "$f"; fi
    else printf '%s\n' "$f" >> "$T.clash"; fi
  done < "$T.theirs"
  [ -s "$T.clash" ] && { echo "STOP: changed here AND on main, nothing is pushed; merge these first:"; sed 's/^/  /' "$T.clash"; exit 8; }
  X=$(i write-tree) || exit 6
  [ "$X" = "$(git rev-parse "$O^{tree}")" ] && { echo "nothing new in $D"; C=$O; break; }
  K=$(printf '%s\n' "[$A] $M" | g -c user.name="$A" commit-tree "$X" -p "$O") || exit 6
  g push -q origin "$K:refs/heads/main" 2>/dev/null && { C=$K; g fetch -q origin main; break; }
  sleep 1
done
[ -n "$C" ] || { echo "STOP: main moved five times, nothing is pushed"; exit 7; }
# the checkout follows main: a file that main changed since HEAD is taken only where the disk still holds HEAD's version
# byte for byte; a file that already holds main's version (as git stores it) is left alone; any other is left as it is
H=$(git rev-parse HEAD)
g diff --no-renames --name-only "$H" "$C" > "$T.changed"; : > "$T.take"
while IFS= read -r f; do
  case $f in '"'*) echo "left as it is, git quotes its name (control character): $f"; continue ;; esac
  o=$(g rev-parse -q --verify "$H:$f" 2>/dev/null) || o=absent
  c=$(g rev-parse -q --verify "$C:$f" 2>/dev/null) || c=absent
  if [ "$(here "$f" norm)" = "$c" ]; then :
  elif [ "$(here "$f" raw)" = "$o" ]; then printf '%s\n' "$f" >> "$T.take"
  else echo "left as it is, changed or missing here: $f"; fi
done < "$T.changed"
g reset -q --mixed "$C"
while IFS= read -r f; do
  if g cat-file -e "$C:$f" 2>/dev/null; then printf '%s\n' "$f"; else rm -f -- "$f"; fi
done < "$T.take" > "$T.out"
[ -s "$T.out" ] && { g checkout-index -q -f -u --stdin < "$T.out" || echo "could not write some files of main, see above"; }
echo "ON MAIN $(git rev-parse --short "$C")"
