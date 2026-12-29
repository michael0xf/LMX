#!/bin/sh
# sljit232.sh (helper, 29 December 2026; opus's order, sonnet's six parts over refs/opus/232g). Through room_wsl.sh. ARCHIVE is the tar of
# git archive refs/opus/232g lmx-dev tools seed docs/runtime_server 'html/*.md' lmx-dev/libraries/sljit lmx-dev/libraries/number.
# Each part is python3 -I dev/k3-work/sonnet/<part>.py TREE on the tree as it stands. A part whose script exits non-zero is rolled back (the tree goes
# back to how it was before that part) and is marked NOT-LANDED with the last line of its output. After each part, landed or not: fast_check_wsl.sh
# (generations, then the 23 sljit_* rows), waited for its FAST-DONE. After the six parts: my draft (draft-state/apply_draft.py over the tree) and
# draft-check/run.sh once, with the tool of the last check. The census is run after this chain, on a copy.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
S=$REPO/dev/k3-work/sonnet
H=$REPO/dev/k3-work/helper
T=/tmp/k3-helper-sljit232/tree
OUT=/tmp/k3-coder-helper-sljit232
STEPS=$OUT/steps.txt
ROWS="sljit_int sljit_wide sljit_widths sljit_calls sljit_pointers sljit_native sljit_fields sljit_addresses sljit_sizes sljit_carried sljit_procedures sljit_named sljit_many sljit_number sljit_said sljit_unit_ops sljit_places sljit_c_calls sljit_loop_stop sljit_c_wrappers sljit_bool sljit_decimal sljit_call_index"
: "${ARCHIVE:?set ARCHIVE to the tar of git archive refs/opus/232g lmx-dev tools seed docs/runtime_server html/*.md lmx-dev/libraries/sljit lmx-dev/libraries/number}"
rm -rf /tmp/k3-helper-sljit232 "$OUT" /tmp/k3-coder-fast-s232p*
mkdir -p "$T" "$OUT" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
ln -s /tmp/k3-tree-sonnet-232/third_party "$T/third_party" || exit 2
echo "start: $(date +%H:%M:%S)" > "$STEPS"
i=0
for part in apply_state apply_depths apply_values apply_inputs apply_fnptr_local apply_jumps; do
    i=$((i + 1))
    rm -rf "$T.before"
    cp -a "$T" "$T.before" || exit 2
    python3 -I "$S/$part.py" "$T" > "$OUT/part$i-$part.out" 2>&1
    code=$?
    if [ "$code" -eq 0 ]; then
        rm -rf "$T.before"
        echo "part $i $part: LANDED" >> "$STEPS"
    else
        rm -rf "$T"
        mv "$T.before" "$T" || exit 2
        echo "part $i $part: NOT-LANDED, exit $code, tree rolled back: $(tail -n 1 "$OUT/part$i-$part.out" | cut -c1-240)" >> "$STEPS"
    fi
    NAME=s232p$i
    F=/tmp/k3-coder-fast-$NAME
    bash "$REPO/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - $ROWS > "$OUT/start$i.txt" 2>&1
    echo "part $i check started: $(cat "$OUT/start$i.txt" | cut -c1-200)" >> "$STEPS"
    waited=0
    while ! grep -q 'FAST-DONE' "$F/log" 2>/dev/null; do
        sleep 60
        waited=$((waited + 1))
        if [ "$waited" -gt 900 ]; then
            echo "part $i check: TIMEOUT after 15 hours" >> "$STEPS"
            break
        fi
    done
    grep -E 'GENERATIONS|of [0-9]+ PASS|FAST-DONE' "$F/log" 2>/dev/null | tail -n 6 | cut -c1-240 | sed "s/^/part $i: /" >> "$STEPS"
done
python3 -I "$H/draft-state/apply_draft.py" "$T" > "$OUT/draft-apply.out" 2>&1
code=$?
echo "draft apply_draft.py: exit $code; last line: $(tail -n 1 "$OUT/draft-apply.out" | cut -c1-200)" >> "$STEPS"
mkdir -p "$T/docs/runtime_server/sljit/check" || exit 2
cp "$H/draft-check/run.sh" "$T/docs/runtime_server/sljit/check/run.sh" || exit 2
TOOL=/tmp/k3-coder-fast-s232p6/generations/tool-gcc/lmx
if [ -x "$TOOL" ]; then
    sh "$T/docs/runtime_server/sljit/check/run.sh" "$TOOL" "$OUT/run" > "$OUT/run.out" 2>&1
    code=$?
    echo "draft run.sh with the tool of part 6: exit $code; first line: $(head -n 1 "$OUT/run.out" | cut -c1-240)" >> "$STEPS"
else
    echo "draft run.sh: no tool at $TOOL" >> "$STEPS"
fi
echo "chain done: $(date +%H:%M:%S)" >> "$STEPS"
