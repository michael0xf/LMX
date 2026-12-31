#!/bin/sh
# From the repository root, sh docs/com.mtk.map/lmx_commander/native/tests/text.sh TOOL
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
trap 'chmod 0700 "$work/run/through" 2>/dev/null || :; rm -rf "$work"' EXIT
trap 'exit 1' HUP TERM INT
mkdir -p "$work/src/modules" "$work/bin" "$work/run"
cp "$port/operations.lm2" "$port/text.lm2" "$work/src/modules/"
cp "$port/tests/text.lm2" "$work/src/modules/check.lm2"
printf 'recipe:\n    packages: modules\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf '%s\n' 'TextCheck.tests\run()' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/bin"
"${CC:-tcc}" $CFLAGS -I"$port" -o "$work/bin/lmx" "$work/bin/lmx.c" $LIBS
(
    cd "$work/run"
    touch .test-created-here
    printf 'Аβ🌍\r\nline1\r\nline2\r\n' >unicode
    printf 'А🌍\r\nnew!\r\nline1\r\nline2\r\n' >expected
    chmod 0640 unicode
    dd if=/dev/zero of=large bs=1048576 count=3 2>/dev/null
    { printf x; cat large; } >kept
    printf independent >external
    printf busy >rescue
    touch empty
    ln -s empty link
    mkdir -p through/home
    touch through/leaf through/home/file
    ln -s through alias
    chmod 0111 through
    printf x | dd of=sparse bs=1 seek=5368709119 2>/dev/null
    "$work/bin/lmx" || { rc=$?; echo "failed text check $rc" >&2; exit "$rc"; }
    chmod 0700 through
    cmp expected unicode
    case $(uname -s) in
        Darwin) test "$(stat -f %Lp unicode)" = 640 ;;
        *) test "$(stat -c %a unicode)" = 640 ;;
    esac
    test "$(cat large)" = independent
    test "$(cat held)" = busy
    test "$(cat empty)" = 1
    test -z "$(find . -name '.lmx-part-*' -print)"
    cmp kept rescue
)
echo 'PASS: text, UTF-8, CRLF, search, edit, save, cancel, conflict, Save As and 5 GiB sparse input'
