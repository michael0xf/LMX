#!/bin/sh
# tools/k3_share.sh AGENT "message" : commits dev/k3-work/AGENT/ to main from the shared checkout and pushes it.
# Only that folder is taken. The commit is made on origin/main through an index of its own, so the files and the index of the
# others are not touched by it. Then the checkout takes what main changed (tools/k3_take.sh): where the disk still holds HEAD's
# version byte for byte; a file that already holds main's version is left alone; anything else that differs from main stays as it
# is and is named, one line per file.
# The reset in k3_take also drops whatever is staged in the shared index; nobody stages (the shares go by exact paths), so it stays.
set -u
A=${1:-}; M=${2:-}; D=dev/k3-work/$A
[ -n "$A" ] && [ -n "$M" ] || { echo "usage: tools/k3_share.sh AGENT \"message\""; exit 2; }
# AGENT is the name of one folder: `.`, `..` or a `/` in it would take the folder of all or another place
case $A in *[!A-Za-z0-9_-]*) echo "REFUSED, nothing is done: $A is no name of an agent's folder (letters, digits, - and _)"; exit 2 ;; esac
cd "$(git rev-parse --show-toplevel)" || exit 2
[ -d "$D" ] || { echo "no folder $D"; exit 2; }
. tools/k3_take.sh || { echo "no tools/k3_take.sh"; exit 2; }
G=$(git rev-parse --git-dir); L=$G/k3-share.lock; n=0
until mkdir "$L" 2>/dev/null; do n=$((n+1)); [ $n -gt 60 ] && { echo "STOP: $L is held; remove it if nobody runs this"; exit 3; }; sleep 1; done
T=$G/k3-share.$$; trap 'rm -f "$T" "$T".*; rmdir "$L" 2>/dev/null' EXIT
trap 'exit 129' HUP; trap 'exit 130' INT; trap 'exit 143' TERM
C=; for n in 1 2 3 4 5; do
  g fetch -q origin main || exit 4
  O=$(git rev-parse origin/main)
  git merge-base --is-ancestor HEAD $O || { echo "STOP: the shared checkout has a commit that is not on main: $(git log --oneline -1)"; exit 5; }
  i read-tree "$O" && i add -A -- "$D" || exit 6
  # what others changed in this folder since the checkout's HEAD is theirs: a file that is untouched here keeps the form of main, or this commit would take their change back; one
  # changed on both sides is for its owner to merge (24 December 2026: a share put an old copy over the author's patch)
  g diff --no-renames --name-only HEAD "$O" -- "$D" > "$T.theirs"; : > "$T.clash"
  # a name that git writes in quotes (it holds a quote, a backslash or a control character) is not found below, and the change of another would be taken back
  grep -q '^"' "$T.theirs" && { echo "STOP: main changed a file whose name git writes in quotes, nothing is pushed:"; grep '^"' "$T.theirs"; exit 8; }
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
k3_take "$(git rev-parse HEAD)" "$C" || exit 9
echo "ON MAIN $(git rev-parse --short "$C")"
