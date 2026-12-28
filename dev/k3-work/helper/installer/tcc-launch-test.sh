#!/bin/sh
# tcc-launch-test.sh (helper, 28 December 2026): the launcher tcc-launch.sh installed the way the installer would install it (a folder
# tcc@2025.10.27 with tcc_dist copied from the wheel and the launcher as tcc), then used with NO flags: hello.c; a richer program (long double, va_list,
# unsigned 64-bit division); the compile-only mode; a run from another folder; a program with a syntax error (expected: a refusal with its words).
# Each step prints its exit code and the first line of its output. Through tools/lmx_dev/room_wsl.sh only.
set -u
SRC=/tmp/k3-install-test/tcc-hand/unpacked/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist
LAUNCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/installer/tcc-launch.sh
ROOT=/tmp/k3-helper-tcc-launch
rm -rf "$ROOT"
mkdir -p "$ROOT/tcc@2025.10.27" "$ROOT/work" || exit 2
cp -r "$SRC" "$ROOT/tcc@2025.10.27/tcc_dist" || exit 2
cp "$LAUNCH" "$ROOT/tcc@2025.10.27/tcc" || exit 2
chmod +x "$ROOT/tcc@2025.10.27/tcc" || exit 2
L="$ROOT/tcc@2025.10.27/tcc"
cp /tmp/k3-install-test/linux-out/hello.c "$ROOT/work/hello.c" || exit 2
cat > "$ROOT/work/rich.c" <<'EOF'
#include <stdio.h>
#include <stdarg.h>
static int sum(int n, ...)
{
    va_list ap;
    int s = 0;
    va_start(ap, n);
    for (int i = 0; i < n; i++) s += va_arg(ap, int);
    va_end(ap);
    return s;
}
int main(void)
{
    long double x = 1.5L;
    unsigned long long big = 18446744073709551615ULL;
    printf("%d %.2f %llu %d\n", sum(3, 1, 2, 3), (double)(x * 2.0L), big / 3ULL, (int)x);
    return 0;
}
EOF
cat > "$ROOT/work/bad.c" <<'EOF'
#include <stdio.h>
int main(void)
{
    printf("%d\n", 1
    return 0;
}
EOF
cd "$ROOT/work" || exit 2
echo "== 1 hello.c with no flags"
"$L" hello.c -o hello > h1.out 2>&1; echo "exit $?"; head -n 2 h1.out
if [ -x ./hello ]; then ./hello; echo "run exit $?"; fi
echo "== 2 rich.c with no flags (expected: 6 3.00 6148914691236517205 1)"
"$L" rich.c -o rich > r1.out 2>&1; echo "exit $?"; head -n 2 r1.out
if [ -x ./rich ]; then ./rich; echo "run exit $?"; fi
echo "== 3 compile only: tcc -c hello.c -o hello.o"
"$L" -c hello.c -o hello.o > c1.out 2>&1; echo "exit $?"; head -n 2 c1.out; ls -l hello.o 2>&1
echo "== 4 from another folder (cd /), the source given by its full path"
cd / || exit 2
"$L" "$ROOT/work/hello.c" -o "$ROOT/work/hello_far" > "$ROOT/work/f1.out" 2>&1; echo "exit $?"; head -n 2 "$ROOT/work/f1.out"
if [ -x "$ROOT/work/hello_far" ]; then "$ROOT/work/hello_far"; echo "run exit $?"; fi
echo "== 5 a program with a syntax error (expected: refusal, exit not 0)"
cd "$ROOT/work" || exit 2
"$L" bad.c -o bad > b1.out 2>&1; echo "exit $?"; head -n 3 b1.out
echo "== 6 through a symlink named tcc in another folder (the installer may link it onto the PATH)"
mkdir -p "$ROOT/bin" || exit 2
ln -sf "$L" "$ROOT/bin/tcc" || exit 2
cd "$ROOT/work" || exit 2
"$ROOT/bin/tcc" hello.c -o hello_link > k1.out 2>&1; echo "exit $?"; head -n 2 k1.out
if [ -x ./hello_link ]; then ./hello_link; echo "run exit $?"; fi
echo "== done"
