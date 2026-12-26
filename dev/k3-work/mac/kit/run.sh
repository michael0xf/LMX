# the kit of docs/com.mtk.map/http/network with its window on macOS (mac, 26 December 2026): the SDL3 runtime, the font and the decoder from the sources of
# the tree, then kit/check_macos.sh. sh run.sh <tool: .../lmx> <work folder, not there yet>
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
tool=$1; work=$2
mkdir "$work" || exit 2
work=$(cd "$work" && pwd -P)
git log -1 --format='tree %h'
G=docs/com.mtk.map/lmx_commander/native/gui
for step in build_sdl font_mac build_image; do
    JOBS=4 sh $G/$step.sh "$work/sdl" > "$work/$step.log" 2>&1 || { echo "RED $step"; grep -m5 -i 'error' "$work/$step.log" | cut -c1-200; exit 1; }
    echo "built by $step"
done
cd docs/com.mtk.map/http/network || exit 2
# EXTRA_CC_FLAGS: added to clang for a run past a fault that is not mine to mend in the tree
if [ -n "${EXTRA_CC_FLAGS:-}" ]; then
    printf '#!/bin/sh\nexec clang %s "$@"\n' "$EXTRA_CC_FLAGS" > "$work/cc"; chmod +x "$work/cc"; export CC="$work/cc"
fi
MIX_SHOW_WINDOW=1 sh kit/check_macos.sh "$tool" "$work/kit" "$work/sdl" > "$work/check.log" 2>&1
code=$?
echo "check_macos exit $code"
grep -E '^(PASS|FAIL)|PASS |FAIL|Error|error:|Traceback' "$work/check.log" | head -40 | cut -c1-250
[ $code = 0 ] || tail -25 "$work/check.log" | cut -c1-250
exit $code
