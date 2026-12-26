#!/bin/sh
# helper, 26 December 2026: the trial of the situations of SITUATIONS.tsv for the old scripts (tools/k3_share.sh and
# tools/k3_share_paths.sh, the blobs of HEAD) and for the share program (share.lm2, built with the tool).
# Every run starts from a new base (CATALOGUE 8.2: a new bare origin, the checkout a, the other agent b). The old script and
# the program run in one environment (env -i with the same few names; fixed commit dates, so equal commits have equal ids);
# only the program gets its inputs, as K3S_* names. Two-step rows (S11-F, S12, S14-P, S15) run both steps in one base.
# The run folder has the same path in both passes, so a message that names it is equal. S03 starts the second sharer only
# once the first holds the lock: the order of the two commits is then fixed (a literal start together gave both orders in
# run 1, so the commit ids of that start are not comparable; run 1 is kept outside git).
# Usage (WSL, through tools/lmx_dev/room_wsl.sh):  sh run_all.sh PROGRAM OUTDIR WORKDIR
# Writes OUTDIR/RESULTS-OLD.tsv, OUTDIR/RESULTS-NEW.tsv and OUTDIR/COMPARE.tsv. The raw outputs stay in WORKDIR (not in git).
set -u
PROG=$1; OUT=$2; W=$3
SRC=/mnt/c/Nyasha_Planet/LMX
export LC_ALL=C.UTF-8 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_AUTHOR_DATE='1798286400 +0000' GIT_COMMITTER_DATE='1798286400 +0000'
[ -x "$PROG" ] || { echo "no program at $PROG"; exit 2; }
rm -rf "$W" && mkdir -p "$W/src" "$W/runs" || exit 2
git -C "$SRC" archive HEAD tools/k3_share.sh tools/k3_share_paths.sh tools/k3_take.sh tools/docs_spec_manifest.py | tar -x -C "$W/src" || { echo "git archive of HEAD failed"; exit 2; }
for f in k3_share.sh k3_share_paths.sh k3_take.sh docs_spec_manifest.py; do
  a=$(sha256sum < "$W/src/tools/$f" | cut -c1-64)
  b=$(git -C "$SRC" cat-file blob "HEAD:tools/$f" | sha256sum | cut -c1-64)
  [ "$a" = "$b" ] || { echo "archive of $f differs from its blob in HEAD"; exit 2; }
done
echo "HEAD $(git -C "$SRC" rev-parse --short HEAD); scripts = blobs of HEAD: k3_share.sh $(sha256sum < "$W/src/tools/k3_share.sh" | cut -c1-16) k3_share_paths.sh $(sha256sum < "$W/src/tools/k3_share_paths.sh" | cut -c1-16) k3_take.sh $(sha256sum < "$W/src/tools/k3_take.sh" | cut -c1-16)"
echo "program $PROG sha256 $(sha256sum < "$PROG" | cut -c1-16)"

# the one environment of every start (the old script and the program alike); the K3S_* names come only from the caller
runenv() {
  timeout 200 env -i PATH="$PATH" HOME="$HOME" LC_ALL=C.UTF-8 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 \
    GIT_AUTHOR_DATE="$GIT_AUTHOR_DATE" GIT_COMMITTER_DATE="$GIT_COMMITTER_DATE" "$@"
}
# main of the remote before the next run (the commit made by a run is judged against it)
mark() { M0=$(git --git-dir="$R" rev-parse -q --verify refs/heads/main 2>/dev/null); }
# go TAG CWD COMMAND... : runs the command in CWD; TAG.out, TAG.err and TAG.rc in the run folder D
go() {
  t=$1; cwd=$2; shift 2
  mark
  ( cd "$cwd" && runenv "$@" < /dev/null > "$O/$t.out" 2> "$O/$t.err" ); echo $? > "$O/$t.rc"
}
# the folder share, the old script or the program
share_F() {   # share_F TAG AGENT MESSAGE
  if [ "$WHICH" = old ]; then go "$1" "$A" sh tools/k3_share.sh "$2" "$3"
  else go "$1" "$A" K3S_KIND=folder K3S_AGENT="$2" K3S_MESSAGE="$3" "$PROG"; fi
}
# the paths share, the old script or the program
share_P() {   # share_P TAG MESSAGE-FILE PATH...
  t=$1; m=$2; shift 2
  if [ "$WHICH" = old ]; then go "$t" "$A" sh tools/k3_share_paths.sh "$m" "$@"
  else go "$t" "$A" K3S_KIND=paths K3S_MESSAGE="$m" K3S_PATHS="$(printf '%s\n' "$@")" "$PROG"; fi
}
# rec ID TAG : one row of the results for the run TAG (its files are the ones of go; M0 is the main before that run)
rec() {
  id=$1; t=$2
  so=$(sha256sum < "$O/$t.out" | cut -c1-64); se=$(sha256sum < "$O/$t.err" | cut -c1-64); rc=$(cat "$O/$t.rc")
  tree=none; author=none
  m1=$(git --git-dir="$R" rev-parse -q --verify refs/heads/main 2>/dev/null)
  if [ -n "$m1" ] && [ "$m1" != "$M0" ]; then
    au=$(git --git-dir="$R" log -1 --format=%an "$m1")
    case $au in
      testa|testc|tester-a)
        tree=$(git --git-dir="$R" rev-parse "$m1^{tree}"); author=$(git --git-dir="$R" log -1 --format='%an <%ae>' "$m1") ;;
    esac
  fi
  mt=$(git --git-dir="$R" rev-parse -q --verify 'refs/heads/main^{tree}')
  subj=$(git --git-dir="$R" log --reverse --format=%s refs/heads/main | tr '\t\r' '  ' | awk 'NR>1{printf " | "} {printf "%s",$0} END{print ""}')
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$so" "$se" "$rc" "$tree" "$author" "tree $mt: $subj" >> "$RES"
  printf '%s\t%s\t%s\n' "$id" "$O/$t.out" "$O/$t.err" >> "$IDX"
}
# na ID : the program cannot take this input (no argument words); the row says so
na() { printf '%s\tn/a\tn/a\tn/a\tn/a\tn/a\tn/a\n' "$1" >> "$RES"; printf '%s\tn/a\tn/a\n' "$1" >> "$IDX"; }
# combine TAG : the two concurrent runs a and c as one result (stdout and stderr of a, then of c; the exits as a,c)
combine() {
  cat "$O/a.out" "$O/c.out" > "$O/$1.out"; cat "$O/a.err" "$O/c.err" > "$O/$1.err"
  printf '%s,%s\n' "$(cat "$O/a.rc")" "$(cat "$O/c.rc")" > "$O/$1.rc"
}
# lock_wait : waits (at most 10 s) until the sharer started first holds the lock; its commit then lands first
lock_wait() {
  n=0; while [ ! -d "$A/.git/k3-share.lock" ] && [ $n -lt 200 ]; do sleep 0.05; n=$((n+1)); done
}
# start ID : a new run folder D with the base of CATALOGUE 8.2 (the checkout A, the remote R, the other agent b).
# D has the same path in both passes (a message of git or of the program names it); the outputs go to O, one folder per pass.
start() {
  D=$W/runs/$1; O=$W/out-$WHICH/$1; A=$D/a; R=$D/remote.git
  mkdir -p "$O" || exit 2
  rm -rf "$D" && mkdir -p "$D" || exit 2
  git init -q --bare -b main "$R" || exit 2
  git clone -q "$R" "$A" 2>/dev/null || exit 2
  git -C "$A" symbolic-ref HEAD refs/heads/main || exit 2
  git -C "$A" config user.name tester-a && git -C "$A" config user.email a@test.invalid || exit 2
  mkdir -p "$A/tools" "$A/dev/k3-work/testa" "$A/дела" || exit 2
  for f in k3_share.sh k3_take.sh k3_share_paths.sh docs_spec_manifest.py; do cp "$W/src/tools/$f" "$A/tools/" || exit 2; done
  printf '* text=auto eol=lf\n' > "$A/.gitattributes"
  printf 'keep one\n' > "$A/keep.txt"; printf 'change one\n' > "$A/change.txt"; printf 'gone one\n' > "$A/gone.txt"
  printf 'own\n' > "$A/dev/k3-work/testa/own.txt"
  printf 'note one\n' > "$A/dev/k3-work/testa/заметка.txt"
  printf 'old one\n' > "$A/дела/старый файл.txt"; printf 'extra one\n' > "$A/дела/лишний файл.txt"
  git -C "$A" add -A && git -C "$A" commit -q -m base && git -C "$A" push -q origin main || exit 2
  git clone -q "$R" "$D/b" 2>/dev/null || exit 2
  git -C "$D/b" config user.name tester-b && git -C "$D/b" config user.email b@test.invalid || exit 2
  mark
}
# moved_hook : b's commit 'b: change.txt' goes to side; then the pre-receive hook of CATALOGUE 8.3(b)
moved_hook() {
  ( cd "$D/b" && printf 'change two\n' > change.txt && git commit -qam 'b: change.txt' && git push -q origin HEAD:refs/heads/side ) || exit 2
  B1=$(git -C "$D/b" rev-parse HEAD)
  { printf '#!/bin/sh\nd=%s\nB1=%s\n' "$D" "$B1"; cat <<'HOOK'
env | grep '^GIT_' > "$d/hook.env"
if [ ! -e "$d/moved.flag" ]; then
  : > "$d/moved.flag"
  env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "$B1" 2> "$d/hook.err" || { echo "hook: update-ref failed, see hook.err" >&2; exit 1; }
  echo "test hook: main moved to $B1 during this push; the push is refused" >&2
  exit 1
fi
exit 0
HOOK
  } > "$R/hooks/pre-receive" && chmod +x "$R/hooks/pre-receive" || exit 2
}
# chain_setup : b makes the linear chain chain1 to chain5 (each adds chainK.txt) on base, pushed to side; then the hook of 8.3(c)
chain_setup() {
  : > "$D/chain.txt"
  ( cd "$D/b" && for n in 1 2 3 4 5; do printf 'chain %s\n' "$n" > "chain$n.txt" && git add "chain$n.txt" && git commit -qm "chain $n" && git rev-parse HEAD >> "$D/chain.txt" || exit 2; done && git push -q origin HEAD:refs/heads/side ) || exit 2
  echo 0 > "$D/counter"
  { printf '#!/bin/sh\nd=%s\n' "$D"; cat <<'HOOK'
n=$(cat "$d/counter"); n=$((n+1)); echo $n > "$d/counter"
B=$(sed -n "${n}p" "$d/chain.txt")
env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "$B" 2>> "$d/hook.err" || exit 1
echo "test hook: push $n refused, main moved to $B" >&2
exit 1
HOOK
  } > "$R/hooks/pre-receive" && chmod +x "$R/hooks/pre-receive" || exit 2
}
# refuse_hook : the refusing hook of 8.3(a)
refuse_hook() {
  printf '#!/bin/sh\necho "test hook: push refused" >&2\nexit 1\n' > "$R/hooks/pre-receive" && chmod +x "$R/hooks/pre-receive" || exit 2
}
# b_own_push : b changes own.txt and pushes it to main (the clash rows)
b_own_push() {
  ( cd "$D/b" && printf 'own from B\n' > dev/k3-work/testa/own.txt && git commit -qam 'b: own' && git push -q origin main ) || exit 2
}

# ---- the situations: each one starts from a new base; the rows of two-step situations are recorded after each step
s_S01_F() { start S01-F; share_F s1 testa one; rec S01-F s1; }
s_S01_P() { start S01-P; printf 'nothing\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S01-P s1; }
s_S02_F() { start S02-F; rm -f "$A/dev/k3-work/testa/own.txt"; share_F s1 testa two; rec S02-F s1; }
s_S02_P1() { start S02-P1; rm -f "$A/dev/k3-work/testa/own.txt"; printf 'two\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S02-P1 s1; }
s_S02_P2() { start S02-P2; rm -f "$A/dev/k3-work/testa/own.txt"; printf 'two\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" -dev/k3-work/testa/own.txt; rec S02-P2 s1; }
s_S03_F() {
  start S03-F; mkdir -p "$A/dev/k3-work/testc"; printf 'c\n' > "$A/dev/k3-work/testc/c.txt"; echo own2 >> "$A/dev/k3-work/testa/own.txt"
  share_F a testa 'three testa' &
  lock_wait; share_F c testc 'three testc' &
  wait
  combine ac; rec S03-F ac
}
s_S03_P() {
  start S03-P; mkdir -p "$A/dev/k3-work/testc"; printf 'c\n' > "$A/dev/k3-work/testc/c.txt"; echo own2 >> "$A/dev/k3-work/testa/own.txt"
  printf 'three testa\n' > "$D/msgA.txt"; printf 'three testc\n' > "$D/msgC.txt"
  share_P a "$D/msgA.txt" dev/k3-work/testa/own.txt &
  lock_wait; share_P c "$D/msgC.txt" dev/k3-work/testc/c.txt &
  wait
  combine ac; rec S03-P ac
}
s_S04_F() { start S04-F; moved_hook; echo own3 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa four; rec S04-F s1; }
s_S04_P() { start S04-P; moved_hook; echo own3 >> "$A/dev/k3-work/testa/own.txt"; printf 'four\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S04-P s1; }
s_S05_F() { start S05-F; mkdir "$A/.git/k3-share.lock"; share_F s1 testa five; rec S05-F s1; rmdir "$A/.git/k3-share.lock" 2>/dev/null; }
s_S05_P() { start S05-P; mkdir "$A/.git/k3-share.lock"; printf 'five\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S05-P s1; rmdir "$A/.git/k3-share.lock" 2>/dev/null; }
s_S06_F() { start S06-F; share_F s1 tsta six; rec S06-F s1; }
s_S06_P() { start S06-P; printf 'six\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/missing.txt; rec S06-P s1; }
s_S07_F() { start S07-F; printf 'кириллица\n' > "$A/dev/k3-work/testa/заметка 2.txt"; share_F s1 testa seven; rec S07-F s1; }
s_S07_P() { start S07-P; printf 'кириллица\n' > "$A/dev/k3-work/testa/заметка 2.txt"; printf 'seven\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" 'dev/k3-work/testa/заметка 2.txt'; rec S07-P s1; }
s_S08_F() { start S08-F; echo own8 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa "$(printf '\nWIP text')"; rec S08-F s1; }
s_S08_P() { start S08-P; echo own8 >> "$A/dev/k3-work/testa/own.txt"; printf '\nWIP text\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S08-P s1; }
s_S09_P1() { start S09-P1; printf 'outside\n' > "$D/outside.txt"; printf 'nine\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" ../outside.txt; rec S09-P1 s1; }
s_S09_P2() { start S09-P2; printf 'outside\n' > "$D/outside.txt"; printf 'nine\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" "$D/outside.txt"; rec S09-P2 s1; }
s_S10_F() { start S10-F; mkdir -p "$A/dev/k3-work/testa/sub"; echo new > "$A/dev/k3-work/testa/sub/new.txt"; share_F s1 testa ten; rec S10-F s1; }
s_S10_P1() { start S10-P1; mkdir -p "$A/dev/k3-work/testa/sub"; echo new > "$A/dev/k3-work/testa/sub/new.txt"; echo own10 >> "$A/dev/k3-work/testa/own.txt"; printf 'ten\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S10-P1 s1; }
s_S10_P2() { start S10-P2; mkdir -p "$A/dev/k3-work/testa/sub"; echo new > "$A/dev/k3-work/testa/sub/new.txt"; printf 'ten\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/sub/new.txt; rec S10-P2 s1; }
s_S11_F() { start S11-F; echo own11 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa eleven; rec S11-F1 s1; share_F s2 testa 'eleven again'; rec S11-F2 s2; }
s_S11_P() { start S11-P; echo own11 >> "$A/dev/k3-work/testa/own.txt"; printf 'eleven\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt dev/k3-work/testa/own.txt; rec S11-P s1; }
s_S12_F() {
  start S12-F; printf 'twelve\n' > "$D/msg.txt"
  if [ "$WHICH" = old ]; then go s1 "$A" sh tools/k3_share.sh testa; rec S12-F1 s1; go s2 "$A" sh tools/k3_share.sh; rec S12-F2 s2
  else go s1 "$A" K3S_KIND=folder K3S_AGENT=testa "$PROG"; rec S12-F1 s1; go s2 "$A" K3S_KIND=folder "$PROG"; rec S12-F2 s2; fi
}
s_S12_P() {
  start S12-P; printf 'twelve\n' > "$D/msg.txt"
  if [ "$WHICH" = old ]; then go s1 "$A" sh tools/k3_share_paths.sh "$D/msg.txt"; rec S12-P1 s1; go s2 "$A" sh tools/k3_share_paths.sh; rec S12-P2 s2
  else go s1 "$A" K3S_KIND=paths K3S_MESSAGE="$D/msg.txt" "$PROG"; rec S12-P1 s1; go s2 "$A" K3S_KIND=paths "$PROG"; rec S12-P2 s2; fi
}
s_S13_F() { start S13-F; echo own13 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa ""; rec S13-F s1; }
s_S13_P() { start S13-P; echo own13 >> "$A/dev/k3-work/testa/own.txt"; : > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S13-P s1; }
s_S14_F() { start S14-F; echo own14 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa nosuch.txt; rec S14-F s1; }
s_S14_P() {
  start S14-P; echo own14 >> "$A/dev/k3-work/testa/own.txt"
  share_P s1 "$D/nosuch.txt" dev/k3-work/testa/own.txt; rec S14-P1 s1
  mkdir "$D/msgdir"; share_P s2 "$D/msgdir" dev/k3-work/testa/own.txt; rec S14-P2 s2
}
s_S15_F() {
  start S15-F; mkdir "$A/.git/k3-share.lock"; : > "$A/.git/k3-share.4242"; : > "$A/.git/k3-share.4242.theirs"
  echo own15 >> "$A/dev/k3-work/testa/own.txt"
  share_F s1 testa fifteen; rec S15-F1 s1
  rmdir "$A/.git/k3-share.lock"; share_F s2 testa 'fifteen again'; rec S15-F2 s2
}
s_S15_P() {
  start S15-P; mkdir "$A/.git/k3-share.lock"; : > "$A/.git/k3-share.4242"; : > "$A/.git/k3-share.4242.theirs"
  echo own15 >> "$A/dev/k3-work/testa/own.txt"; printf 'fifteen\n' > "$D/msg.txt"
  share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S15-P1 s1
  rmdir "$A/.git/k3-share.lock"; printf 'fifteen again\n' > "$D/msg2.txt"
  share_P s2 "$D/msg2.txt" dev/k3-work/testa/own.txt; rec S15-P2 s2
}
s_S16_F() { start S16-F; chain_setup; echo own33 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa thirtythree; rec S16-F s1; }
s_S16_F_refuse() { start S16-F-refuse; refuse_hook; echo own33 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa thirtythree; rec S16-F-refuse s1; }
s_S16_P() { start S16-P; chain_setup; echo own33 >> "$A/dev/k3-work/testa/own.txt"; printf 'thirtythree\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S16-P s1; }
s_S16_P_refuse() { start S16-P-refuse; refuse_hook; echo own33 >> "$A/dev/k3-work/testa/own.txt"; printf 'thirtythree\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S16-P-refuse s1; }
s_S17_F_clash() { start S17-F-clash; b_own_push; echo own17 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa seventeen; rec S17-F-clash s1; }
s_S17_P() { start S17-P; echo own17 >> "$A/dev/k3-work/testa/own.txt"; echo n > "$A/dev/k3-work/testa/n.txt"; printf 'seventeen\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa; rec S17-P s1; }
s_S17_P_clash() { start S17-P-clash; b_own_push; echo own17 >> "$A/dev/k3-work/testa/own.txt"; echo n > "$A/dev/k3-work/testa/n.txt"; printf 'seventeen\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa; rec S17-P-clash s1; }
s_S18_F() { start S18-F; echo own18 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa "$(printf 'crlf subject\r\nsecond line')"; rec S18-F s1; }
s_S18_P() { start S18-P; echo own18 >> "$A/dev/k3-work/testa/own.txt"; printf 'crlf subject\r\nsecond line\r\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S18-P s1; }
s_S19_F() { start S19-F; echo own19 >> "$A/dev/k3-work/testa/own.txt"; share_F s1 testa 'say "hi" it'"'"'s $HOME'; rec S19-F s1; }
s_S19_F_unq() {
  start S19-F-unq; echo own19 >> "$A/dev/k3-work/testa/own.txt"
  if [ "$WHICH" = old ]; then go s1 "$A" sh tools/k3_share.sh testa say hi there; rec S19-F-unq s1; else na S19-F-unq; fi
}
s_S19_P() { start S19-P; echo own19 >> "$A/dev/k3-work/testa/own.txt"; printf '%s\n' 'say "hi" it'"'"'s $HOME' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/own.txt; rec S19-P s1; }
s_S19_P_argv() {
  start S19-P-argv; echo own19 >> "$A/dev/k3-work/testa/own.txt"
  if [ "$WHICH" = old ]; then go s1 "$A" sh tools/k3_share_paths.sh say hi dev/k3-work/testa/own.txt
  else go s1 "$A" K3S_KIND=paths K3S_MESSAGE=say K3S_PATHS="$(printf 'hi\ndev/k3-work/testa/own.txt')" "$PROG"; fi
  rec S19-P-argv s1
}
s_S20_F() { start S20-F; printf 'bin\000\001\r\n\377\376' > "$A/dev/k3-work/testa/data.bin"; share_F s1 testa twenty; rec S20-F s1; }
s_S20_P() { start S20-P; printf 'bin\000\001\r\n\377\376' > "$A/dev/k3-work/testa/data.bin"; printf 'twenty\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/data.bin; rec S20-P s1; }
s_S21_F() { start S21-F; echo x > "$A/dev/k3-work/testa/my note.txt"; share_F s1 testa twentyone; rec S21-F s1; }
s_S21_P() { start S21-P; echo x > "$A/dev/k3-work/testa/my note.txt"; printf 'twentyone\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" 'dev/k3-work/testa/my note.txt'; rec S21-P s1; }
s_S21_P_unq() { start S21-P-unq; echo x > "$A/dev/k3-work/testa/my note.txt"; printf 'twentyone\n' > "$D/msg.txt"; share_P s1 "$D/msg.txt" dev/k3-work/testa/my note.txt; rec S21-P-unq s1; }

scenarios() {
  s_S01_F; s_S01_P; s_S02_F; s_S02_P1; s_S02_P2; s_S03_F; s_S03_P; s_S04_F; s_S04_P
  s_S05_F; s_S05_P; s_S06_F; s_S06_P; s_S07_F; s_S07_P; s_S08_F; s_S08_P; s_S09_P1; s_S09_P2
  s_S10_F; s_S10_P1; s_S10_P2; s_S11_F; s_S11_P; s_S12_F; s_S12_P; s_S13_F; s_S13_P
  s_S14_F; s_S14_P; s_S15_F; s_S15_P; s_S16_F; s_S16_F_refuse; s_S16_P; s_S16_P_refuse
  s_S17_F_clash; s_S17_P; s_S17_P_clash; s_S18_F; s_S18_P; s_S19_F; s_S19_F_unq; s_S19_P; s_S19_P_argv
  s_S20_F; s_S20_P; s_S21_F; s_S21_P; s_S21_P_unq
}

# ---- the two passes: the old scripts, then the program; the same scenarios, a new base each time
for WHICH in old new; do
  case $WHICH in old) RES=$OUT/RESULTS-OLD.tsv ;; new) RES=$OUT/RESULTS-NEW.tsv ;; esac
  IDX=$W/index-$WHICH.tsv
  printf 'id\tstdout_sha256\tstderr_sha256\texit\ttree\tauthor\torigin_main_after\n' > "$RES"
  : > "$IDX"
  scenarios
  echo "$WHICH: $(tail -n +2 "$RES" | wc -l) rows in $RES"
done

# ---- COMPARE: the rows of both passes, id by id; the first difference is the first field (in order) that differs
compare() {
  C=$OUT/COMPARE.tsv
  printf 'id\tidentical\tfirst_difference\n' > "$C"
  tail -n +2 "$OUT/RESULTS-OLD.tsv" | cut -f1 | while IFS= read -r id; do
    o=$(awk -F'\t' -v k="$id" '$1==k' "$OUT/RESULTS-OLD.tsv")
    n=$(awk -F'\t' -v k="$id" '$1==k' "$OUT/RESULTS-NEW.tsv")
    if [ -z "$n" ]; then printf '%s\tno\tno row in RESULTS-NEW.tsv\n' "$id" >> "$C"; continue; fi
    if [ "$(printf '%s\n' "$n" | cut -f2)" = "n/a" ]; then printf '%s\tn/a\tnot run: the program takes no argument words, so the words after the first cannot reach it\n' "$id" >> "$C"; continue; fi
    if [ "$o" = "$n" ]; then printf '%s\tyes\t-\n' "$id" >> "$C"; continue; fi
    msg=; k=2
    for name in stdout_sha256 stderr_sha256 exit tree author origin_main_after; do
      a=$(printf '%s\n' "$o" | cut -f$k); b=$(printf '%s\n' "$n" | cut -f$k)
      if [ "$a" != "$b" ]; then
        case $name in
          stdout_sha256|stderr_sha256)
            col=2; [ "$name" = stderr_sha256 ] && col=3
            of=$(awk -F'\t' -v k="$id" -v c="$col" '$1==k{print $c}' "$W/index-old.tsv")
            nf=$(awk -F'\t' -v k="$id" -v c="$col" '$1==k{print $c}' "$W/index-new.tsv")
            L=$(cmp "$of" "$nf" 2>/dev/null | sed -n 's/.*line \([0-9][0-9]*\).*/\1/p'); [ -n "$L" ] || L=1
            msg="$name line $L: old [$(sed -n "${L}p" "$of" | tr '\t\r' '  ' | cut -c1-150)] new [$(sed -n "${L}p" "$nf" | tr '\t\r' '  ' | cut -c1-150)]" ;;
          *) msg="$name: old [$a] new [$b]" ;;
        esac
        break
      fi
      k=$((k+1))
    done
    printf '%s\tno\t%s\n' "$id" "$msg" >> "$C"
  done
}
compare
echo "COMPARE: $(tail -n +2 "$OUT/COMPARE.tsv" | cut -f2 | sort | uniq -c | tr '\n' ' ')"

# ---- a short view of every run for reading (outside the deliverables)
for WHICH in old new; do
  tail -n +2 "$OUT/RESULTS-$(echo $WHICH | tr a-z A-Z).tsv" | while IFS= read -r line; do
    id=$(printf '%s\n' "$line" | cut -f1); rc=$(printf '%s\n' "$line" | cut -f4)
    ix=$(awk -F'\t' -v k="$id" '$1==k' "$W/index-$WHICH.tsv")
    of=$(printf '%s\n' "$ix" | cut -f2); ef=$(printf '%s\n' "$ix" | cut -f3)
    printf '%s %s rc=%s | out: %s | err: %s\n' "$WHICH" "$id" "$rc" "$(head -n 2 "$of" 2>/dev/null | tr '\n\r\t' '   ' | cut -c1-120)" "$(head -n 2 "$ef" 2>/dev/null | tr '\n\r\t' '   ' | cut -c1-120)"
  done
done > "$W/show.txt"
echo "done; raw outputs in $W/runs, short view in $W/show.txt"
