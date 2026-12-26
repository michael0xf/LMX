#!/bin/sh
# helper, 26 December 2026: the second batch of trial rows for the share program (share.lm2, built as NAME share1): the rows
# that need a hook on the bare origin (S04 main moved, S16 five refusals), a second sharer (S03), a stale lock (S15), a clash
# (17Fclash), a changed file not named (F11), a path outside the checkout (S09), CRLF in the message (S18) and a Cyrillic name
# (S07). The same base as run_trials.sh (CATALOGUE.md 8.2). Scratch: /tmp/share-trial-helper/trial2 (WSL). Usage: sh run_trials2.sh
set -u
PROG=${1:-/tmp/share-trial-helper/cases/share1/product/lmx}
W=/tmp/share-trial-helper/trial2
[ -x "$PROG" ] || { echo "no program at $PROG"; exit 2; }
rm -rf "$W" && mkdir -p "$W" || exit 2

base() {
    d=$W/$1
    mkdir -p "$d" && git init -q --bare -b main "$d/remote.git" || exit 2
    git clone -q "$d/remote.git" "$d/a" 2>/dev/null || exit 2
    cd "$d/a" || exit 2
    git symbolic-ref HEAD refs/heads/main
    git config user.name tester-a && git config user.email a@test.invalid
    mkdir -p dev/k3-work/testa
    printf '* text=auto eol=lf\n' > .gitattributes
    printf 'keep one\n' > keep.txt; printf 'change one\n' > change.txt; printf 'gone one\n' > gone.txt
    printf 'own\n' > dev/k3-work/testa/own.txt
    git add -A && git commit -q -m base && git push -q origin main 2>/dev/null
    git clone -q "$d/remote.git" "$d/b" 2>/dev/null
    git -C "$d/b" config user.name tester-b && git -C "$d/b" config user.email b@test.invalid
    cd "$W" || exit 2
}

run() {
    row=$1; d=$W/$row; a=$d/a; r=$d/remote.git
    ( cd "$a" && "$PROG" > "$d/out.txt" 2> "$d/err.txt" ); rc=$?
    echo "=== $row: exit $rc"
    sed 's/^/  out| /' "$d/out.txt" | head -n 8
    [ -s "$d/err.txt" ] && sed 's/^/  err| /' "$d/err.txt" | head -n 4
    echo "  main: $(git --git-dir="$r" log --oneline -3 main 2>/dev/null | tr '\n' ';' | cut -c1-200) | files: $(git --git-dir="$r" ls-tree -r --name-only main 2>/dev/null | tr '\n' ' ' | cut -c1-200)"
    echo "  checkout: $(git -C "$a" status --short 2>/dev/null | tr '\n' ' ' | cut -c1-160) | lock: $( [ -d "$a/.git/k3-share.lock" ] && echo held || echo none)"
}

# --- S04 main moved meanwhile: b pushes a change to change.txt to side and the first push of the share is refused by a hook that moves main
base S04F; d=$W/S04F
printf 'change two\n' > "$d/b/change.txt"; git -C "$d/b" commit -q -am 'b: change.txt' && git -C "$d/b" push -q origin HEAD:refs/heads/side
B1=$(git -C "$d/b" rev-parse HEAD)
cat > "$d/remote.git/hooks/pre-receive" <<EOF
#!/bin/sh
if [ ! -e "$d/moved.flag" ]; then
  : > "$d/moved.flag"
  env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "$B1" 2> "$d/hook.err" || { echo "hook: update-ref failed" >&2; exit 1; }
  echo "test hook: main moved to $B1 during this push; the push is refused" >&2
  exit 1
fi
exit 0
EOF
chmod +x "$d/remote.git/hooks/pre-receive"
printf 'own3\n' >> "$d/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=four; run S04F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
echo "  change.txt on disk: $(cat "$d/a/change.txt")"

# --- S16 five refusals: each push moves main to the next of five commits and is refused: STOP 7, main ends at chain5
base S16F; d=$W/S16F
i=1; while [ $i -le 5 ]; do printf 'chain%s\n' "$i" > "$d/b/chain$i.txt"; git -C "$d/b" add -A && git -C "$d/b" commit -q -m "chain $i"; git -C "$d/b" rev-parse HEAD >> "$d/chain.txt"; i=$((i+1)); done
git -C "$d/b" push -q origin HEAD:refs/heads/side; echo 0 > "$d/counter"
cat > "$d/remote.git/hooks/pre-receive" <<EOF
#!/bin/sh
n=\$(cat "$d/counter"); n=\$((n+1)); echo \$n > "$d/counter"
B=\$(sed -n "\${n}p" "$d/chain.txt")
env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "\$B" 2>> "$d/hook.err" || exit 1
echo "test hook: push \$n refused, main moved to \$B" >&2
exit 1
EOF
chmod +x "$d/remote.git/hooks/pre-receive"
printf 'own33\n' >> "$d/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=thirtythree; run S16F; unset K3S_KIND K3S_AGENT K3S_MESSAGE

# --- S03 two sharers at once: both succeed, two commits, both changes on main
base S03F; d=$W/S03F
mkdir -p "$d/a/dev/k3-work/testc"; printf 'c\n' > "$d/a/dev/k3-work/testc/c.txt"; printf 'own2\n' >> "$d/a/dev/k3-work/testa/own.txt"
( export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE='three testa'; cd "$d/a" && "$PROG" > "$d/o1.txt" 2> "$d/e1.txt"; echo "$?" > "$d/rc1.txt" ) &
( export K3S_KIND=folder K3S_AGENT=testc K3S_MESSAGE='three testc'; cd "$d/a" && "$PROG" > "$d/o2.txt" 2> "$d/e2.txt"; echo "$?" > "$d/rc2.txt" ) &
wait
echo "=== S03F: exits $(cat "$d/rc1.txt") $(cat "$d/rc2.txt")"; cat "$d/o1.txt" "$d/o2.txt" | sed 's/^/  out| /'
echo "  main: $(git --git-dir="$d/remote.git" log --oneline -3 main | tr '\n' ';') | files: $(git --git-dir="$d/remote.git" ls-tree -r --name-only main | tr '\n' ' ')"
echo "  checkout: $(git -C "$d/a" status --short | tr '\n' ' ') | lock: $( [ -d "$d/a/.git/k3-share.lock" ] && echo held || echo none)"

# --- S15 a stale lock: exit 3 until it is removed by hand; the leftover files stay
base S15F; d=$W/S15F
mkdir "$d/a/.git/k3-share.lock"; : > "$d/a/.git/k3-share.4242"; : > "$d/a/.git/k3-share.4242.theirs"
printf 'own15\n' >> "$d/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=fifteen; run S15F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
rmdir "$d/a/.git/k3-share.lock"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE='fifteen again'; run S15F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
echo "  leftovers: $(ls "$d/a/.git" | grep '^k3-share' | tr '\n' ' ')"

# --- 17Fclash: a folder file changed here and on main: stop 8, nothing pushed
base S17F; d=$W/S17F
printf 'own from B\n' > "$d/b/dev/k3-work/testa/own.txt"; git -C "$d/b" commit -q -am 'b: own' && git -C "$d/b" push -q origin main
printf 'own17\n' >> "$d/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=seventeen; run S17F; unset K3S_KIND K3S_AGENT K3S_MESSAGE

# --- F11: a file changed here and on main but not named: left as it is, exit 0, the commit is made
base F11P; d=$W/F11P
printf 'change two\n' > "$d/b/change.txt"; git -C "$d/b" commit -q -am 'b: change' && git -C "$d/b" push -q origin main
printf 'local\n' > "$d/a/change.txt"; printf 'own11\n' >> "$d/a/dev/k3-work/testa/own.txt"; printf 'f11\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run F11P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S09 a path outside the checkout: git refuses it, exit 6, nothing committed
base S09P; d=$W/S09P; echo outside > "$d/outside.txt"; printf 'nine\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=../outside.txt; run S09P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S18 CRLF in the message (paths): the bytes are kept
base S18P; d=$W/S18P; printf 'own18\n' >> "$d/a/dev/k3-work/testa/own.txt"; printf 'crlf subject\r\nsecond line\r\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S18P; unset K3S_KIND K3S_MESSAGE K3S_PATHS
echo "  message bytes: $(git --git-dir="$d/remote.git" log -1 --format=%B main | od -c | head -n 2 | tr -s ' ' | tr '\n' ' ' | cut -c1-160)"

# --- S07 a Cyrillic name (paths): committed, the name printed raw on main
base S07R; d=$W/S07R; printf 'kirill\n' > "$d/a/dev/k3-work/testa/заметка 2.txt"; printf 'seven\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS="dev/k3-work/testa/заметка 2.txt"; run S07R; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S20 a binary file (paths): byte-equal on main
base S20B; d=$W/S20B; printf 'bin\000\001\r\n\377\376' > "$d/a/dev/k3-work/testa/data.bin"; printf 'twenty\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=dev/k3-work/testa/data.bin; run S20B; unset K3S_KIND K3S_MESSAGE K3S_PATHS
git -C "$d/a" show HEAD:dev/k3-work/testa/data.bin > "$d/main-bin.txt" 2>/dev/null
echo "  byte-equal on main: $(git --git-dir="$d/remote.git" cat-file -p main:dev/k3-work/testa/data.bin | cmp - "$d/a/dev/k3-work/testa/data.bin" && echo yes || echo no)"
echo "=== end of the second trial"
