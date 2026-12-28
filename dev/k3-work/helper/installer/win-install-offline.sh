#!/bin/sh
TMPROOT="${TMPROOT:?set TMPROOT to a folder of your own for the test, e.g. C:/Users/<you>/AppData/Local/Temp}"
# win-install-offline.sh (helper, 28 December 2026; opus's request): the installer's own checks and extraction, without its HTTPS, in MY copy of the kit.
# On this machine mix.exe's HTTPS fails ("HTTPS transfer failed (HTTP 0): Could not connect to server") while curl from this shell reaches the same primary
# addresses. So the archives are fetched here by curl from the PRIMARY addresses of modules.lmx, their SHA-256 is checked against modules.lmx, and then
# the installer takes them with --from DIR, where it checks size and SHA-256 again while it copies and extracts. Every step: name, exit, seconds; memory
# is checked before each step (>= 1500 MiB). USERPROFILE is a fresh home inside the copy; PATH and the registry are not changed.
KIT="$TMPROOT/k3-helper-kit-230"
OUTD="$TMPROOT/scratch/win-offline"
FROMD="$KIT/from"
HOMEF="$KIT/home-from"
MODLIST="C:/Nyasha_Planet/LMX/lmx-dev/libraries/install/modules.lmx"
mkdir -p "$OUTD" "$FROMD/tools" "$HOMEF" || exit 2
cd "$KIT" || exit 2
export USERPROFILE="$TMPROOT/k3-helper-kit-230/home-from"
SUM="$OUTD/summary.tsv"
: > "$SUM"
cp "$MODLIST" "$FROMD/modules.lmx" || exit 2

freemib() { powershell.exe -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" 2>/dev/null | tr -d '\r'; }
enough() { m=$(freemib); [ -n "$m" ] && [ "$m" -ge 1500 ]; }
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
# fetch NAME URL FILE SHA256 BYTES: curl from the primary address, then the sha and the size checked here against modules.lmx
fetch() {
    name=$1; url=$2; file=$3; sha=$4; bytes=$5
    step "download_$name" curl -sSL -o "$FROMD/tools/$file" "$url"
    got=$(sha256sum "$FROMD/tools/$file" 2>/dev/null | cut -c1-64)
    size=$(wc -c < "$FROMD/tools/$file" 2>/dev/null | tr -d ' ')
    if [ "$got" = "$sha" ] && [ "$size" = "$bytes" ]; then
        printf '%s\tsha256 and size match modules.lmx (%s bytes)\n' "$name" "$size" | tee -a "$SUM"
    else
        printf '%s\tNOT the file of modules.lmx: size %s sha %s\n' "$name" "$size" "$got" | tee -a "$SUM"
    fi
}

echo "== 1. archives from the primary addresses of modules.lmx (windows-x86_64)"
fetch python "https://github.com/astral-sh/python-build-standalone/releases/download/20261215/cpython-3.14.11%2B20261215-x86_64-pc-windows-msvc-install_only.tar.gz" \
    "cpython-3.14.11+20261215-x86_64-pc-windows-msvc-install_only.tar.gz" 39653187e85c3a2adb2367e20129da5f8a643625ff2d4b39296d865d9ce088e9 51811021
fetch tcc "https://files.pythonhosted.org/packages/a6/82/8983fb25d2d85fa01e3eee13150e1a18f01267e18ecc8ae8f19314af24d0/tccbox-2025.10.27-py3-none-win_amd64.whl" \
    "tccbox-2025.10.27-py3-none-win_amd64.whl" e7e0265af90b681d45cb2412da1d753c7f4f80fdf8e727167d5b6e68715f9f34 3607668
fetch gcc "https://github.com/xpack-dev-tools/gcc-xpack/releases/download/v15.2.0-1/xpack-gcc-15.2.0-1-win32-x64.zip" \
    "xpack-gcc-15.2.0-1-win32-x64.zip" be18e491c8da564f0b923d29ca0ffc8927f4a51c883d5827a8eb9c3d5386c5b0 210749282

echo "== 2. the installer with --from: the plan, then the install (its own SHA-256 and size checks, extraction)"
step plan_tcc_from ./mix.exe install add tcc 2025.10.27 --from "$FROMD"
step install_tcc_from ./mix.exe install add tcc 2025.10.27 --from "$FROMD" --yes
step install_python_from ./mix.exe install add python 3.14.11+20261215 --from "$FROMD" --yes
step install_gcc_from ./mix.exe install add gcc 15.2.0-1 --from "$FROMD" --yes

echo "== 3. compile hello.c with each installed compiler, run the result, run python"
cat > "$OUTD/hello.c" <<'CEOF'
#include <stdio.h>
int main(void)
{
    int answer = 6 * 7;
    printf("%d\n", answer);
    return 0;
}
CEOF
TCC="$HOMEF/.lmx-modules/tcc@2025.10.27/tccbox/tcc_dist/tcc.exe"
GCC="$HOMEF/.lmx-modules/gcc@15.2.0-1/xpack-gcc-15.2.0-1/bin/gcc.exe"
PY="$HOMEF/.lmx-modules/python@3.14.11+20261215/python/python.exe"
step compile_tcc "$TCC" -o "$OUTD/hello_tcc.exe" "$OUTD/hello.c"
step run_tcc "$OUTD/hello_tcc.exe"
step compile_gcc "$GCC" -std=c99 -O0 -o "$OUTD/hello_gcc.exe" "$OUTD/hello.c"
step run_gcc "$OUTD/hello_gcc.exe"
step run_python "$PY" -c "print(1)"

echo "== 4. the second install of tcc must be quiet"
step install_tcc_again_from ./mix.exe install add tcc 2025.10.27 --from "$FROMD" --yes

echo "== 5. removal of what was installed"
step remove_tcc ./mix.exe install remove tcc 2025.10.27 --yes
step remove_gcc ./mix.exe install remove gcc 15.2.0-1 --yes
step remove_python ./mix.exe install remove python 3.14.11+20261215 --yes
printf 'home_from_after_remove\t%s\n' "$(ls "$HOMEF/.lmx-modules" 2>/dev/null | tr '\n' ' ')" | tee -a "$SUM"
echo "== done"
