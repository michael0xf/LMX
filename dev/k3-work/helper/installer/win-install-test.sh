#!/bin/sh
TMPROOT="${TMPROOT:?set TMPROOT to a folder of your own for the test, e.g. C:/Users/<you>/AppData/Local/Temp}"
# win-install-test.sh (helper, 28 December 2026; opus's request): the installer of the kit (mix.exe built from 230; its embedded list is modules.lmx of
# serial 15) run in MY copy of the kit. USERPROFILE is a home folder inside that copy, so the installed tools land there; PATH and the registry are not
# changed. Every step: its name, exit code and wall-clock seconds; its output stays in win-install/ beside this script. Memory is checked before each step.
KIT="$TMPROOT/k3-helper-kit-230"
OUTD="$TMPROOT/scratch/win-install"
HOMED="$KIT/home"
NEGH="$KIT/home-neg"
NEG="$KIT/neg"
MODLIST="C:/Nyasha_Planet/LMX/lmx-dev/libraries/install/modules.lmx"
mkdir -p "$OUTD" "$HOMED" "$NEGH" "$NEG/tools" || exit 2
cd "$KIT" || exit 2
export USERPROFILE="$TMPROOT/k3-helper-kit-230/home"
SUM="$OUTD/summary.tsv"
: > "$SUM"

freemib() { powershell.exe -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" 2>/dev/null | tr -d '\r'; }
enough() { m=$(freemib); [ -n "$m" ] && [ "$m" -ge 1500 ]; }

# step NAME COMMAND...: waits for 1500 MiB free, runs the command, records exit code and seconds
step() {
    name=$1
    shift
    i=0
    until enough; do
        i=$((i + 1))
        [ "$i" -gt 20 ] && { printf '%s\tnot started: free memory stayed under 1500 MiB\n' "$name" | tee -a "$SUM"; return 1; }
        sleep 30
    done
    t0=$(date +%s.%N)
    "$@" > "$OUTD/$name.out" 2>&1
    rc=$?
    t1=$(date +%s.%N)
    secs=$(awk "BEGIN{printf \"%.1f\", $t1-$t0}")
    printf '%s\texit %s\t%s s\n' "$name" "$rc" "$secs" | tee -a "$SUM"
    return $rc
}

echo "== 1. the embedded list, the plan and the install of python 3.14.11+20261215"
step list ./mix.exe install list
step plan_python ./mix.exe install add python 3.14.11+20261215 --online
step install_python ./mix.exe install add python 3.14.11+20261215 --online --yes
PY="$HOMED/.lmx-modules/python@3.14.11+20261215/python/python.exe"
"$PY" -c "print(1)" > "$OUTD/run_python.out" 2>&1
printf 'run_python\texit %s\toutput %s\n' "$?" "$(tr -d '\r' < "$OUTD/run_python.out" | head -n 1)" | tee -a "$SUM"

echo "== 2. tcc 2025.10.27: plan, install, compile and run hello.c"
cat > "$OUTD/hello.c" <<'CEOF'
#include <stdio.h>
int main(void)
{
    int answer = 6 * 7;
    printf("%d\n", answer);
    return 0;
}
CEOF
step plan_tcc ./mix.exe install add tcc 2025.10.27 --online
step install_tcc ./mix.exe install add tcc 2025.10.27 --online --yes
TCC="$HOMED/.lmx-modules/tcc@2025.10.27/tccbox/tcc_dist/tcc.exe"
step compile_tcc "$TCC" -o "$OUTD/hello_tcc.exe" "$OUTD/hello.c"
step run_tcc "$OUTD/hello_tcc.exe"

echo "== 3. gcc 15.2.0-1: plan, install, compile and run hello.c"
step plan_gcc ./mix.exe install add gcc 15.2.0-1 --online
step install_gcc ./mix.exe install add gcc 15.2.0-1 --online --yes
GCC="$HOMED/.lmx-modules/gcc@15.2.0-1/xpack-gcc-15.2.0-1/bin/gcc.exe"
step compile_gcc "$GCC" -std=c99 -O0 -o "$OUTD/hello_gcc.exe" "$OUTD/hello.c"
step run_gcc "$OUTD/hello_gcc.exe"

echo "== 4. the second install of tcc must be quiet"
step install_tcc_again ./mix.exe install add tcc 2025.10.27 --online --yes

echo "== 5. negative test: one byte changed in the tcc archive, given by --from; the installer must refuse it"
ARCH_URL="https://files.pythonhosted.org/packages/a6/82/8983fb25d2d85fa01e3eee13150e1a18f01267e18ecc8ae8f19314af24d0/tccbox-2025.10.27-py3-none-win_amd64.whl"
ARCH="$NEG/tools/tccbox-2025.10.27-py3-none-win_amd64.whl"
cp "$MODLIST" "$NEG/modules.lmx" || exit 2
curl -sSL -o "$ARCH.good" "$ARCH_URL" > "$OUTD/neg_download.out" 2>&1
printf 'neg_download\texit %s\tsha256 %s\n' "$?" "$(sha256sum "$ARCH.good" | cut -c1-64)" | tee -a "$SUM"
cp "$ARCH.good" "$ARCH" && printf 'X' | dd of="$ARCH" bs=1 seek=100 count=1 conv=notrunc 2>/dev/null
printf 'neg_archive\tsha256 after one byte changed %s\n' "$(sha256sum "$ARCH" | cut -c1-64)" | tee -a "$SUM"
step neg_install_tcc_changed_archive env USERPROFILE="$TMPROOT/k3-helper-kit-230/home-neg" ./mix.exe install add tcc 2025.10.27 --from "$NEG" --yes
printf 'neg_home\t%s\n' "$(ls "$NEGH/.lmx-modules" 2>/dev/null | tr '\n' ' ')" | tee -a "$SUM"

echo "== 6. removal of what was installed, then the online refresh of the list once"
step remove_tcc ./mix.exe install remove tcc 2025.10.27 --yes
step remove_gcc ./mix.exe install remove gcc 15.2.0-1 --yes
step remove_python ./mix.exe install remove python 3.14.11+20261215 --yes
printf 'home_after_remove\t%s\n' "$(ls "$HOMED/.lmx-modules" 2>/dev/null | tr '\n' ' ')" | tee -a "$SUM"
step list_online ./mix.exe install list --online --yes
echo "== done"
