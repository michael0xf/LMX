#!/usr/bin/env bash
# Experimental, unsigned Commander for a native Android terminal (no APK).
# Usage: ANDROID_NDK=... bash tools/embedded/android/terminal.sh arm64-v8a NEW_DIR
set -eo pipefail
export LC_ALL=C
abi=${1:?expected arm64-v8a or x86_64}
out=$(realpath -m "${2:?expected a new output directory}")
case $abi in
    arm64-v8a) triple=aarch64-linux-android; machine=AArch64 ;;
    x86_64) triple=x86_64-linux-android; machine='Advanced Micro Devices X86-64' ;;
    *) echo "Unknown ABI: $abi" >&2; exit 2 ;;
esac
bin=${ANDROID_NDK:-${ANDROID_NDK_HOME:?set ANDROID_NDK}}/toolchains/llvm/prebuilt/linux-x86_64/bin
bin=$(cd "$bin" && pwd -P)
export ANDROID_REAL_CC="$bin/${triple}30-clang"
cd "$(dirname "$0")/../../.."
root=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
mkdir "$out" "$work/tool"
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
# Replace only the two private links with target-specific copies.
rm "$src/$native/sessions.lm2" "$src/$native/port_apps.h"
sed 's|"/bin/sh"|"/system/bin/sh"|g' "$native/sessions.lm2" > "$src/$native/sessions.lm2"
sed -e 's/^#ifdef __ANDROID__$/#if defined(__ANDROID__) \&\& defined(NC_GUI)/' \
    -e 's/^#if defined(NC_SDL_TEST)$/#if defined(NC_SDL_TEST) || defined(__ANDROID__)/' \
    "$native/port_apps.h" > "$src/$native/port_apps.h"
grep -q '"/system/bin/sh"' "$src/$native/sessions.lm2"

# Avoid the host libatomic path auto-detected by the Linux builder.
export ATOMIC=-latomic HOSTCC=gcc TARGET=linux LMX_DB_CLIENTS=0 LMX_START=full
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
sh "$native/build.sh" --no-graphics "$tool" "$out"
exe=$out/lmx_commander
"$bin/llvm-strip" --strip-unneeded "$exe"
readelf -h "$exe" | grep -F 'Machine:' | grep -F -- "$machine"
readelf -l "$exe" | grep -F '/system/bin/linker64'
readelf -lW "$exe" | awk '
    $1 == "LOAD" { count++; if ($NF != "0x4000" && $NF != "0x10000") exit 1 }
    END { if (!count) exit 1 }'
readelf -d "$exe" | awk '
    /[(]NEEDED[)]/ { print; if ($NF !~ /^\[lib(c|dl|m)\.so\]$/) exit 1 }'
for file in lmx.sqlite lmx_commander.sqlite lmx_commander.lmx; do test -s "$out/$file"; done
sh "$doc/http/network/kit/licenses.sh" "$out" linux
cp "$root/tools/embedded/android/TERMINAL.md" "$out/README.md"
echo "Experimental Android Terminal ($abi). Run on a device with LMX_APP_DIR set."
