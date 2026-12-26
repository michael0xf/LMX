#!/bin/sh
# helper, 26 December 2026: trial of the share program (share.lm2, built by build_case.sh as NAME share1) on bare origins made here.
# Each row: the base of CATALOGUE.md 8.2 (a bare remote, checkout a of agent testa, another agent b), the edit of the row, the
# program run in a with its inputs in the environment (K3S_KIND, K3S_AGENT, K3S_MESSAGE, K3S_PATHS, K3_WHO), then the state of
# origin main and of the checkout. Scratch: /tmp/share-trial-helper/trial (WSL). Nothing outside it is written; the checkout of
# the repository is not touched. Usage (in WSL): sh run_trials.sh [PROGRAM]
set -u
PROG=${1:-/tmp/share-trial-helper/cases/share1/product/lmx}
W=/tmp/share-trial-helper/trial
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

# run ROW: the program in the checkout of row ROW; prints its exit, stdout, stderr; then main and the checkout
run() {
    row=$1; d=$W/$row; a=$d/a; r=$d/remote.git
    ( cd "$a" && "$PROG" > "$d/out.txt" 2> "$d/err.txt" ); rc=$?
    echo "=== $row: exit $rc"
    sed 's/^/  out| /' "$d/out.txt" | head -n 8
    [ -s "$d/err.txt" ] && sed 's/^/  err| /' "$d/err.txt" | head -n 4
    echo "  main: $(git --git-dir="$r" log --oneline -1 main 2>/dev/null) | files: $(git --git-dir="$r" ls-tree -r --name-only main 2>/dev/null | tr '\n' ' ' | cut -c1-240)"
    echo "  checkout status: $(git -C "$a" status --short 2>/dev/null | tr '\n' ' ' | cut -c1-200) | lock: $( [ -d "$a/.git/k3-share.lock" ] && echo held || echo none) | leftover: $(ls "$a/.git" 2>/dev/null | grep -c '^k3-share\.[0-9]*$')"
}

# --- S01 nothing changed (folder and paths)
base S01F
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=one; run S01F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
base S01P; printf 'nothing\n' > "$W/S01P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S01P/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S01P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S02 a file deleted: folder commits the deletion; paths refuses without the minus, commits with it
base S02F; rm -f "$W/S02F/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=two; run S02F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
base S02P1; rm -f "$W/S02P1/a/dev/k3-work/testa/own.txt"; printf 'two\n' > "$W/S02P1/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S02P1/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S02P1; unset K3S_KIND K3S_MESSAGE K3S_PATHS
base S02P2; rm -f "$W/S02P2/a/dev/k3-work/testa/own.txt"; printf 'two\n' > "$W/S02P2/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S02P2/msg.txt" K3S_PATHS=-dev/k3-work/testa/own.txt; run S02P2; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S06 a wrong path (no lock, no fetch)
base S06F
export K3S_KIND=folder K3S_AGENT=tsta K3S_MESSAGE=six; run S06F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
base S06P; printf 'six\n' > "$W/S06P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S06P/msg.txt" K3S_PATHS=dev/k3-work/testa/missing.txt; run S06P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S12 no paths / no agent: usage, exit 2
base S12F
export K3S_KIND=folder K3S_MESSAGE=twelve; run S12F; unset K3S_KIND K3S_MESSAGE
base S12P; printf 'twelve\n' > "$W/S12P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S12P/msg.txt"; run S12P; unset K3S_KIND K3S_MESSAGE

# --- S13 an empty message: folder usage; paths commits with an empty message
base S13F
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=""; run S13F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
base S13P; : > "$W/S13P/msg.txt"; printf 'own13\n' >> "$W/S13P/a/dev/k3-work/testa/own.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S13P/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S13P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S14 a missing message file: paths usage; folder commits the argument text
base S14P; printf 'own14\n' >> "$W/S14P/a/dev/k3-work/testa/own.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S14P/nosuch.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S14P; unset K3S_KIND K3S_MESSAGE K3S_PATHS
base S14F; printf 'own14\n' >> "$W/S14F/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=nosuch.txt; run S14F; unset K3S_KIND K3S_AGENT K3S_MESSAGE

# --- S10 a file in a subfolder: folder takes it; paths takes it only when named
base S10F; mkdir -p "$W/S10F/a/dev/k3-work/testa/sub"; printf 'new\n' > "$W/S10F/a/dev/k3-work/testa/sub/new.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=ten; run S10F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
base S10P1; mkdir -p "$W/S10P1/a/dev/k3-work/testa/sub"; printf 'new\n' > "$W/S10P1/a/dev/k3-work/testa/sub/new.txt"
printf 'own10\n' >> "$W/S10P1/a/dev/k3-work/testa/own.txt"; printf 'ten\n' > "$W/S10P1/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S10P1/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S10P1; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S11 the same share twice: the second is nothing new
base S11F; printf 'own11\n' >> "$W/S11F/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=eleven; run S11F; run S11F; unset K3S_KIND K3S_AGENT K3S_MESSAGE

# --- S07 a Cyrillic name, S21 a path with spaces, S20 a binary file (paths)
base S07P; printf 'kirill\n' > "$W/S07P/a/dev/k3-work/testa/zametka 2.txt"; printf 'seven\n' > "$W/S07P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S07P/msg.txt" K3S_PATHS="dev/k3-work/testa/zametka 2.txt"; run S07P; unset K3S_KIND K3S_MESSAGE K3S_PATHS
base S20P; printf 'bin\000\001\r\n\377\376' > "$W/S20P/a/dev/k3-work/testa/data.bin"; printf 'twenty\n' > "$W/S20P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S20P/msg.txt" K3S_PATHS=dev/k3-work/testa/data.bin; run S20P; unset K3S_KIND K3S_MESSAGE K3S_PATHS
base S21P; echo x > "$W/S21P/a/dev/k3-work/testa/my note.txt"; printf 'twentyone\n' > "$W/S21P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S21P/msg.txt" K3S_PATHS="dev/k3-work/testa/my note.txt"; run S21P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S17 a directory as a path (paths takes it recursively)
base S17P; echo n > "$W/S17P/a/dev/k3-work/testa/n.txt"; printf 'seventeen\n' > "$W/S17P/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$W/S17P/msg.txt" K3S_PATHS=dev/k3-work/testa; run S17P; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- S08 a message that starts with a newline; S19 quotes in the message (folder)
base S08F; printf 'own8\n' >> "$W/S08F/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE="$(printf '\nWIP text')"; run S08F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
base S19F; printf 'own19\n' >> "$W/S19F/a/dev/k3-work/testa/own.txt"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE='say "hi" it'"'"'s $HOME'; run S19F; unset K3S_KIND K3S_AGENT K3S_MESSAGE

# --- S05 the lock held (about one minute of retries), S15 a stale lock
base S05F; mkdir "$W/S05F/a/.git/k3-share.lock"
export K3S_KIND=folder K3S_AGENT=testa K3S_MESSAGE=five; run S05F; unset K3S_KIND K3S_AGENT K3S_MESSAGE
echo "  lock after S05: $(ls -d "$W/S05F/a/.git/k3-share.lock" 2>/dev/null || echo gone)"
echo "=== end of the trial"
