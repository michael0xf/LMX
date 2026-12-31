#!/bin/sh
# Emit the ncfont initializer for a single trusted TrueType face.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh embed_font.sh FONT.ttf OUTPUT.inc' >&2; exit 2; }
bytes=$(mktemp)
trap 'rm -f "$bytes"' EXIT
trap 'exit 1' INT TERM HUP
# Same byte array format as native/build.sh. A signature check catches a
# wrong file type, but only the builder can vouch for the font itself.
od -An -v -tu1 < "$1" > "$bytes"
awk 'NR == 1 {if ($1 != 0 || $2 != 1 || $3 != 0 || $4 != 0) exit 1; tables=$5*256+$6}
     {for (i=1;i<=NF;i++) printf "%d,",$i; print ""; n+=NF}
     END {if (!tables || n<12+16*tables) exit 1}' "$bytes" > "$2" ||
    { echo "Expected a single TrueType font: $1" >&2; exit 2; }
