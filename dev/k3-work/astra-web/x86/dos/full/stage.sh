#!/bin/sh
# Reuse the native Commander source selection, documents and package layout.
set -eu
[ "$#" = 1 ] || exit 2
dos=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$dos/../../../../../.." && pwd)
here=$root/docs/com.mtk.map/lmx_commander/native
docs=$here/..
mkdir -p "$1"
dir=$(cd "$1" && pwd)
# The common library builder uses the DJGPP alignment for XXH3.
export LMX_START=full NC_SDL=0
# Only run the platform-independent staging steps, stopping before HTTPS.
awk '
    /^mkdir -p "\$dir\/src\/modules"/ {take=1}
    /^case \$\(uname -s\)/ {take=0}
    /^cat "\$here\/ssh.lm2"/ {take=1}
    /^LMX_CHAT=1 / {take=0}
    take {
        gsub(/PAINT\|MATH\|TERMPANE/, "__DOS_NONE__")
        if ($0 ~ /asset=.*docs.*name.*lmx/) {
            print
            print "    if [ \"$name\" = layout ]; then asset=\"$dir/layout.lmx\"; fi"
            next
        }
        print
    }
' "$here/build.sh" > "$dir/stage.inc"
# Fit all six menus and all ten key hints on an 80-column EGA.
sed -e 's/caption: "Applications"/caption: "Apps"/' \
    -e 's/caption: "RenMov"/caption: "Move"/' -e 's/caption: "Delete"/caption: "Del"/' \
    -e 's/caption: "PullDn"/caption: "Menu"/' "$docs/layout.lmx" > "$dir/layout.lmx"
. "$dir/stage.inc"
# Use the same FAT paths, archive reader and module receipts in Commander
# and in both standalone Compact programs.
python3 "$dos/../compact/stage.py" "$root/lmx-dev/libraries/install" "$dir"
test -s "$dir/assets.h"
test -s "$dir/src/modules/nav_data.lm2"
printf '%s\n' 'NcWindow.app\run()' > "$dir/src/program.lm2"
{
    printf '%s\n' 'recipe:' '    start: full' '    packages: modules door mcp db crypto install' '    product: "lmx.c"' '    catalogue: "lmx.rows"'
    printf '%s\n' '    targets:' '        dos:' '            switches: "-march=i386"' '            libraries: ""' '    checks:'
} > "$dir/src/recipe.lm2"
