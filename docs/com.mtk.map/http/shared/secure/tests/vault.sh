#!/bin/sh
# sh tests/vault.sh TOOL. The fixture uses only a fresh, private tree.
set -eu
test "$#" = 1
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
dir=$(cd "$here/.." && pwd)
umask 077
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
# Insert exits only into the copy used by this fault-injection build.
# Each checkpoint must actually fire or the parent refuses the test.
awk '
function point(n) { print "            MixVaultTest.point\\stop(" n ")" }
/^            if: State\\staging = 0 && c.mv_sync\(State\\file\) != 0$/ { point(1) }
/^            State\\file := c.mv_open\(State\\data target/ { point(7) }
/^            if: c.mv_sync\(State\\file\) != 0 \|\| c.mv_sync_dir/ { point(8) }
/^            if: marker\\publish\(\) = 0$/ { point(9) }
/^            removed :int c.mv_discard/ { point(10) }
/^            if: chain\\advance\(n\)/ { point(2) }
/^            ok :int bytes\\write\(fd buf length\) && c.mv_sync\(fd\)/ {
    print "            wrote :int bytes\\write(fd buf length)"
    point(3)
    print "            ok :int wrote && c.mv_sync(fd) = 0"
    next
}
/^            if: c.mv_publish\(State\\keys/ { point(4) }
/^            if: c.mv_sync_dir\(State\\keys\)/ { point(5) }
/^            c.memcpy\(State\\head State\\tip/ { point(6) }
{ print }
' "$dir/vault.lm2" > "$work/vault.lm2"
sh "$dir/build.sh" "$tool" "$work/check" "$here/vault_program.lm2" \
    "$here/vault_test.lm2" "$work/vault.lm2"
(
    cd "$work"
    mkdir keys data
    ./check/product/lmx || { rc=$?; echo "vault failed at $rc" >&2; exit "$rc"; }
    for f in keys/vault.key keys/vault.head data/vault.log; do
        test "$(stat -c %a "$f")" = 600
    done
    test ! -e keys/vault.next
    if LC_ALL=C grep -aEq 'owner-start|grant-steps|after-rename|snapshot-first|snapshot-last' keys/vault.head data/vault.log; then
        echo "clear text on disk" >&2
        exit 1
    fi
)
