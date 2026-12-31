#!/usr/bin/env bash
# Stage the same stripped library used in Compact APK together with its CLI.
set -euo pipefail
abi=$1
build=$2
target=$3
case $abi in
    arm64-v8a) arch=arm64; machine=AArch64 ;;
    x86_64) arch=x86_64; machine='Advanced Micro Devices X86-64' ;;
    *) exit 2 ;;
esac
app=docs/com.mtk.map/lmx_commander/native/android/app
version=$(awk -F'"' '/^ *versionName / {print $2}' "$app/build.gradle")
[[ $version =~ ^[0-9]+-r[0-9]+$ ]]
name=LMX-Compact-Terminal-$version-android-$arch
out=$target/LMX
mkdir -p "$out/licenses" "$target/dist"
cp "$build/lmx" "$build/sdk/product"/{liblmx.so,lmx.h,lmx_module.h,lmx_loader.h,exports.txt,check.c} "$out/"
# Keep the source example self-contained even though NT and Android share the client.
api=lmx-dev/libraries/api
cp lmx-dev/libraries/install/compact/client.c "$out/"
sed 's|^#include ".*client.c"$|#include "client.c"|' tools/embedded/android/compact.c > "$out/compact.c"
mkdir -p "$out/bindings" "$out/python/lmx"
cp "$api"/python/lmx/*.py "$out/python/lmx/"
cp "$api/bindings/files.txt" "$out/bindings/"
while IFS= read -r file; do
    case $file in ""|/*|*..*) exit 2 ;; esac
    mkdir -p "$out/bindings/$(dirname "$file")"
    cp "$api/bindings/$file" "$out/bindings/$file"
done < "$api/bindings/files.txt"
python3 -B "$out/bindings/check_abi.py"
cc -std=c99 -Wall -Werror -fsyntax-only -I"$out" "$out/compact.c"
cp tools/embedded/android/COMPACT.md "$out/README.md"
cmp "$out/liblmx.so" "$app/src/compact/jniLibs/$abi/liblmx.so"
for image in "$out/lmx" "$out/liblmx.so"; do
    readelf -h "$image" | grep -F 'Machine:' | grep -F -- "$machine"
    readelf -lW "$image" | awk '$1 == "LOAD" { n++; if ($NF != "0x4000" && $NF != "0x10000") exit 1 } END { if (!n) exit 1 }'
done
readelf -l "$out/lmx" | grep -F '/system/bin/linker64'
sh docs/com.mtk.map/http/network/kit/licenses.sh "$target" linux
for license in LMX libsodium miniz mbedtls zlib curl CC0-1.0 NOTICES; do
    cp "$target/licenses/$license.txt" "$out/licenses/"
done
cat > "$out/PACKAGE.LMX" <<END
package:
    name: "lmx-compact-terminal"
    version: "$version"
    platform: "android-$arch"
    entry: "LMX/lmx"
END
cd "$target"
find LMX -type f | LC_ALL=C sort | zip -q -9 -X "dist/$name.zip" -@
cd dist
unzip -tqq "$name.zip"
sha256sum "$name.zip" | tee SHA256SUMS
echo "name=$name" >> "${GITHUB_OUTPUT:-/dev/null}"
