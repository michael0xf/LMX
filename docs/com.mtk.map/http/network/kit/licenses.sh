#!/bin/sh
# Stage the notices from the exact sources used for the kit. Run before
# setting archive modes and timestamps, in a fresh staging directory.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
export LC_ALL=C
[ "$#" = 1 ] || [ "$#" = 2 ] || { echo 'usage: licenses.sh STAGED_KIT [linux|win|mac]' >&2; exit 2; }
target=${2:-${TARGET:-linux}}
case "$target" in
    linux|win|mac) ;;
    *) echo "Unsupported license target: $target" >&2; exit 2 ;;
esac
root=$(cd "$(dirname "$0")/../../../../.." && pwd -P)
kit=$(cd "$1" && pwd -P)
dest=$kit/licenses
window=$kit/window
if [ -f "$kit/lmx-gui" ]; then window=$kit; fi
mkdir "$dest"
if [ -n "${INSTALL_CA_FILE:-}" ] && [ -n "${INSTALL_CA_NOTICE:-}" ]; then
    cp "$INSTALL_CA_NOTICE" "$dest/ca-roots.txt"
fi
cp "$root/LICENSE" "$dest/LMX.txt"
if [ "${LMX_KIT_TARGET:-}" != dos ] && [ "${LMX_KIT_TARGET:-}" != portable ]; then
    cp "$root/third_party/sljit/LICENSE" "$dest/sljit.txt"
fi
if [ -d "$window" ]; then
    cp "$root/docs/com.mtk.map/lmx_commander/native/gui/GLYPHS-LICENSE.txt" "$dest/GLYPHS-LICENSE.txt"
fi
if [ "$target" = win ]; then
    cp "$root/docs/com.mtk.map/http/network/kit/portability/winpthreads-COPYING.txt" "$dest/winpthreads.txt"
fi
if [ "$target" = linux ] && { [ "${LMX_KIT_TARGET:-}" = static ] || [ "${LMX_KIT_TARGET:-}" = linux ]; }; then
    musl_notice=${MUSL_COPYRIGHT:-"$root/docs/com.mtk.map/http/network/kit/portability/musl-COPYRIGHT.txt"}
    cp "$musl_notice" "$dest/musl.txt"
    if [ -d "$window" ] && [ -n "${SDL_RUNTIME:-}" ] && [ -d "$SDL_RUNTIME/licenses" ]; then
        cp -R "$SDL_RUNTIME/licenses" "$dest/window"
    fi
fi
if [ "${LMX_KIT_TARGET:-}" = portable ] && [ -n "${LMX_LIBRARIES:-}" ]; then
    cd "$LMX_LIBRARIES"
else
    cd "$root/third_party/lmx_c99_compact/vendor"
fi
for name in libsodium llhttp dyad cjson miniz libvterm mbedtls zlib qoi stb quirc dr_libs xxhash jsmn; do
    cp "$name/LICENSE" "$dest/$name.txt"
done
cat kissfft/COPYING kissfft/LICENSES/BSD-3-Clause > "$dest/kissfft.txt"
cp stb/stb_image_resize_LICENSE "$dest/stb-resize.txt"
cp md4c/LICENSE.md "$dest/md4c.txt"
cp curl/COPYING "$dest/curl.txt"
cp libssh2/COPYING "$dest/libssh2.txt"
cp qrcodegen/LICENSE_NOTICE.txt "$dest/qrcodegen.txt"
cp libtiff/LICENSE.md "$dest/libtiff.txt"
cp pdfio/LICENSE "$dest/pdfio.txt"
cp pdfio/NOTICE "$dest/pdfio-NOTICE.txt"
cp xlsxio/LICENSE.txt "$dest/xlsxio.txt"
cp geodesic/LICENSE.txt "$dest/geodesic.txt"
cp expat/COPYING "$dest/expat.txt"
cp zlib/contrib/minizip/LICENSE.Info-Zip "$dest/Info-Zip.txt"
cp decnumber/ICU-license.html "$dest/"
cp sqlite3/PUBLIC_DOMAIN_NOTICE.txt "$dest/sqlite3.txt"
# CC0 is shared with other vendors. Only the license text is needed here.
cp matio/LICENSES/CC0-1.0.txt "$dest/"

# A few components carry additional notices *inside* the compiled files.
# Keep the original wording. Stop if a vendor update moves a notice.
notice() {
    printf '\n%s\n\n' "$1"
    awk -v begin="$2" -v end="$3" '
        $0 ~ begin { writing = 1 }
        writing { print }
        writing && $0 ~ end { found = 1; exit }
        END { if (!found) exit 1 }
    ' "$1" || { echo "Missing notice in $1" >&2; exit 1; }
}
s=libsodium/src/libsodium
{
    notice "$s/crypto_hash/sha256/cp/hash_sha256_cp.c" 'Copyright.*Colin Percival' 'SUCH DAMAGE'
    notice "$s/crypto_pwhash/argon2/argon2.c" 'Argon2 source code package' 'creativecommons.org'
    notice "$s/crypto_pwhash/argon2/argon2-encoding.c" 'Example code for a decoder' 'Copyright.*Thomas Pornin'
    notice "$s/crypto_generichash/blake2b/ref/blake2b-ref.c" 'BLAKE2 reference source' 'creativecommons.org'
    notice mbedtls/library/platform_util.c 'Copyright The Mbed TLS Contributors' 'SPDX-License-Identifier'
    notice curl/lib/curlx/inet_ntop.c 'Copyright.*Internet Software Consortium' 'SPDX-License-Identifier: ISC'
    notice curl/lib/curlx/inet_pton.c 'Copyright.*Internet Software Consortium' 'SPDX-License-Identifier: ISC'
    notice curl/lib/md4.c 'written by Alexander Peslyak' 'ABSOLUTELY NO WARRANTY'
    notice curl/lib/md5.c 'written by Alexander Peslyak' 'ABSOLUTELY NO WARRANTY'
    notice libvterm/src/unicode.c 'Markus Kuhn --' 'Latest version:'
    notice miniz/miniz_zip.c 'Copyright.*Martin Raiber' 'Copyright.*Martin Raiber'
    notice zlib/contrib/minizip/zip.c 'Copyright.*Gilles Vollant' 'Copyright.*Mathias Svensson'
    notice zlib/contrib/minizip/unzip.c 'Copyright.*Gilles Vollant' 'Copyright.*Mathias Svensson'
    notice decnumber/decNumber.c 'Copyright.*IBM' 'ICU License'
    notice decnumber/decNumber.h 'Copyright.*IBM' 'ICU License'
} > "$dest/NOTICES.txt"

# pack.sh may be repacking someone else's build. Read the linked client's
# version string, which survives strip, instead of guessing from the host.
db_notice() {
    [ -f "$2" ] && [ -s "$2" ] || { echo "Missing or empty $1 notice: $2" >&2; exit 1; }
    printf '\n%s\n\n' "$1"
    cat "$2"
}
db_licenses() {
    set --
    suffix=
    if [ "$target" = win ]; then suffix=.exe; fi
    for app in "$window/lmx-gui" "$kit/terminal/lmx$suffix" "$window/lmx$suffix" \
        "$kit/terminal/lmx_commander$suffix" "$window/lmx_commander$suffix" \
        "$kit/terminal/liblmxlibraries.so" "$window/liblmxlibraries.so"; do
        if [ -f "$app" ]; then set -- "$@" "$app"; fi
    done
    [ "$#" -gt 0 ] || return 0
    grep -aFq 'Trilogy ' "$@" || { [ "$?" = 1 ] && return 0; exit 1; }

    {
        db_notice 'MySQL (Trilogy)' trilogy/LICENSE
        db_notice 'PostgreSQL (libpq)' postgresql/COPYRIGHT
        db_notice 'libpq support libraries' postgresql/THIRD_PARTY_NOTICES.txt
        notice postgresql/src/port/strlcpy.c 'Copyright.*Todd C. Miller' '^ [*]/'
        notice postgresql/src/port/strlcat.c 'Copyright.*Todd C. Miller' '^ [*]/'
        notice mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client.c 'Copyright.*MongoDB, Inc' '^ [*]/'
        db_notice 'MongoDB C Driver - Apache License 2.0' mongo_c_driver/COPYING
        db_notice 'MongoDB C Driver' mongo_c_driver/THIRD_PARTY_NOTICES
        db_notice 'libmongoc' mongo_c_driver/src/libmongoc/THIRD_PARTY_NOTICES
        db_notice 'libbson (including jsonsl)' mongo_c_driver/src/libbson/THIRD_PARTY_NOTICES
        db_notice 'utf8proc and Unicode data' mongo_c_driver/src/utf8proc-2.11.3/LICENSE.md
        if grep -aFq 'c-ares SRV/TXT lookup' "$@"; then
            db_notice 'c-ares (MIT)' cares/LICENSE.md
            awk '/^ [*] Copyright/ && !seen[$0]++' cares/include/*.h cares/src/lib/*.[ch] cares/src/lib/*/*.[ch]
            for file in inet_ntop inet_net_pton ares_sortaddrinfo; do
                notice "cares/src/lib/$file.c" 'Copyright' '^ [*]/'
            done
            if [ "$target" = mac ]; then
                notice cares/src/lib/thirdparty/apple/dnsinfo.h 'Copyright.*Apple' '^ [*]/'
            fi
        fi
        db_notice 'OpenSSL 3' "${LMX_OPENSSL_NOTICE:-openssl/LICENSE.txt}"
        # OpenSSL may be built without compression. Test for the
        # zstd error table, not MongoDB's "zstd not compiled in".
        if [ -n "${LMX_ZSTD_NOTICE:-}" ] || grep -aFq 'Unknown frame descriptor' "$@"; then
            db_notice 'Zstandard' "${LMX_ZSTD_NOTICE:-zstd/LICENSE}"
        fi
    } > "$dest/DB-NOTICES.txt"
}
db_licenses

# Use the notice in the actual miniaudio header. The terminal uses its
# converter independently of the optional window's playback configuration.
for edition in "$kit/terminal" "$window"; do
    if [ -d "$edition" ] && ! window_without_audio "$edition"; then
        notice miniaudio/miniaudio.h '^This software is available as a choice' '^SOFTWARE[.]' > "$dest/miniaudio.txt"
        break
    fi
done
if [ -d "$window" ]; then
    cp sdl3/LICENSE.txt "$dest/SDL3.txt"
    cp sdl3/src/hidapi/LICENSE-orig.txt "$dest/HIDAPI.txt"
    cp sdl3/src/video/yuv2rgb/LICENSE "$dest/yuv2rgb.txt"
    cp yxml/COPYING "$dest/yxml.txt"
    cp msf_gif/LICENSE_NOTICE.txt "$dest/msf_gif.txt"
    cp libwebp/COPYING "$dest/libwebp.txt"
    cp libwebp/PATENTS "$dest/libwebp-PATENTS.txt"
    notice sdl3/src/video/khronos/KHR/khrplatform.h 'Copyright.*Khronos' '^[*]/' >> "$dest/NOTICES.txt"
    if [ "$target" = linux ]; then
        {
            notice sdl3/src/filesystem/unix/SDL_sysfilesystem.c 'Copyright.*Red Hat' '^[*]/'
            notice sdl3/src/video/x11/edid-parse.c 'Copyright.*Red Hat' '^ [*]/'
            notice sdl3/src/events/imKStoUCS.c 'Copyright.*Jamey Sharp' '^[*]/'
        } >> "$dest/NOTICES.txt"
    fi
fi
for copy in "$dest"/*; do
    [ -s "$copy" ] || { echo "Empty license: $copy" >&2; exit 1; }
done
