#!/bin/sh
# helper, 26 December 2026: the third batch of trial rows for the share program: S18 (the CR bytes of a CRLF message, counted on
# main), F1 (an absolute PATH that main changed: the script's known fault, checked for the program), F2 (a ./docs/spec spelling:
# the check is not run by the script either), the docs/spec path (this program stops: it does not start the Python check), and
# 17Pclash (a directory that main changed a file of: the directory is listed). Scratch: /tmp/share-trial-helper/trial3.
set -u
PROG=${1:-/tmp/share-trial-helper/cases/share1/product/lmx}
W=/tmp/share-trial-helper/trial3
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

# --- S18 the CR bytes of a CRLF message (paths): two CRLF pairs in the file, two CR bytes in the commit
base S18R; d=$W/S18R; printf 'own18\n' >> "$d/a/dev/k3-work/testa/own.txt"
printf 'crlf subject\r\nsecond line\r\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=dev/k3-work/testa/own.txt; run S18R; unset K3S_KIND K3S_MESSAGE K3S_PATHS
echo "  CR bytes in the commit of main: $(git --git-dir="$d/remote.git" cat-file commit main | tr -cd '\r' | wc -c)"

# --- F1 an absolute PATH that main changed: the script reverts main's change (known fault); the program is checked for it
base F1A; d=$W/F1A
printf 'change two\n' > "$d/b/change.txt"; git -C "$d/b" commit -q -am 'b: change' && git -C "$d/b" push -q origin main
printf 'f1\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS="$d/a/change.txt"; run F1A; unset K3S_KIND K3S_MESSAGE K3S_PATHS
echo "  change.txt on main: $(git --git-dir="$d/remote.git" show main:change.txt)"

# --- F2 a ./docs/spec spelling is not matched by the check, in the script or in the program; the plain spelling stops
base F2A; d=$W/F2A; mkdir -p "$d/a/docs/spec"; printf 'page\n' > "$d/a/docs/spec/page.txt"; printf 'f2\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=./docs/spec/page.txt; run F2A; unset K3S_KIND K3S_MESSAGE K3S_PATHS
base DOCSPEC; d=$W/DOCSPEC; mkdir -p "$d/a/docs/spec"; printf 'page\n' > "$d/a/docs/spec/page.txt"; printf 'ds\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=docs/spec/page.txt; run DOCSPEC; unset K3S_KIND K3S_MESSAGE K3S_PATHS

# --- 17Pclash: a directory with a file that main changed here too: STOP 8 lists the directory
base 17PC; d=$W/17PC
printf 'own from B\n' > "$d/b/dev/k3-work/testa/own.txt"; git -C "$d/b" commit -q -am 'b: own' && git -C "$d/b" push -q origin main
printf 'own17\n' >> "$d/a/dev/k3-work/testa/own.txt"; printf 'seventeen\n' > "$d/msg.txt"
export K3S_KIND=paths K3S_MESSAGE="$d/msg.txt" K3S_PATHS=dev/k3-work/testa; run 17PC; unset K3S_KIND K3S_MESSAGE K3S_PATHS
echo "=== end of the third trial"
