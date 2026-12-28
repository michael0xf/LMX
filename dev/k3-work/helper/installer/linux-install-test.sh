#!/bin/sh
TMPROOT="${TMPROOT:?set TMPROOT to a folder of your own for the test, e.g. C:/Users/<you>/AppData/Local/Temp}"
# linux-install-test.sh (helper, 28 December 2026; opus's request): the installer CLI of the released 230 tree on Linux (WSL), built by the 230 tool
# (build.sh fixture, /tmp/k3-install-test/cli230/product/lmx). Its own HOME inside /tmp/k3-install-test, so nothing else is touched. Run through
# tools/lmx_dev/room_wsl.sh only. Every step: its name, exit code, wall-clock seconds; the output of each step stays in linux-out/.
set -u
CLI=/tmp/k3-install-test/cli230/product/lmx
H=/tmp/k3-install-test/home-linux
OUT=/tmp/k3-install-test/linux-out
[ -x "$CLI" ] || { echo "no CLI at $CLI"; exit 2; }
rm -rf "$H" "$OUT"
mkdir -p "$H" "$OUT" || exit 2
SUM="$OUT/summary.tsv"
: > "$SUM"
step() {
    name=$1
    shift
    t0=$(date +%s.%N)
    env HOME="$H" "$@" > "$OUT/$name.out" 2>&1
    rc=$?
    t1=$(date +%s.%N)
    secs=$(awk "BEGIN{printf \"%.1f\", $t1-$t0}")
    printf '%s\texit %s\t%s s\n' "$name" "$rc" "$secs" | tee -a "$SUM"
    return $rc
}
echo "== 1. the CLI, the embedded list, the plan and the installs (python, gcc, tcc) from the primary addresses"
step usage "$CLI" install
step list "$CLI" install list
step list_online "$CLI" install list --online --yes
step plan_python "$CLI" install add python 3.14.11+20261215 --online
step install_python "$CLI" install add python 3.14.11+20261215 --online --yes
step install_gcc "$CLI" install add gcc 15.2.0-1 --online --yes
step install_tcc "$CLI" install add tcc 2025.10.27 --online --yes
echo "== 2. compile hello.c with each installed compiler, run the result, run python"
cat > "$OUT/hello.c" <<'CEOF'
#include <stdio.h>
int main(void)
{
    int answer = 6 * 7;
    printf("%d\n", answer);
    return 0;
}
CEOF
GCC="$H/.lmx-modules/gcc@15.2.0-1/xpack-gcc-15.2.0-1/bin/gcc"
TCC="$H/.lmx-modules/tcc@2025.10.27/tccbox/tcc_dist/bin/tcc"
PY="$H/.lmx-modules/python@3.14.11+20261215/python/bin/python3.14"
step compile_gcc "$GCC" -std=c99 -O0 -o "$OUT/hello_gcc" "$OUT/hello.c"
step run_gcc "$OUT/hello_gcc"
step compile_tcc "$TCC" -o "$OUT/hello_tcc" "$OUT/hello.c"
step run_tcc "$OUT/hello_tcc"
step run_python "$PY" -c "print(1)"
echo "== 3. the second install of python must be quiet"
step install_python_again "$CLI" install add python 3.14.11+20261215 --online --yes
echo "== 4. negative test: the tcc archive of Linux, one byte changed, given by --from; the installer must refuse it"
NEG="$OUT/neg"
mkdir -p "$NEG/tools" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/lmx-dev/libraries/install/modules.lmx "$NEG/" || exit 2
step neg_download curl -sSL -o "$NEG/tools/tcc-linux.whl" "https://files.pythonhosted.org/packages/ce/73/1939e31b37bc43e05ef09dfbe6a2297a8bf600c63ad5e7a3c23f9a3137f5/tccbox-2025.10.27-py3-none-manylinux2014_x86_64.whl"
printf 'X' | dd of="$NEG/tools/tcc-linux.whl" bs=1 seek=100 count=1 conv=notrunc 2>/dev/null
mv "$NEG/tools/tcc-linux.whl" "$NEG/tools/tccbox-2025.10.27-py3-none-manylinux2014_x86_64.whl"
step neg_install_tcc_changed "$CLI" install add tcc 2025.10.27 --from "$NEG" --yes
echo "== 5. removal of what was installed, and the list of the home afterwards"
step remove_python "$CLI" install remove python 3.14.11+20261215 --yes
step remove_gcc "$CLI" install remove gcc 15.2.0-1 --yes
step remove_tcc "$CLI" install remove tcc 2025.10.27 --yes
printf 'home_after_remove\t%s\n' "$(ls "$H/.lmx-modules" 2>/dev/null | tr '\n' ' ')" | tee -a "$SUM"
echo "== done"
