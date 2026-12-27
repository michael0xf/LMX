#!/bin/sh
# From the repository root, sh docs/com.mtk.map/lmx_commander/native/tests/operations.sh TOOL
set -eu
test "$#" = 1
tool=$(realpath "$1")
port=$PWD/docs/com.mtk.map/lmx_commander/native
. tools/lmx_dev/target_row.sh
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
work=$(mktemp -d)
volume=
trap 'rm -rf "$work"; if test -n "$volume"; then rm -rf "$volume"; fi' EXIT
unset LMX_CHECK_VOLUME
if test -w /dev/shm && test "$(stat -c %d "$work")" != "$(stat -c %d /dev/shm)"; then
    volume=$(mktemp -d /dev/shm/lmx-volume.XXXXXXXX)
    export LMX_CHECK_VOLUME="$volume"
    df -T "$work" "$volume"
fi
trap 'exit 1' HUP TERM INT
mkdir -p "$work/src/modules" "$work/bin" "$work/run"
cp "$port/operations.lm2" "$work/src/modules/"
cp "$port/tests/operations.lm2" "$work/src/modules/check.lm2"
printf 'recipe:\n    packages: modules\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf '%s\n' 'FsCheck.test\run()' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/bin"
# Real syscalls except for the named fault injections. Simulate a filesystem
# rejecting RENAME_NOREPLACE, a denied publication and an unsupported link.
mkdir "$work/shim"
cat >"$work/shim/port_operations.h" <<'HEADER'
#include "native_operations.h"
static int cmd_check_count, cmd_check_denied;
static int cmd_check_events(void) { return cmd_check_count; }
static int cmd_check_rename(int src, const char *a, int dst, const char *b) {
    if (!strncmp(b, "fallback-", 9) || !strcmp(b, "unsupported")) {
        ++cmd_check_count; errno = EINVAL; return -1;
    }
    if (!strcmp(b, "denied") && !cmd_check_denied++) {
        ++cmd_check_count; errno = EACCES; return -1;
    }
    return nc_rename_exclusive(src, a, dst, b);
}
static int cmd_check_link(int src, const char *a, int dst, const char *b, int flags) {
    if (!strcmp(b, "unsupported")) { errno = EOPNOTSUPP; return -1; }
    return linkat(src, a, dst, b, flags);
}
#undef nc_rename_exclusive
#define nc_rename_exclusive cmd_check_rename
#define linkat cmd_check_link
HEADER
cp "$port/port_operations.h" "$work/shim/native_operations.h"
mkdir -p "$work/ports" && cp "$port/../ports/rename_exclusive.h" "$work/ports/"
"${CC:-tcc}" $CFLAGS -I"$work/shim" -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
(
    cd "$work/run"
    touch .test-created-here
    mkdir -p links/sub skip/sub cross
    printf original >cross/file
    printf preserved >skip/sub/b
    printf restored >vanish
    printf fallback >fallback-from
    printf untouched >fallback-held
    ln -s missing links/sub/dangling
    ln -s ../../outside links/sub/relative
    ln -s .. links/sub/loop
    mkfifo links/sub/pipe
    printf OK >links/sub/plain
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
    dd if=/dev/zero of=large bs=1048576 count=3 2>/dev/null
    printf 'tail' | dd of=large bs=1 seek=3145724 conv=notrunc 2>/dev/null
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
    test "$(readlink mirrored/sub/dangling)" = missing
    test "$(readlink mirrored/sub/relative)" = ../../outside
    test "$(readlink mirrored/sub/loop)" = ..
    test ! -e mirrored/sub/pipe
    test "$(cat mirrored/sub/plain)" = OK
    test "$(cat skip/sub/b)" = preserved
    cmp skip/a merge/a
    cmp vanish restored
    test ! -e no-output
    test ! -e unsupported
    test ! -e fallback-from
    test "$(cat fallback-held)" = untouched
    test "$(cat fallback-move)" = fallback
    cmp fallback-move fallback-copy
    cmp fallback-move denied
    if test -n "$volume"; then
        test -d cross
        test ! -e cross/file
        test "$(cat "$volume/cross/file")" = original
        cmp "$volume/moved" "$volume/cross/file"
        echo 'PASS: directory EXDEV does not remove the source, file EXDEV moves after publication'
    fi
    cmp large late
    diff -r 'new folder/tree' merge
)
echo 'PASS: file operations, directory merge, publication conflict, retry, skip report, cancellation, symlinks, FIFO, forced EINVAL and changed identity'
