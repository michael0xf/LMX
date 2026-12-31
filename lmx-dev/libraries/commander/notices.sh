#!/bin/sh
# Derive notices from the same checked sources as the application kit.
# Do not guess a licence for a library missing its notice.
set -eu
root=$(cd "$(dirname "$0")/../../.." && pwd)
bundle=$root/third_party/lmx_c99_compact
vendor=${LMX_LIBRARIES:-$bundle/vendor}
work=$1
out=$2
mkdir "$work/terminal"
LMX_KIT_TARGET=portable sh "$root/docs/com.mtk.map/http/network/kit/licenses.sh" "$work" linux
licenses=$work/licenses
cp "$bundle/LICENSE.integration" "$licenses/LMX-C99.txt"
cp "$vendor/msf_gif/LICENSE_NOTICE.txt" "$licenses/msf_gif-LICENSE.txt"
cp "$vendor/yxml/COPYING" "$licenses/yxml-COPYING.txt"
cp "$vendor/libwebp/COPYING" "$licenses/libwebp-COPYING.txt"
cp "$vendor/libwebp/PATENTS" "$licenses/libwebp-PATENTS.txt"
sed -n '/^<pre>/,/^<\/pre>/{ /^</!p; }' "$licenses/ICU-license.html" > "$licenses/ICU-license.txt"
grep -q 'COPYRIGHT AND PERMISSION NOTICE' "$licenses/ICU-license.txt"
rm "$licenses/ICU-license.html"
for file in "$licenses"/*; do
    test -s "$file" || { echo "Empty notice: $file" >&2; exit 1; }
done
mkdir -p "$out/licenses"
cp "$licenses"/* "$out/licenses/"
