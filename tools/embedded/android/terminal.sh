#!/usr/bin/env bash
# Experimental, unsigned Commander for a native Android terminal (no APK).
# Usage: ANDROID_NDK=... bash tools/embedded/android/terminal.sh arm64-v8a NEW_DIR
set -eo pipefail
export LC_ALL=C
# The library-based Compact CLI is packaged alongside the APK by pack-compact.sh.
export LMX_START=full
abi=${1:?expected arm64-v8a or x86_64}
out=$(realpath -m "${2:?expected a new output directory}")
case $abi in
    arm64-v8a) triple=aarch64-linux-android; machine=AArch64 ;;
    x86_64) triple=x86_64-linux-android; machine='Advanced Micro Devices X86-64' ;;
    *) echo "Unknown ABI: $abi" >&2; exit 2 ;;
esac
export ANDROID_NDK=${ANDROID_NDK:-${ANDROID_NDK_HOME:?set ANDROID_NDK}}
bin=$ANDROID_NDK/toolchains/llvm/prebuilt/linux-x86_64/bin
bin=$(cd "$bin" && pwd -P)
export ANDROID_REAL_CC="$bin/${triple}30-clang"
cd "$(dirname "$0")/../../.."
root=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
mkdir "$out" "$work/tool"
sh lmx-dev/libraries/install/https/release-ca.sh "$work/ca"
export INSTALL_CA_FILE="$work/ca/mozilla.pem" INSTALL_CA_NOTICE="$work/ca/ca-roots.txt"
tool=$work/tool/lmx
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
sh tools/lmx_dev/about.sh "$work/tool/lmx_about.h"
source tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
gcc $CFLAGS -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
"$tool" about | cmp LICENSE -

# Use the native POSIX terminal UI. Android's package catalogue is part
# of the SDL Activity, which is absent when the executable runs via adb.
src=$work/src
doc=docs/com.mtk.map
native=$doc/lmx_commander/native
mkdir -p "$src/$doc"
for file in lmx-dev third_party tools seed LICENSE "$doc/http"; do
    ln -s "$root/$file" "$src/$file"
done
cp -as "$root/$doc/lmx_commander" "$src/$doc/"
# The terminal uses the Android shell and no Java Activity.
rm "$src/$native/sessions.lm2"
sed 's|"/bin/sh"|"/system/bin/sh"|g' "$native/sessions.lm2" > "$src/$native/sessions.lm2"
grep -q '"/system/bin/sh"' "$src/$native/sessions.lm2"
# Neither the app catalogue nor nc_item_action can use SDL/JNI in a terminal.
"$ANDROID_REAL_CC" -std=c99 -x c -fsyntax-only "$src/$native/port_apps.h"

bash tools/full/android.sh "$abi" "$work/collection"
export LMX_DB_TARGET=android LMX_ANDROID_FULL="$out/abi/full"
mkdir -p "$LMX_ANDROID_FULL"
cp "$work/collection"/{liblmx_full.so,inventory.json} \
   "$bin/../sysroot/usr/lib/$triple/libc++_shared.so" "$LMX_ANDROID_FULL/"

export ATOMIC=-latomic HOSTCC=gcc TARGET=linux
export CC=$work/android-cc
cat > "$CC" <<'CC'
#!/bin/sh
case " $* " in
    *' -DNC_IMAGE_TERMINAL '*) set -- "$@" -D_GNU_SOURCE -include sys/random.h ;;
esac
exec "$ANDROID_REAL_CC" "$@"
CC
chmod +x "$CC"
cd "$src"
sh "$native/build.sh" "$tool" "$out"
exe=$out/lmx_commander
"$bin/llvm-strip" --strip-unneeded "$exe"
readelf -h "$exe" | grep -F 'Machine:' | grep -F -- "$machine"
readelf -l "$exe" | grep -F '/system/bin/linker64'
readelf -lW "$exe" | awk '
    $1 == "LOAD" { count++; if ($NF != "0x4000" && $NF != "0x10000") exit 1 }
    END { if (!count) exit 1 }'
readelf -d "$exe" | grep -F '(RUNPATH)' | grep -F '[$ORIGIN/abi/full]'
readelf -d "$exe" | awk '
    /[(]NEEDED[)]/ {
        print
        if ($NF == "[liblmx_full.so]") full=1
        else if ($NF == "[libc++_shared.so]") runtime=1
        else if ($NF !~ /^\[lib(c|dl|m)\.so\]$/) exit 1
    }
    END { if (!full || !runtime) exit 1 }'
for file in lmx.sqlite lmx_commander.sqlite lmx_commander.lmx; do test -s "$out/$file"; done
sh "$doc/http/network/kit/licenses.sh" "$out" linux
cmp "$INSTALL_CA_NOTICE" "$out/licenses/ca-roots.txt"
cd "$root"
install -m 755 tools/embedded/android/cc.sh "$work/sdk-cc"
CC="$work/sdk-cc" sh lmx-dev/libraries/install/build.sh "$tool" "$work/sdk" compact-sdk
bash tools/platforms/attach-abi.sh "$out" "$work/sdk/product"
"$bin/llvm-strip" --strip-unneeded "$out/abi/liblmx.so"
python3 -B tools/embedded/select-adapters.py "$out/abi" android
cp "$root/tools/embedded/android/TERMINAL.md" "$out/README.md"
echo "Experimental Android Terminal ($abi). Run on a device with LMX_APP_DIR set."
