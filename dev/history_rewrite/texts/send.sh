#!/bin/sh
# send.sh FOLDER.git URL_OF BRANCH_THERE OLD NEW: one branch of a server replaced, only if it stands at OLD as the caller names it (OLD 0 for a branch that is not there). URL_OF is a checkout whose origin holds the
# address: the address is never printed, nor what stands before the @ in it
F=$1; U=$2; B=$3; O=$4; N=$5; [ -n "$N" ] || { sed -n 2,3p "$0"; exit 2; }
a=$(git -C "$U" remote get-url origin); hide() { sed -E 's#(https?://)[^/@[:space:]]+@#\1#g'; }
h=$(GIT_TERMINAL_PROMPT=0 git ls-remote "$a" "refs/heads/$B" 2>/dev/null | cut -f1); [ "${h:-0}" = "$O" ] || { echo "STOP: $B stands at ${h:-nothing}, not at $O"; exit 3; }
git -C "$F" cat-file -e "$N^{commit}" || { echo "STOP: $N is not in $F"; exit 3; }
l=$O; [ "$O" = 0 ] && l=
GIT_TERMINAL_PROMPT=0 git -C "$F" push --atomic --force-with-lease="refs/heads/${B}:${l}" "$a" "${N}:refs/heads/${B}" 2>&1 | hide | grep -v '^remote: *$' | tail -8
h=$(GIT_TERMINAL_PROMPT=0 git ls-remote "$a" "refs/heads/$B" 2>/dev/null | cut -f1); [ "$h" = "$N" ] && echo "SENT $B $N" || { echo "NOT SENT: $B stands at $h"; exit 1; }
