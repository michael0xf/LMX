#!/bin/sh
# tcc-launch-test.sh (helper, 28 December 2026; extended the same day after opus's checks): the launcher tcc-launch.sh installed the way the installer
# would install it (a folder tcc@2025.10.27 with tcc_dist copied from the wheel and the launcher as tcc). Then, with NO flags: hello.c; a richer program
# (long double, va_list, unsigned 64-bit division); compile only; a run from another folder; a program with a syntax error (a refusal with its words);
# a symlink named tcc. Then: -lm; -E; -S (this tcc has no -S: the launcher and the wheel's tcc refuse it alike); -shared, and a program that calls the
# library; -run; -nostdlib given by the user. Then the runs without an input file (-v, -h, --version, -print-search-dirs, no arguments): the launcher
# must print and exit exactly as the wheel's own tcc does, because it adds nothing to them. Each step prints its exit codes and its first line.
# Through tools/lmx_dev/room_wsl.sh only. The output names no account: sizes are printed with wc -c, never ls -l.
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
W="$ROOT/tcc@2025.10.27/tcc_dist/bin/tcc"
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
cat > "$ROOT/work/h.c" <<'EOF'
#include <stdio.h>
#include <math.h>
int main(void)
{
    printf("%d %.2f\n", 42, sqrt(2.0));
    return 0;
}
EOF
cat > "$ROOT/work/s.c" <<'EOF'
int twice(int x)
{
    return 2 * x;
}
EOF
cat > "$ROOT/work/usesh.c" <<'EOF'
#include <stdio.h>
int twice(int x);
int main(void)
{
    printf("%d\n", twice(7));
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
"$L" -c hello.c -o hello.o > c1.out 2>&1; echo "exit $?"; head -n 2 c1.out; echo "hello.o bytes: $(wc -c < hello.o 2>/dev/null)"
echo "== 4 from another folder (cd /), the source given by its full path"
cd / || exit 2
"$L" "$ROOT/work/hello.c" -o "$ROOT/work/hello_far" > "$ROOT/work/f1.out" 2>&1; echo "exit $?"; head -n 2 "$ROOT/work/f1.out"
if [ -x "$ROOT/work/hello_far" ]; then "$ROOT/work/hello_far"; echo "run exit $?"; fi
cd "$ROOT/work" || exit 2
echo "== 5 a program with a syntax error (expected: refusal, exit not 0)"
"$L" bad.c -o bad > b1.out 2>&1; echo "exit $?"; head -n 3 b1.out
echo "== 6 through a symlink named tcc in another folder (the installer may link it onto the PATH)"
mkdir -p "$ROOT/bin" || exit 2
ln -sf "$L" "$ROOT/bin/tcc" || exit 2
"$ROOT/bin/tcc" hello.c -o hello_link > k1.out 2>&1; echo "exit $?"; head -n 2 k1.out
if [ -x ./hello_link ]; then ./hello_link; echo "run exit $?"; fi
echo "== 7 -lm: h.c (expected: 42 1.41)"
"$L" h.c -o h -lm > m1.out 2>&1; echo "exit $?"; head -n 2 m1.out
if [ -x ./h ]; then ./h; echo "run exit $?"; fi
echo "== 8 -E: the preprocessed text of hello.c (expected: exit 0 and the line int main)"
"$L" -E hello.c > e1.out 2> e1.err; echo "exit $?"; echo "int main lines: $(grep -c 'int main' e1.out)"; head -n 2 e1.err
echo "== 9 -S: this tcc has no -S (expected: the launcher and the wheel's tcc refuse it alike)"
"$L" -S hello.c -o hello.s > s1.out 2>&1; echo "launcher exit $?"; head -n 1 s1.out
"$W" -S hello.c -o hello.s > s2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 s2.out
if cmp -s s1.out s2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 10 -shared: s.c into libs.so (expected: exit 0 and a file)"
"$L" -shared s.c -o libs.so > sh1.out 2>&1; echo "exit $?"; head -n 2 sh1.out; echo "libs.so bytes: $(wc -c < libs.so 2>/dev/null)"
echo "== 11 a program that calls the library: usesh.c with -L. -ls (expected: 14)"
"$L" usesh.c -L. -ls -o usesh > u1.out 2>&1; echo "exit $?"; head -n 2 u1.out
if [ -x ./usesh ]; then LD_LIBRARY_PATH=. ./usesh; echo "run exit $?"; fi
echo "== 12 -v: the launcher and the wheel's tcc must print and exit alike"
"$L" -v > v1.out 2>&1; echo "launcher exit $?"; head -n 1 v1.out
"$W" -v > v2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 v2.out
if cmp -s v1.out v2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 13 no arguments: the launcher and the wheel's tcc must print and exit alike"
"$L" > n1.out 2>&1; echo "launcher exit $?"; head -n 1 n1.out
"$W" > n2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 n2.out
if cmp -s n1.out n2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 14 -h: the launcher and the wheel's tcc must print and exit alike"
"$L" -h > hh1.out 2>&1; echo "launcher exit $?"; head -n 1 hh1.out
"$W" -h > hh2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 hh2.out
if cmp -s hh1.out hh2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 15 --version: the launcher and the wheel's tcc must print and exit alike"
"$L" --version > vv1.out 2>&1; echo "launcher exit $?"; head -n 1 vv1.out
"$W" --version > vv2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 vv2.out
if cmp -s vv1.out vv2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 16 -run: hello.c run in memory (expected: 42)"
"$L" -run hello.c > run1.out 2>&1; echo "exit $?"; head -n 2 run1.out
echo "== 17 -nostdlib given by the user: hello.c (expected: refusal, the start files are not added)"
"$L" -nostdlib hello.c -o nostd > ns1.out 2>&1; echo "exit $?"; head -n 2 ns1.out
echo "== 18 -print-search-dirs: the launcher and the wheel's tcc must print alike"
"$L" -print-search-dirs > ps1.out 2>&1; echo "launcher exit $?"; head -n 1 ps1.out
"$W" -print-search-dirs > ps2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 ps2.out
if cmp -s ps1.out ps2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 19 -ar: the wheel's tool mode, passed unchanged (expected: the same exit and output as the wheel's tcc)"
"$L" -ar rcs libx.a hello.o > ar1.out 2>&1; echo "launcher exit $?"; head -n 1 ar1.out; echo "libx.a bytes: $(wc -c < libx.a 2>/dev/null)"
"$W" -ar rcs libx2.a hello.o > ar2.out 2>&1; echo "wheel tcc exit $?"; head -n 1 ar2.out; echo "libx2.a bytes: $(wc -c < libx2.a 2>/dev/null)"
if cmp -s ar1.out ar2.out; then echo "same output"; else echo "DIFFERENT output"; fi
echo "== 20 -nostdinc: the user refuses the system headers (expected: refusal for stdio.h, no multiarch folder added)"
"$L" -nostdinc hello.c -o hn > nsi1.out 2>&1; echo "exit $?"; head -n 1 nsi1.out
echo "== 21 -static: hello.c linked statically (recorded: this build may or may not link it)"
"$L" -static hello.c -o hs > st1.out 2>&1; echo "exit $?"; head -n 2 st1.out
if [ -x ./hs ]; then ./hs; echo "run exit $?"; fi
echo "== 22 -pthread: hello.c with the thread library flag (recorded)"
"$L" -pthread hello.c -o hp > pt1.out 2>&1; echo "exit $?"; head -n 2 pt1.out
if [ -x ./hp ]; then ./hp; echo "run exit $?"; fi
echo "== 23 -O2 -Wall -g: optimisation and warning flags accepted (expected: exit 0 and 42)"
"$L" -O2 -Wall -g hello.c -o ho > op1.out 2>&1; echo "exit $?"; head -n 2 op1.out
if [ -x ./ho ]; then ./ho; echo "run exit $?"; fi
echo "== done"
