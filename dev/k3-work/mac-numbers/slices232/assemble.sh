# The joined tree of 232 that opus named, then (with SLICES) the slice parts of mac-numbers over it.
#   sh dev/k3-work/mac-numbers/slices232/assemble.sh TREE [SLICES...]        (from the root of the checkout; TREE must not exist, under build/<agent>/)
# Order (opus, 28 December): 231 frozen over 230 (opus/base231: both patches and the table), fifth apply_table and apply_names, sonnet apply_fillers,
# mac-sonnet address-hash, texts name-table slice3 and slice4, mac-haiku slice4-tests, mac wait-period, examples array-mend-231. Stops at the first part
# that does not lay.
set -e
ROOT=$PWD
W=$ROOT/dev/k3-work
mkdir "$1"
T=$(cd "$1" && pwd)
shift
git archive be5e0b91d lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev tests/parser third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
cd "$T"
git init -q .
git -c core.autocrlf=false apply --whitespace=nowarn "$W/opus/base231/kernel-231-over-230.patch"
git -c core.autocrlf=false apply --whitespace=nowarn "$W/opus/base231/tests-231-over-230.patch"
cp "$W/opus/base231/acceptance_cases-231.tsv" tools/lmx_dev/acceptance_cases.tsv
K=$T/lmx-dev/kernel-3/kernel
python3 -B "$W/fifth/name-table/apply_table.py" "$K"
python3 -B "$W/fifth/name-table/apply_names.py" "$K"
python3 -B "$W/sonnet/apply_fillers.py" "$T"
python3 -B "$W/mac-sonnet/address-hash/apply.py" "$T/lmx-dev/kernel-3"
python3 -B "$W/texts/name-table/slice3/apply.py" "$K"
python3 -B "$W/texts/name-table/slice4/apply.py" "$K"
python3 -B "$W/mac-haiku/slice4-tests/apply.py" "$T/lmx-dev/kernel-3"
python3 -B "$W/mac/wait-period/apply.py" "$K"
python3 -B "$W/examples/array-mend-231/apply.py" "$K"
for p in "$@"; do python3 -B "$W/mac-numbers/$p/apply.py" "$T"; done
echo "ASSEMBLED $T"
