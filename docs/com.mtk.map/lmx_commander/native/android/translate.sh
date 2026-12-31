#!/bin/sh
# Stage Commander sources the same way as native/build.sh and translate them.
set -eu
root=$(cd "$(dirname "$0")/../../../../.." && pwd)
here=$root/docs/com.mtk.map/lmx_commander/native
docs=$here/..
tool=${TOOL:-/home/mtk/k3-tool/lmx}
[ "$#" = 1 ] || { echo "usage: TOOL=... NC_SDL=1 LMX_START=full|compact sh translate.sh OUT" >&2; exit 2; }
out=$1
profile=${LMX_START:-full}
mkdir -p "$out"
dir=$out/stage
rm -rf "$dir"
mkdir -p "$dir/src/modules" "$dir/product"
for name in document syntax tools playlist list shell terminal viewer; do
    cp "$docs/$name.lm2" "$dir/src/modules/"
done
cp "$docs/ports/vterm.lm2" "$dir/src/modules/"
case "$profile" in
    full)
        cp "$here/script.lm2" "$dir/src/modules/"
        generator=$root/lmx-dev/libraries/service/generator
        cp "$generator/model.lm2" "$dir/src/modules/service_model.lm2"
        cp "$generator/emit.lm2" "$dir/src/modules/service_emit.lm2" ;;
    compact) cp "$here/script_compact.lm2" "$dir/src/modules/script.lm2" ;;
    *) echo 'LMX_START must be full or compact' >&2; exit 2 ;;
esac
for name in window ide database db_editor agent directory console embedded sessions switcher marks tools_ui operations api actions_ui text find archive shared tree shared_file shared_search images live recovery documents revisions machine machine_term machine_batch; do
    cp "$here/$name.lm2" "$dir/src/modules/"
done
for name in sheet view changes workbook file; do
    cp "$here/tables/$name.lm2" "$dir/src/modules/tables_$name.lm2"
done
cp "$here"/table_*.lm2 "$dir/src/modules/"
for name in qr link; do
    cp "$here/qr/$name.lm2" "$dir/src/modules/qr_$name.lm2"
done
cp "$here/panels/rename.lm2" "$here/panels/pages.lm2" "$here/panels/spectrum.lm2" "$here/panels/track.lm2" "$dir/src/modules/"
for source in "$here"/qr_*.lm2 "$here"/rename_*.lm2 "$here"/pdf_*.lm2 "$here"/audio_*.lm2 "$here"/gps_*.lm2 "$here"/extra_*.lm2; do
    if [ -f "$source" ]; then cp "$source" "$dir/src/modules/"; fi
done
if [ "${NC_SDL:-0}" = 1 ]; then
    for name in keyboard correction typo; do cp "$here/$name.lm2" "$dir/src/modules/"; done
else
    cp "$here/keyboard_off.lm2" "$dir/src/modules/keyboard.lm2"
fi
sound=disabled
if [ "${LMX_NO_AUDIO:-0}" != 1 ] && { [ "${NC_SDL:-0}" = 1 ] || [ "${LMX_TEST_AUDIO:-0}" = 1 ]; }; then
    sound=enabled
fi
cat "$here/audio/$sound.lm2" >> "$dir/src/modules/tools_ui.lm2"
cat "$here/ssh.lm2" >> "$dir/src/modules/sessions.lm2"
cat "$here/ssh_ui.lm2" >> "$dir/src/modules/window.lm2"
if [ "${NC_SDL:-0}" != 1 ]; then sh "$here/terminal_nav.sh" "$dir/src/modules"; fi
if [ "${NC_SDL:-0}" = 1 ]; then
    sh "$here/gui/assemble.sh" "$dir/src/modules"
fi
for name in layout menus example calculator; do
    printf 'static unsigned char nc_%s_doc[] = {\n' "$name"
    asset="$docs/$name.lmx"
    if [ "$name" = calculator ]; then asset="$here/calculator.lmx"; fi
    od -An -v -tu1 "$asset" | awk '{for(i=1;i<=NF;i++)printf "%s,",$i;print ""}'
    echo '0};'
done >"$dir/assets.h"
sh "$root/tools/lmx_dev/about.sh" "$dir/lmx_about.h"
lib=$root/lmx-dev/libraries
app=$root/docs/com.mtk.map/http/app
sh "$lib/mcp/actions/stage.sh" "$dir/src/modules"
cp "$app/http.lm2" "$dir/src/modules/"
for pkg in door mcp db crypto; do
    mkdir "$dir/src/$pkg"
    cp "$lib/$pkg/$pkg.lm2" "$dir/src/$pkg/"
done
mkdir "$dir/src/install"
{
    cat "$lib/install/transport.lm2"
    sed -e '/^include: "transport.lm2"$/d' -e 's/transport\.transport\\fetch/transport\\fetch/g' "$lib/install/install.lm2"
} >"$dir/src/install/install.lm2"
sh "$lib/install/embed.sh" "$dir/install_list.h" "${INSTALL_LIST:-$lib/install/modules.v2.lmx}" "${INSTALL_PUB:-$lib/install/modules.v2.pub}"
with_db=${LMX_DB_CLIENTS:-1}
case $with_db in
    1)
        cp "$lib/db/clients/check.lm2" "$here/db_command.lm2" "$dir/src/modules/"
        printf '%s\n' 'NcDbCommand.app\run()' > "$dir/src/program.lm2" ;;
    0) printf '%s\n' 'NcWindow.app\run()' > "$dir/src/program.lm2" ;;
    *) echo 'LMX_DB_CLIENTS must be 0 or 1' >&2; exit 2 ;;
esac
printf '%s\n' 'recipe:' '    start: full' '    packages: modules door mcp db crypto install' '    product: "lmx.c"' \
    '    catalogue: "lmx.rows"' '    checks:' > "$dir/src/recipe.lm2"
echo "translating $profile with $tool"
"$tool" "$dir/src/recipe.lm2" "$dir/src" "$dir/src/program.lm2" "$dir/product"
ls -l "$dir/product"
echo "translated $profile"
