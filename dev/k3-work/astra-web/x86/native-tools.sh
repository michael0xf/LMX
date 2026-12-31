#!/bin/bash
# Local, offline guest kit. Never add vendor archives to Git or release ZIPs.
# Usage: native-tools.sh nt|dos HOST_LMX NEW_OUTPUT [DOWNLOAD_CACHE]
# NT needs 7zz (or SEVENZIP). Put guest/ on a Joliet CD at E: and run
# E:\build.cmd on NT 4 SP6a with a writable C: and no C:\lmxsrc yet.
# For FreeDOS copy guest/ contents to a fresh FAT C: including TEMP.
# Use a Pentium III guest with 256 MiB for the compiler. Start with
# DJ\BIN\CWSDPMI -p -s- and BUILD.BAT. After the scheduler is built,
# reboot and run BUILD.BAT from C:\ again. Reboot once more and run
# DJ\BIN\CWSDPMI -p -s- and C:\TOOL\LMX. The no-argument Tool reports
# that it expects multiple launch values. The target EXE uses -march=i386.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
tool=$(realpath "$2")
out=$(realpath -m "$3")
cache=$(realpath -m "${4:-$out/cache}")
test -x "$tool"
case $1 in nt|dos) ;; *) exit 2 ;; esac
mkdir "$out"
mkdir -p "$cache" "$out/guest"
get() {
    local url=$1 sum=$2 file="$cache/${1##*/}"
    if [ ! -f "$file" ]; then
        curl -fLsS --retry 3 --proto '=https' --proto-redir '=https' "$url" -o "$file.part"
        printf '%s  %s\n' "$sum" "$file.part" | sha256sum -c - >&2
        mv "$file.part" "$file"
    fi
    printf '%s  %s\n' "$sum" "$file" | sha256sum -c - >&2
    printf '%s\n' "$file"
}

# Generate the 32-bit Tool once on the host. Both guest compilers consume
# its C translation and use the matching graph. This is not a cross-link.
{
    printf '%s\n' 'recipe:' '    components: kernel' '    product: "lmx.c"'
    cat "$here/targets.lm2"
    echo '    checks:'
} >"$out/recipe.lm2"
kernel=$root/lmx-dev/kernel-3
mkdir "$out/product"
ulimit -s 65536
"$tool" "$out/recipe.lm2" "$kernel" "$kernel/tool-program.lm2" "$out/product"
cd "$out/guest"
cp "$here/abi.h" .
if [ "$1" = dos ]; then
    mkdir DJ TEMP TOOL TOOL/sys
    base=https://www.delorie.com/pub/djgpp/current
    dev=$(get "$base/v2/djdev205.zip" 4557dfb6c161d326680ae5fa71f0098ac49425a1b11b90a020b83162eb705dda)
    as=$(get "$base/v2gnu/bnu2351b.zip" caa2160831563ec743eb73cf97f745e3fe871d91284c0170e38091b872cea32f)
    gcc=$(get "$base/v2gnu/gcc930b.zip" b71ae4b1efc765493925fe62669fb0404b262cf7a64c8f5283915b064896baf7)
    dpmi=$(get "$base/v2misc/csdpmi7b.zip" deacda0488e1cdd7c4a9f32fab45662b34c0ed6b2d7d4d13bc07041b62004a8c)
    for zip in "$dev" "$as" "$gcc"; do unzip -qo "$zip" -d DJ; done
    unzip -pC "$dpmi" '*cwsdpmi.exe' > DJ/bin/cwsdpmi.exe
    cp "$out/product/lmx."{c,lmx} "$here/dos/platform.h" TOOL/
    cp "$here/dos/threads/"{threads.c,pthread.h,sched.h} TOOL/
    cp "$here/dos/sys/mman.h" TOOL/sys/
    sed 's/$/\r/' "$here/dos/native.bat" >BUILD.BAT
    exit
fi

base=https://downloads.sourceforge.net/project/mingw/MinGW/Base
mkdir mingw
while read -r hash path; do
    archive=$(get "$base/$path" "$hash")
    tar xf "$archive" -C mingw
done <<'MINGW'
7c2d45c51708aad1bfcf2dcf518177e57b52839083f017a0601abb40f350ed98 gcc/Version4/gcc-4.7.2-1/gcc-core-4.7.2-1-mingw32-bin.tar.lzma
1690b4e9e9fe70da784ad26bc7dc4de4b7c747c4ed2b92717b21bbae0e7ffa15 gcc/Version4/gcc-4.7.2-1/libgcc-4.7.2-1-mingw32-dll-1.tar.lzma
23e0643d1d6f28d3acb1dcd83e592158b9bfa473fca50005f4474a216b4f2652 gmp/gmp-5.0.1-1/libgmp-5.0.1-1-mingw32-dll-10.tar.lzma
7047bc36a85e96747a4353eb8c3e260b2c8dad2329acfae4ccfe15a0881935b6 mpc/mpc-0.8.1-1/libmpc-0.8.1-1-mingw32-dll-2.tar.lzma
64a36a855e9b7bcd9f806707d65d15a1fba12b63cc0ea4a446ad9506c2430a41 mpfr/mpfr-2.4.1-1/libmpfr-2.4.1-1-mingw32-dll-1.tar.lzma
cfaa05c243788fdd355202707a1771dd3541807eed305ae17e43fe0aa26f6a8f mingwrt/mingwrt-3.20/mingwrt-3.20-2-mingw32-dev.tar.lzma
672b60779bedb13b44aa519c4378394b04fca32f926056596bd439628819090a w32api/w32api-3.17/w32api-3.17-2-mingw32-dev.tar.lzma
8cc812208ca4b59a174ec50e8ba58e6280f475a1067ddd39178d8d2331e62a18 zlib/zlib-1.2.8/zlib-1.2.8-1-mingw32-dll.tar.lzma
MINGW
# Use only binutils from TDM. Its newer GCC needs post-NT4 kernel functions.
tdm=$(get https://github.com/jmeubank/tdm-gcc/releases/download/v9.2.0-tdm-1/tdm-gcc-9.2.0.exe 8f6de78ca02e68460221ac7c9ed4e770e8f89ec4955cbcf4683b39832ae21f1f)
binutils=binutils-2.32-1-mingw32-bin.tar.xz
"${SEVENZIP:-7zz}" e -y "-o$out" "$tdm" -r "$binutils"
printf '%s  %s\n' 71b186837a46dded92ded022c5e4032019e17cfbd7bce1edb5f1d57cdd4c2a6a "$out/$binutils" | sha256sum -c -
tar xf "$out/$binutils" -C mingw bin/as.exe bin/ld.exe
python3 "$here/nt/adapt.py" "$out/product/lmx.c" nt.c
cp "$here/nt/files.h" "$out/product/lmx.lmx" .
sed 's/$/\r/' "$here/nt/native.cmd" >build.cmd
