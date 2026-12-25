#!/bin/sh
# tools/k3_share.sh AGENT "message" : commits dev/k3-work/AGENT/ to main from the shared checkout and pushes it.
# Only that folder is taken. The files and the index of the others are not touched: the commit is made on origin/main
# through an index of its own, and the checkout then takes what is new on main, except the files changed here.
set -u
A=${1:-}; M=${2:-}; D=dev/k3-work/$A
[ -n "$A" ] && [ -n "$M" ] || { echo "usage: tools/k3_share.sh AGENT \"message\""; exit 2; }
cd "$(git rev-parse --show-toplevel)" || exit 2
[ -d "$D" ] || { echo "no folder $D"; exit 2; }
G=$(git rev-parse --git-dir); L=$G/k3-share.lock; n=0
until mkdir "$L" 2>/dev/null; do n=$((n+1)); [ $n -gt 60 ] && { echo "STOP: $L is held; remove it if nobody runs this"; exit 3; }; sleep 1; done
T=$G/k3-share.$$; trap 'rm -f "$T" "$T".*; rmdir "$L" 2>/dev/null' EXIT
g() { git -c gc.auto=0 -c maintenance.auto=false -c core.safecrlf=false "$@"; }
# the same with the index of this commit; env, not a prefix of g: sh keeps a variable set before a function
i() { env GIT_INDEX_FILE="$T" git -c gc.auto=0 -c core.safecrlf=false "$@"; }
C=; for n in 1 2 3 4 5; do
  g fetch -q origin main || exit 4
  O=$(git rev-parse origin/main)
  git merge-base --is-ancestor HEAD $O || { echo "STOP: the shared checkout has a commit that is not on main: $(git log --oneline -1)"; exit 5; }
  i read-tree "$O" && i add -A -- "$D" || exit 6
  # what others changed in this folder since the checkout's HEAD is theirs: a file that is untouched here keeps the form of main, or this commit would take their change back; one
  # changed on both sides is for its owner to merge (24 December 2026: a share put an old copy over the author's patch)
  git diff --name-only --no-renames HEAD "$O" -- "$D" > "$T.theirs"; : > "$T.clash"
  while IFS= read -r f; do
    W=; [ -f "$f" ] && W=$(git hash-object --path="$f" "$f")
    [ "$W" = "$(git rev-parse -q --verify "$O:$f" 2>/dev/null)" ] && continue
    if [ "$W" = "$(git rev-parse -q --verify "HEAD:$f" 2>/dev/null)" ]; then
      if git cat-file -e "$O:$f" 2>/dev/null; then git ls-tree "$O" -- "$f" | i update-index --index-info; else i update-index --force-remove -- "$f"; fi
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
# the shared checkout follows main: what changed there is taken, what is changed or new here stays as it is
H=$(git rev-parse HEAD)
git diff --name-only HEAD | sort > "$T.here"
# a file changed here AND on main keeps its form of the disk: a later commit of it would take the others' new lines out
git diff --name-only --no-renames "$H" "$C" | sort | comm -12 - "$T.here" | grep -v "^$D/" > "$T.both"
[ -s "$T.both" ] && { echo "CHANGED HERE AND ON MAIN, merge before you commit them:"; sed 's/^/  /' "$T.both"; }
git diff --name-only --no-renames "$H" "$C" | sort | comm -23 - "$T.here" > "$T.take"
g reset -q --mixed "$C"
while IFS= read -r f; do
  if git cat-file -e "$C:$f" 2>/dev/null; then
    if [ -e "$f" ] && ! git cat-file -e "$H:$f" 2>/dev/null; then :; else printf '%s\n' "$f"; fi
  else rm -f "$f"; fi
done < "$T.take" > "$T.out"
[ -s "$T.out" ] && g checkout-index -q -f -u --stdin < "$T.out"
echo "ON MAIN $(git rev-parse --short "$C")"
