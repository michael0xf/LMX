#!/usr/bin/env bash
# Assemble the pinned tree and its acceptance sources in a NEW folder.
# First argument is mandatory. The optional revision supplies the table and tests only.
set -euo pipefail
[[ $# = 1 || $# = 2 ]] || { echo "usage: bash $0 NEW_DIRECTORY [TABLE_COMMIT]" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
base=d170326123a8a9b5d28598662812dbebb453311e
pin=7cac7e4b2a10bc1bd8ab396c850474809a37516c
table=$(git -C "$root" rev-parse --verify "${2:-$base}^{commit}")
out=$(realpath -m "$1")
mkdir "$out"
cd "$out"
mkdir tree parts
k=lmx-dev/kernel-3
w=dev/k3-work
a=lmx-dev/review/astra
gc=$a/collection/turns
m=$a/mail
git -C "$root" archive "$base" "$k" tests/parser | tar -xf - -C tree
git -C "$root" archive "$pin" "$w/sonnet/emit/apply_emit_mine.py" \
    "$w/sonnet/emit/apply_actor_reader.py" "$w/fifth/static/apply_waits.py" \
    "$w/sonnet/emit/apply_one_chunk.py" "$w/speed/static72/apply1.py" \
    "$w/texts/modifier-tables" "$w/mac-sonnet/modifier-readers/apply.py" \
    "$w/texts/immutable-address/apply.py" "$w/texts/collect-turns/tests" \
    "$m" "$gc" "$a/debug/cases" | tar -xf - -C parts
git -C "$root" archive "$table" "$w/finder/ROOT-ENDTURN-20261229.tsv" tools/lmx_dev/acceptance_cases.tsv | tar -xf - -C parts
git -C "$root" archive "$table" lmx-dev/libraries | tar -xf - -C tree
# Include new cases from a later table without replacing the published 233 sources.
if [[ "$table" != "$base" ]]; then
    git -C "$root" archive "$table" "$k/tests" "$k/programs" | tar -xf - -C parts
    cp -Rn "parts/$k/tests/." "tree/$k/tests/"
    cp -Rn "parts/$k/programs/." "tree/$k/programs/"
fi
(cd parts && git apply "$here/drivers.patch" && git apply "$here/start-asking.patch")
printf '%s\n' "$table" > table.commit
w="$out/parts/$w"
m="$out/parts/$m"
gc="$out/parts/$gc"
dbg="$out/parts/$a/debug"
cases="$out/parts/tools/lmx_dev/acceptance_cases.tsv"
cd tree

# The five builder steps, in order. speed takes the kernel folder.
python3 "$w/sonnet/emit/apply_actor_reader.py" .
python3 "$w/fifth/static/apply_waits.py" .
python3 "$w/sonnet/emit/apply_one_chunk.py" .
python3 "$w/sonnet/emit/apply_emit_mine.py" .
python3 "$w/speed/static72/apply1.py" "$k/kernel"

# Mail and repeated turns. The copier needs the destination tables before their readers.
git apply "$m/base233/mail.patch"
git apply "$here/win-mail.patch"
git apply "$m/repeat.patch"
python3 "$w/texts/modifier-tables/apply.py" "$k"
git apply "$m/modifiers.patch"
python3 "$w/mac-sonnet/modifier-readers/apply.py" "$k/kernel"
python3 "$w/texts/immutable-address/apply.py" "$k"
git apply "$here/settings.patch"

# Each layer can be lifted separately. diagnostics and launch-success touch only tests/programs.
git apply "$gc/turns.patch"
# The second hunk (interpreter_whole) already shipped in d17032612.
git apply --exclude="$k/tests/interpreter_whole.lm2" "$gc/diagnostics.patch"
git apply "$gc/models.patch"
git apply "$gc/each.patch"
git apply "$gc/launch-success.patch"
git apply "$gc/idle.patch"
git apply "$here/debug.patch"
git apply "$here/landing.patch"
git apply "$here/tool-checks.patch"
git apply "$here/door-road.patch"
git apply "$here/post-main.patch"
git apply "$here/debug-limit.patch"
python3 "$m/check-boundary.py" "$k/kernel"

# Start from the preserved inventory, then add any new source in the current table.
python3 "$here/drivers.py" "$cases" "$w/finder/ROOT-ENDTURN-20261229.tsv" > "$out/roots.tsv"
perl "$m/base233/prepare.pl" "$PWD" "$out/roots.tsv" "$cases" "$out/ports"
(cd "$out/ports" && git apply "$here/door-turns.patch")
cp -R "$out/ports/$k/." "$k/"
cp "$out/ports/cases.tsv" "$out/cases.tsv"
cmp <(cut -f1,2,4- "$cases") <(cut -f1,2,4- "$out/cases.tsv")
# Add the extra checks separately from the original table.
for t in nested scalar pending models; do
    cp "$gc/$t.lm2" "$k/tests/turn_$t.lm2"
    printf 'interpreter_%s_turn\tturn_%s.lm2\tTest\\run\t0\tInterpreter roots across nested turns (%s)\n' "$t" "$t" "$t" >> "$out/cases.tsv"
done
cp "$gc/idle-drop.lm2" "$k/tests/turn_idle_drop.lm2"
printf 'turn_idle_drop\tturn_idle_drop.lm2\tTest\\run\t0\tRelease a large Array before waiting for mail\n' >> "$out/cases.tsv"
for name in map elements matrix breaks recursive pause; do
    target="$k/tests/debug_$name.lm2"
    cp "$dbg/cases/$name.lm2" "$target"
    case "$name" in
        map) entry='CheckMap\run' ;;
        elements) entry='Test\run' ;;
        *)
            printf '\n' >> "$target"
            cat "$dbg/cases/driver.lm2.in" >> "$target"
            entry='Test\run'
            ;;
    esac
    printf 'debug_%s\tdebug_%s.lm2\t%s\t0\tDebugger %s\n' "$name" "$name" "$entry" "$name" >> "$out/cases.tsv"
done
# The independent judge and new modifier cases get their own inputs and expectations.
cp "$w/texts/collect-turns/tests/"*.lm2 "$k/tests/"
printf '%s\t%s\t%s\t0\tCollect turns\n' \
    each_over_turn each_over_turn.lm2 'EachOverTurn\run' \
    leap_over_run leap_over_run.lm2 'LeapOverRun\run' \
    idle_l11 idle_l11.lm2 'IdleLarge\run' > "$out/judge.tsv"
mkdir -p "$out/beside/$k/programs"
cp "$w/texts/modifier-tables/programs/"*.lm2 "$out/beside/$k/programs/"
cp "$k/programs/merge_retain_beside.lm2" "$out/beside/$k/programs/"
cp "$w/texts/modifier-tables/ACCEPTANCE-ROWS-beside.tsv" "$out/beside.tsv"
# The first exit leaves the launched text. The second leaves a method called by mail.
sed 's/if: \\turns < 2$/if: \\turns < 3/' "$k/programs/record_turn.lm2" > "$k/programs/record_turn_letter.lm2"
grep -Fq 'if: \turns < 3' "$k/programs/record_turn_letter.lm2"
printf 'record_turn_letter\t../programs/record_turn_letter.lm2\tAcceptanceLaunch\\start\t40\tOwner records after endturn from the launch and from a letter\n' >> "$out/cases.tsv"
python3 "$here/selection.py" "$out/cases.tsv" "$gc/guard.tsv" > "$out/selection"
echo "Tree and table ready in $out"
