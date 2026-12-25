#!/bin/sh
# Test of the share scripts and their take step. Each case has its own clone pair with a bare remote of its own:
# clone a is the checkout that shares (agent testa), clone b is another agent that pushes to the same main.
# usage: sh test_k3_share.sh MODE TOOLS_DIR WORK_DIR
#   MODE: folder (tools/k3_share.sh AGENT MSG) or paths (tools/k3_share_paths.sh MSG-FILE PATH...)
#   TOOLS_DIR: k3_share.sh, k3_take.sh, k3_share_paths.sh and docs_spec_manifest.py are copied into tools/ of clone a, where present
#   CASES="1 2 3" runs only those cases (default: all cases of the mode)
#   K3_PYTHON: the Python of the docs/spec manifest tool (default here: python3)
set -u
MODE=$1; TD=$2; W=$3
case $TD in /*|?:*) ;; *) TD=$(pwd)/$TD ;; esac
rm -rf "$W" && mkdir -p "$W" || exit 2
np=0; nf=0
res() { if [ "$1" = ok ]; then np=$((np+1)); echo "PASS $2: $3"; else nf=$((nf+1)); echo "FAIL $2: $3"; fi; }

# $1: case name. A bare remote with one base commit; clone a (the share runs here); clone b (another agent).
mk() {
  c=$W/$1; mkdir -p "$c" && git init -q --bare -b main "$c/remote.git" && git clone -q "$c/remote.git" "$c/a" 2>/dev/null || exit 2
  (
    cd "$c/a" && git symbolic-ref HEAD refs/heads/main && git config user.name tester-a && git config user.email a@test.invalid &&
    mkdir -p tools dev/k3-work/testa "дела" &&
    for f in k3_share.sh k3_take.sh k3_share_paths.sh docs_spec_manifest.py; do if [ -f "$TD/$f" ]; then cp "$TD/$f" tools/; fi; done &&
    printf '* text=auto eol=lf\n' > .gitattributes &&
    printf 'keep one\n' > keep.txt && printf 'change one\n' > change.txt && printf 'gone one\n' > gone.txt &&
    printf 'own\n' > dev/k3-work/testa/own.txt && printf 'note one\n' > "dev/k3-work/testa/заметка.txt" &&
    printf 'old one\n' > "дела/старый файл.txt" && printf 'extra one\n' > "дела/лишний файл.txt" &&
    git add -A && git commit -q -m base && git push -q origin main
  ) || exit 2
  git clone -q "$c/remote.git" "$c/b" 2>/dev/null && git -C "$c/b" config user.name tester-b && git -C "$c/b" config user.email b@test.invalid || exit 2
}
# the share of clone a in the mode of the run: $1 case dir, $2 message
run_share() {
  if [ "$MODE" = paths ]; then sh tools/k3_share_paths.sh "$1/msg.txt" dev/k3-work/testa/own.txt
  else sh tools/k3_share.sh testa "$2"; fi
}
# a line added to the agent's own file, then its share: $1 case dir, $2 the line
share() {
  printf 'test: %s\n' "$2" > "$1/msg.txt"
  ( cd "$1/a" && echo "$2" >> dev/k3-work/testa/own.txt && run_share "$1" "test: $2" ) > "$1/share.out" 2>&1
}
# the share of clone a with nothing new in its own file: $1 case dir, $2 message
share_plain() {
  printf 'test: %s\n' "$2" > "$1/msg.txt"
  ( cd "$1/a" && run_share "$1" "test: $2" ) > "$1/share-plain.out" 2>&1
}
# a commit of clone b with everything changed in it: $1 case dir, $2 message
bpush() { ( cd "$1/b" && git add -A && git commit -q -m "b: $2" && git push -q origin main ); }
synced() { [ "$(git -C "$1/a" rev-parse HEAD)" = "$(git -C "$1/remote.git" rev-parse main)" ]; }
clean() { [ -z "$(git -C "$1/a" status --porcelain)" ]; }
nolock() { [ ! -d "$1/a/.git/k3-share.lock" ]; }
main_is_b() { [ "$(git -C "$1/remote.git" rev-parse main)" = "$(git -C "$1/b" rev-parse HEAD)" ]; }

case1() {
  mk case1; c=$W/case1
  (cd "$c/b" && printf 'new one\n' > new.txt) && bpush "$c" "new file"
  share "$c" "one"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/new.txt" 2>/dev/null)" = "new one" ] && synced "$c" && clean "$c"; then res ok 1 "another's new file comes"
  else res no 1 "another's new file comes (exit $st)"; fi
}
case2() {
  mk case2; c=$W/case2
  (cd "$c/b" && printf 'change two\n' > change.txt) && bpush "$c" "changed file"
  share "$c" "two"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/change.txt")" = "change two" ] && synced "$c" && clean "$c"; then res ok 2 "another's changed file comes"
  else res no 2 "another's changed file comes (exit $st)"; fi
}
case3() {
  mk case3; c=$W/case3
  (cd "$c/b" && git rm -q gone.txt) && bpush "$c" "deleted file"
  share "$c" "three"; st=$?
  if [ $st = 0 ] && [ ! -e "$c/a/gone.txt" ] && synced "$c" && clean "$c"; then res ok 3 "another's deleted file goes"
  else res no 3 "another's deleted file goes (exit $st)"; fi
}
case4() {
  mk case4; c=$W/case4
  (cd "$c/b" && printf 'keep B\n' > keep.txt) && bpush "$c" "keep changed"
  printf 'keep A local\n' > "$c/a/keep.txt"
  share "$c" "four"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/keep.txt")" = "keep A local" ] && [ "$(git -C "$c/a" status --porcelain)" = " M keep.txt" ] && grep -q 'keep.txt' "$c/share.out"; then res ok 4 "a file changed on disk by a third stays and is named"
  else res no 4 "a file changed on disk by a third stays and is named (exit $st)"; fi
}
case5() {
  mk case5; c=$W/case5
  (cd "$c/b" && printf 'new cyr\n' > "дела/новый файл.txt" && printf 'old two\n' > "дела/старый файл.txt" && rm -f "дела/лишний файл.txt") && bpush "$c" "names"
  share "$c" "five"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/дела/новый файл.txt" 2>/dev/null)" = "new cyr" ] && [ "$(cat "$c/a/дела/старый файл.txt")" = "old two" ] && [ ! -e "$c/a/дела/лишний файл.txt" ] && synced "$c" && clean "$c"; then res ok 5 "names with spaces and Cyrillic"
  else res no 5 "names with spaces and Cyrillic (exit $st)"; fi
}
case6() {
  mk case6; c=$W/case6
  share "$c" "six a"; st=$?
  a_ok=no; [ $st = 0 ] && nolock "$c" && a_ok=yes
  printf '#!/bin/sh\necho ran >> "%s"\nexit 1\n' "$c/hookb.ran" > "$c/remote.git/hooks/pre-receive"; chmod +x "$c/remote.git/hooks/pre-receive"
  share "$c" "six b"; st=$?
  b_ok=no; [ $st != 0 ] && [ -e "$c/hookb.ran" ] && nolock "$c" && b_ok=yes
  rm -f "$c/remote.git/hooks/pre-receive"
  mkdir "$c/a/.git/k3-share.lock"
  share "$c" "six c"; st=$?
  c_ok=no; [ $st = 3 ] && [ -d "$c/a/.git/k3-share.lock" ] && c_ok=yes
  rmdir "$c/a/.git/k3-share.lock"
  printf '#!/bin/sh\necho ran >> "%s"\nsleep 4\nexit 0\n' "$c/hookd.ran" > "$c/remote.git/hooks/pre-receive"; chmod +x "$c/remote.git/hooks/pre-receive"
  printf 'test: six d\n' > "$c/msg.txt"
  ( cd "$c/a" && echo "six d" >> dev/k3-work/testa/own.txt && if [ "$MODE" = paths ]; then exec sh tools/k3_share_paths.sh "$c/msg.txt" dev/k3-work/testa/own.txt; else exec sh tools/k3_share.sh testa "test: six d"; fi ) > "$c/share-d.out" 2>&1 &
  pid=$!; k=0; while [ ! -e "$c/hookd.ran" ] && [ $k -lt 30 ]; do sleep 1; k=$((k+1)); done
  kill -TERM $pid 2>/dev/null; wait $pid
  d_ok=no; [ -e "$c/hookd.ran" ] && nolock "$c" && d_ok=yes
  rm -f "$c/remote.git/hooks/pre-receive"
  share_plain "$c" "six e"; st=$?
  e_ok=no; [ $st = 0 ] && nolock "$c" && e_ok=yes
  if [ $a_ok = yes ] && [ $b_ok = yes ] && [ $c_ok = yes ] && [ $d_ok = yes ] && [ $e_ok = yes ]; then
    res ok 6 "the lock is released on every way out (normal, refused push, terminated, a later share); another's lock is kept"
  else res no 6 "the lock: a=$a_ok b=$b_ok c=$c_ok d=$d_ok e=$e_ok"; fi
}
case7() {
  mk case7; c=$W/case7
  (cd "$c/b" && printf 'change B\n' > change.txt) && bpush "$c" "change B"
  printf 'change one\r\n' > "$c/a/change.txt"; printf 'change one\r\n' > "$c/want.crlf"
  share "$c" "seven"; st=$?
  if [ $st = 0 ] && cmp -s "$c/a/change.txt" "$c/want.crlf" && grep -q 'change.txt' "$c/share.out"; then res ok 7 "a CRLF-only edit here (no git change) stays and is named"
  else res no 7 "a CRLF-only edit here (exit $st)"; fi
}
case8() {
  mk case8; c=$W/case8
  (cd "$c/b" && printf 'B version\n' > "dev/k3-work/testa/заметка.txt") && bpush "$c" "note in the agent folder"
  share "$c" "eight"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/dev/k3-work/testa/заметка.txt")" = "B version" ] && [ "$(git -C "$c/remote.git" show "main:dev/k3-work/testa/заметка.txt")" = "B version" ] && synced "$c" && clean "$c"; then res ok 8 "another's change to a Cyrillic-named file in the agent's own folder comes, and is not taken back"
  else res no 8 "a Cyrillic-named file in the agent's own folder (exit $st)"; fi
}
case9() {
  mk case9; c=$W/case9
  (cd "$c/b" && mkdir -p newdir/sub && printf 'deep one\n' > newdir/sub/f.txt) && bpush "$c" "new folder"
  share "$c" "nine"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/newdir/sub/f.txt" 2>/dev/null)" = "deep one" ] && synced "$c" && clean "$c"; then res ok 9 "a new folder with files from another agent comes"
  else res no 9 "a new folder with files from another agent comes (exit $st)"; fi
}
case10() {
  mk case10; c=$W/case10
  (cd "$c/b" && printf 'own from B\n' > dev/k3-work/testa/own.txt) && bpush "$c" "own changed on main"
  share "$c" "ten"; st=$?
  if [ $st = 8 ] && main_is_b "$c" && grep -q '^ten$' "$c/a/dev/k3-work/testa/own.txt"; then res ok 10 "a file changed on main and here stops the share; nothing is pushed"
  else res no 10 "a file changed on main and here (exit $st, see $c/share.out)"; fi
}
case11() {
  mk case11; c=$W/case11
  (cd "$c/b" && printf 'own from B\n' > dev/k3-work/testa/own.txt) && bpush "$c" "own changed on main"
  share_plain "$c" "eleven"; st=$?
  if [ $st = 0 ] && [ "$(cat "$c/a/dev/k3-work/testa/own.txt")" = "own from B" ] && [ "$(git -C "$c/remote.git" show "main:dev/k3-work/testa/own.txt")" = "own from B" ] && synced "$c" && clean "$c"; then res ok 11 "a named file that main changed and that is untouched here: main's version comes, none of it is taken back"
  else res no 11 "a named file that main changed and that is untouched here (exit $st)"; fi
}
case12() {
  mk case12; c=$W/case12
  printf 'test: twelve\n' > "$c/msg.txt"
  ( cd "$c/a" && sh tools/k3_share_paths.sh "$c/msg.txt" dev/k3-work/testa/missing.txt ) > "$c/g1.out" 2>&1; s1=$?
  ( cd "$c/a" && sh tools/k3_share_paths.sh "$c/msg.txt" -nosuch.txt ) > "$c/g3.out" 2>&1; s3=$?
  if [ $s1 = 2 ] && [ $s3 = 2 ] && grep -q REFUSED "$c/g1.out" && grep -q REFUSED "$c/g3.out" && [ "$(git -C "$c/remote.git" rev-parse main)" = "$(git -C "$c/a" rev-parse HEAD)" ]; then res ok 12 "a path not on disk and a -PATH not on main are refused; nothing is pushed"
  else res no 12 "the gate: exit $s1 and $s3"; fi
}
case13() {
  mk case13; c=$W/case13
  printf 'test: thirteen\n' > "$c/msg.txt"
  ( cd "$c/a" && rm -f gone.txt )
  ( cd "$c/a" && sh tools/k3_share_paths.sh "$c/msg.txt" -gone.txt ) > "$c/share.out" 2>&1; st=$?
  if [ $st = 0 ] && ! git -C "$c/remote.git" cat-file -e main:gone.txt 2>/dev/null && [ ! -e "$c/a/gone.txt" ] && synced "$c" && clean "$c"; then res ok 13 "-PATH commits the wanted deletion of a file on main"
  else res no 13 "-PATH deletion (exit $st)"; fi
}
case14() {
  mk case14; c=$W/case14
  (cd "$c/b" && printf 'gone from B\n' > gone.txt) && bpush "$c" "gone changed"
  printf 'test: fourteen\n' > "$c/msg.txt"
  ( cd "$c/a" && sh tools/k3_share_paths.sh "$c/msg.txt" -gone.txt ) > "$c/share.out" 2>&1; st=$?
  if [ $st = 8 ] && main_is_b "$c" && [ "$(git -C "$c/remote.git" show main:gone.txt)" = "gone from B" ]; then res ok 14 "a -PATH of a file that main changed stops the share; main keeps its version"
  else res no 14 "a -PATH of a file that main changed (exit $st)"; fi
}
case15() {  # paths only: a named path under docs/spec needs the manifest of its sums right on disk
  mk case15; c=$W/case15
  (cd "$c/a" && mkdir -p docs/spec && printf 'page one\n' > docs/spec/page.txt && printf '{\n  "files": [\n    {"path": "page.txt", "sha256": "%s", "bytes": 9}\n  ]\n}\n' 0000000000000000000000000000000000000000000000000000000000000000 > docs/spec/ARCHIVE_MANIFEST.json)
  printf 'test: fifteen\n' > "$c/msg.txt"
  before=$(git -C "$c/remote.git" rev-parse main)
  ( cd "$c/a" && sh tools/k3_share_paths.sh "$c/msg.txt" docs/spec/page.txt ) > "$c/share.out" 2>&1; st=$?
  s1_ok=no; [ $st = 7 ] && [ "$(git -C "$c/remote.git" rev-parse main)" = "$before" ] && grep -q 'stale' "$c/share.out" && s1_ok=yes
  ( cd "$c/a" && "${K3_PYTHON:-python3}" -I tools/docs_spec_manifest.py "$(pwd)" fix ) > "$c/fix.out" 2>&1
  ( cd "$c/a" && sh tools/k3_share_paths.sh "$c/msg.txt" docs/spec/page.txt docs/spec/ARCHIVE_MANIFEST.json ) > "$c/share2.out" 2>&1; st2=$?
  s2_ok=no; [ $st2 = 0 ] && synced "$c" && clean "$c" && s2_ok=yes
  if [ $s1_ok = yes ] && [ $s2_ok = yes ]; then res ok 15 "a named docs/spec path with a stale manifest is refused; after the fix it goes, with the manifest named"
  else res no 15 "docs/spec manifest: first exit $st, then exit $st2"; fi
}

if [ "$MODE" = paths ]; then DEF="1 2 3 4 5 6 7 8 9 10 11 12 13 14 15"; else DEF="1 2 3 4 5 6 7 8 9 10"; fi
for k in ${CASES:-$DEF}; do eval "case$k"; done
echo "$np passed, $nf failed ($MODE mode)"
