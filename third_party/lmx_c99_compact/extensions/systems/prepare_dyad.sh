#!/bin/sh
# Prepares the pinned Dyad source for the LMX systems package. One script for every builder that takes dyad.c:
# the CMake of this folder (the branch that is not Windows) and the http check build (docs/com.mtk.map/http/app/check/build.sh).
#   sh prepare_dyad.sh SOURCE_DIR OUT_DIR
# SOURCE_DIR is the folder of the vendored Dyad source (third_party/lmx_c99_compact/vendor/dyad/src): it is read, never written.
# OUT_DIR is a folder of the build: the prepared dyad.c is written there, and only after both checks pass.
# The vendored dyad.c must have the pinned sha256 PIN_IN; otherwise the script refuses with the words below and writes nothing.
# The one patch, dyad-select-add.patch beside this script, changes the bound of select_add (the branch that is not Windows)
# from < to <=: a descriptor equal to capacity * FD_SETSIZE (1024 at capacity 1) was written past the end of its set.
# The Windows branch has its own bound and is not changed. The result must have the pinned sha256 PIN_OUT.
set -eu
# the tools it needs: a refusal names the missing tool, it never blames the patch for it
command -v patch > /dev/null 2>&1 || { echo "prepare_dyad.sh: the patch program (patch) is not on this machine. Nothing was written." >&2; exit 2; }
PIN_IN=e18636c8c35016049137f8985edcea287daa67d151cb1c5b2771ad4086b06a24
PIN_OUT=dd3c9a49616d56c837750701694504e21c57bdf63046779f9885e62ed6b06129
HERE=$(cd "$(dirname "$0")" && pwd)
PATCH=$HERE/dyad-select-add.patch
sum256() {
    if command -v sha256sum >/dev/null 2>&1; then
        result=$(sha256sum < "$1") || return 1
    elif command -v cmake >/dev/null 2>&1; then
        result=$(cmake -E sha256sum "$1") || return 1
    else
        echo "prepare_dyad.sh: install sha256sum or CMake on the build machine." >&2
        return 2
    fi
    printf '%s\n' "${result%% *}"
}
[ $# = 2 ] || { echo "prepare_dyad.sh SOURCE_DIR OUT_DIR" >&2; exit 2; }
SRC=$1/dyad.c
OUT=$2
[ -f "$SRC" ] || { echo "prepare_dyad.sh: no Dyad source at $SRC" >&2; exit 2; }
[ -f "$PATCH" ] || { echo "prepare_dyad.sh: the patch is missing: $PATCH" >&2; exit 2; }
got=$(sum256 "$SRC")
if [ "$got" != "$PIN_IN" ]; then
    echo "prepare_dyad.sh: $SRC has sha256 $got, not the pinned $PIN_IN. The patch was checked for the pinned file only: review the select_add bound before the pin is changed. Nothing was written." >&2
    exit 2
fi
PART=$OUT.partial
rm -rf "$PART"
mkdir -p "$PART" || exit 2
cp "$SRC" "$PART/dyad.c" || { rm -rf "$PART"; exit 2; }
if ! patch -s -i "$PATCH" "$PART/dyad.c"; then
    rm -rf "$PART"
    echo "prepare_dyad.sh: the patch does not apply to $SRC. Nothing was written." >&2
    exit 3
fi
got=$(sum256 "$PART/dyad.c") || { rm -rf "$PART"; exit 4; }
if [ "$got" != "$PIN_OUT" ]; then
    rm -rf "$PART"
    echo "prepare_dyad.sh: the prepared file has sha256 $got, not $PIN_OUT. Nothing was written." >&2
    exit 4
fi
mkdir -p "$OUT" || { rm -rf "$PART"; exit 2; }
mv "$PART/dyad.c" "$OUT/dyad.c" || { rm -rf "$PART"; exit 2; }
rm -rf "$PART"
echo "prepare_dyad.sh: $OUT/dyad.c, sha256 $PIN_OUT"
