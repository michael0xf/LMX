#!/bin/sh
# From the repository root, sh docs/com.mtk.map/lmx_commander/native/tests/operations.sh TOOL
set -eu
test "$#" = 1
tool=$(realpath "$1")
port=$PWD/docs/com.mtk.map/lmx_commander/native
. tools/lmx_dev/target_row.sh
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP TERM INT
mkdir -p "$work/src/modules" "$work/bin" "$work/run"
cp "$port/operations.lm2" "$work/src/modules/"
cp "$port/tests/operations.lm2" "$work/src/modules/check.lm2"
printf 'recipe:\n    packages: modules\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf '%s\n' 'FsCheck.test\run()' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/bin"
"${CC:-tcc}" $CFLAGS -I"$port" -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
(
    cd "$work/run"
    touch .test-created-here
    mkdir -p tree/sub tree/empty merge/sub outside unlink many
    printf abc >tree/a
    printf 1234 >tree/sub/b
    printf held >merge/sub/b
    printf safe >outside/keep
    ln -s outside link
    ln -s ../outside unlink/link
    printf old >before
    printf old >victim
    printf new >other
    dd if=/dev/zero of=large bs=1048576 count=3 status=none
    printf 'tail' | dd of=large bs=1 seek=3145724 conv=notrunc status=none
    # With LMX_FS_STRESS=100000 this tests a large single directory.
    seq "${LMX_FS_STRESS:-300}" | sed 's,^,many/,' | xargs touch
    "$work/bin/lmx" || { rc=$?; echo "failed file operation check $rc" >&2; exit "$rc"; }
    test ! -e never && test ! -e unfinished && test ! -e moved || exit 1
    test ! -e many && test ! -e unlink && test ! -e outside/surprise || exit 1
    test -z "$(find . -name '.lmx-part-*' -print)"
    test "$(cat conflict)" = held
    test "$(cat outside/keep)" = safe
    test "$(cat victim)" = new
    test "$(cat after)" = old
    test "$(cat 'new folder/tree/sub/b')" = 1234
    cmp large late
    diff -r 'new folder/tree' merge
)
echo 'PASS: file operations, directory merge, publication conflict, retry, cancellation, links and changed identity'
