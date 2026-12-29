#!/usr/bin/env bash
# Recreate the checked 234 overlay and its inputs outside the checkout.
set -euo pipefail
if [[ $# != 1 && ( $# != 2 || $2 != --without-models ) ]]; then
    echo "Usage: bash $0 NEW_DIRECTORY [--without-models]" >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
out=$(realpath -m "$1")
mkdir "$out"
cd "$out"
mkdir repo tree
k=lmx-dev/kernel-3
base=1eeffc1bf416a07657a4b973612b1793408f5b1f
w=dev/k3-work
m=lmx-dev/review/astra/mail
git -C "$root" archive 7a222fa51 "$k" | tar -xf - -C tree
git -C "$root" archive "$base" "$w/opus/base233/233J-over-7a222fa51.patch" \
    "$m" "$w/texts/modifier-tables/apply.py" "$w/mac-sonnet/modifier-readers/apply.py" \
    "$w/texts/immutable-address/apply.py" "$w/finder/ROOT-ENDTURN-20261229.tsv" \
    tools/lmx_dev/acceptance_cases.tsv | tar -xf - -C repo
cd tree
m="$out/repo/$m"
w="$out/repo/$w"
git apply "$w/opus/base233/233J-over-7a222fa51.patch"
git apply "$m/base233/mail.patch"
git apply "$m/repeat.patch"
python3 "$w/texts/modifier-tables/apply.py" "$k"
git apply "$m/modifiers.patch"
python3 "$w/mac-sonnet/modifier-readers/apply.py" "$k/kernel"
python3 "$w/texts/immutable-address/apply.py" "$k"
cases="$out/repo/tools/lmx_dev/acceptance_cases.tsv"
perl "$m/base233/prepare.pl" "$PWD" "$w/finder/ROOT-ENDTURN-20261229.tsv" "$cases" "$out/ports"
cp -R "$out/ports/$k/." "$k/"
cmp <(cut -f1,2,4- "$cases") <(cut -f1,2,4- "$out/ports/cases.tsv")
mkdir -p "$out/before/$k"
cp -R "$k"/{kernel,recipe.lm2,tool-program.lm2} "$out/before/$k/"
git apply "$here/turns.patch" "$here/diagnostics.patch"
tests=(nested scalar pending)
if [[ ${2:-} != --without-models ]]; then
    git apply "$here/models.patch"
    tests+=(models)
fi
git apply "$here/each.patch" "$here/launch-success.patch"
git apply "$here/idle.patch"
python3 "$m/check-boundary.py" "$k/kernel"
sed 's/the arena of a run of the interpreter is not collected under it/an active interpreter keeps its places through a collection/' "$out/ports/cases.tsv" > "$out/cases.tsv"
for t in "${tests[@]}"; do
    cp "$here/$t.lm2" "$k/tests/turn_$t.lm2"
    printf 'interpreter_%s_turn\tturn_%s.lm2\tTest\\run\t0\tInterpreter roots across nested turns (%s)\n' "$t" "$t" "$t" >> "$out/cases.tsv"
done
cp "$here/idle-drop.lm2" "$k/tests/turn_idle_drop.lm2"
printf 'turn_idle_drop\tturn_idle_drop.lm2\tTest\\run\t0\tRelease a large Array before waiting for mail\n' >> "$out/cases.tsv"
judge=dev/k3-work/texts/collect-turns/tests
git -C "$root" archive 207e64e8bf9c42b1a0c57bccde627f0f469679d4 "$judge" | tar -xf - -C "$out/repo"
cp "$out/repo/$judge/"*.lm2 "$k/tests/"
printf '%s\t%s\t%s\t0\tCollect turns\n' \
    each_over_turn each_over_turn.lm2 'EachOverTurn\run' \
    leap_over_run leap_over_run.lm2 'LeapOverRun\run' \
    idle_l11 idle_l11.lm2 'IdleLarge\run' > "$out/judge.tsv"
echo "Prepared $out/tree and $out/cases.tsv"
