#!/bin/bash
# Linux x86-64, from a complete checkout. Use an empty work directory.
# build.sh HOST_LMX NT_COMPACT_DIR FREEDOS_FULL_LMX_DIR WORK [CACHE]
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
host=$(realpath "$1")
abi=$(realpath "$2")
dos=$(realpath "$3")
h=$(realpath -m "$4")
cache=$(realpath -m "${5:-$h/cache}")
mkdir -p "$h/sources"
cd "$h"
while IFS=$'\t' read -r digest file link; do
    if ! test -e "sources/$file"; then
        curl --fail --location --retry 3 --proto '=https' "$link" -o "sources/$file"
    fi
    echo "$digest  sources/$file" | sha256sum -c -
done <"$here/sources.tsv"
for system in nt dos; do
    bash "$here/../native-tools.sh" "$system" "$host" "$h/$system" "$cache"
done
unzip -pC "$cache/csdpmi7b.zip" 'bin/cwsdstub.exe' >cwsdstub.exe
unzip -pC "$cache/csdpmi7b.zip" 'bin/cwsdpmi.doc' >cwsdpmi.doc
tar xfO sources/gcc-4.7* --wildcards '*/gcc-4.7.2.tar.bz2' |tar xjOf - gcc-4.7.2/COPYING.RUNTIME >runtime.txt
tar xfO sources/zlib-1.2.8* --wildcards '*/zlib-1.2.8.tar.gz' |tar xzOf - zlib-1.2.8/zlib.h >zlib.txt
tar xf sources/micropython-1.24.1.tar.gz
mkdir -p fd/ABI fd/COMPACT
cp "$dos/COMPACT/NOTICES.TXT" fd/COMPACT/
cp -R "$dos/ABI/." fd/ABI/
(cd fd/ABI/MPY
 sh BUILD.SH "$h/micropython-1.24.1"
 if test -f LMXMP.exe && ! test -f LMXMP.EXE; then cp LMXMP.exe LMXMP.EXE; fi)
mkdir -p newbin
tar xf sources/binutils-2.28-1-mingw32-src.tar.xz
cd newbin
export SOURCE_DATE_EPOCH=1700000000
CFLAGS='-O2 -march=i686 -fcommon -D_WIN32_WINNT=0x0400 -DWINVER=0x0400' LDFLAGS='-static -Wl,--no-insert-timestamp' ../binutils-2.28/configure --build=x86_64-linux-gnu --host=i686-w64-mingw32 --target=mingw32 --disable-nls --disable-werror --disable-shared --disable-gdb --disable-sim --disable-gprof --disable-plugins --without-libiconv-prefix --without-system-zlib --disable-gold >config.out 2>&1
make -j6 MAKEINFO=true all-gas all-ld >make.out 2>&1
cd "$h"
tar xf sources/Python-2.4.4.tar.bz2
cd Python-2.4.4
sed -i s/_MSC_VER/__MINGW32__/g Modules/posixmodule.c
sed -i 's/strcasecmp/lmx_strcasecmp/g' Python/dynload_win.c

cd "$h/Python-2.4.4";mkdir -p ../pyobjs;out=$h/pyobjs
python3 - <<'PY' > ../pyobjs/units
import re
from pathlib import Path
for name in re.findall(r'RelativePath="\.\.\\([^"]+[.]c)"',Path('PCbuild/pythoncore.vcproj').read_text('latin1')):
    path=Path(name.replace('Pc/', 'PC/').replace('\\','/'))
    print(str(path).replace('Pc/', 'PC/'))
PY
export flags='-Os -march=i686 -std=gnu99 -fno-strict-aliasing -D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -DMS_WIN32 -DWIN32 -DNDEBUG -IInclude -IPC -I. -IObjects -IPython -IModules'
export out
cat "$out/units" |xargs -P5 -n1 bash -c 'f=$1;file="$out/${f##*/}";if ! test -f "$file.o" || [ "$f" -nt "$file.o" ];then i686-w64-mingw32-gcc $flags -DPy_BUILD_CORE -c "$f" -o "$file.o" >"$file.log" 2>&1 || { echo "failed $f"; exit 1; };fi' _
cd "$h/Python-2.4.4"
i686-w64-mingw32-gcc -shared -o "$out/python24.dll" "$out/"*.o -Wl,--out-implib,"$out/python24.lib",--no-insert-timestamp -lws2_32 -lversion -lshell32 -ladvapi32 -luser32 -static-libgcc -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 >"$out/link.log" 2>&1 || { head -15 "$out/link.log";exit 1; }
i686-w64-mingw32-gcc $flags Modules/python.c "$out/python24.lib" -Wl,--no-insert-timestamp,--stack,8388608 -static-libgcc -o "$out/python.exe"
cd "$h"
mkdir -p pymod/include pymod/libs
cp -r Python-2.4.4/Include/. pymod/include
cp Python-2.4.4/PC/pyconfig.h pymod/include
cp pyobjs/python24.lib pymod/libs
cp "$abi/"{liblmx.dll.a,lmx.h} .
cp "$abi/python24/"{pyabi.h,build.sh,lmx24.c,check.py} pymod/
cd pymod
sh build.sh .
cd ..
python3 -B "$here/package.py" "$h" "$h/nt/guest/mingw" "$h/dos/guest/DJ" "$h/fd/ABI/MPY" "$abi"
python3 -B "$here/source.py" "$h" "$dos" "$abi"
