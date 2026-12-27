#!/bin/sh
# Apply the normal pinned preparation first, then adapt only the HTTP build
# copy. The systems package and direct users of the vendored source stay as-is.
# Arguments: the vendor root, a fresh output directory, and the package rows.
set -eu
[ "$#" = 3 ] || exit 2
vendor=$1
out=$2
rows=$3
app=$(cd "$(dirname "$0")" && pwd -P)
source=$vendor/dyad/src
sh "$vendor/../extensions/systems/prepare_dyad.sh" "$source" "$out"
patch -s -i "$app/dyad-actors.patch" "$out/dyad.c"
# Refuse a build with the old global loop or a second copy of Dyad.
awk -F '\t' -v OFS='\t' -v from="$source/dyad.c" -v to="$out/dyad.c" '
    $1 == "source" && $2 == from { $2 = to; n++ }
    { print }
    END { if (n != 1) exit 3 }' "$rows" > "$rows.prepared" ||
    { echo "Expected one Dyad source row for the HTTP package" >&2; exit 2; }
mv "$rows.prepared" "$rows"
