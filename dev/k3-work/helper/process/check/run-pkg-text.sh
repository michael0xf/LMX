#!/bin/sh
# helper, 26 December 2026: the package's texts (form 1) on coder's tool, read only; the package is dev/k3-work/helper/process (through a
# libraries folder of the probe tree). Rows: nul inside (9 bytes), empty output, both streams apart (4 and 6), 5 MB, same layout, not started
# (the reason text). Each row reads the text back with its length. Output: /tmp/pkg-text.log and /tmp/k3-coder-pkg-text/.
set -u
R=/mnt/c/Nyasha_Planet/LMX
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad/texts/pkg
E=/tmp/k3-coder-ew
TOOL=$E/gens/b/3/lmx
T=/tmp/pkg-text-tree
rm -rf "$T" /tmp/k3-coder-pkg-text
mkdir -p "$T/lmx-dev/kernel-3/tests" "$T/lmx-dev/libraries" "$T/tools" || exit 2
[ -x "$TOOL" ] || { echo "no tool at $TOOL"; exit 3; }
ln -s "$E/tree/lmx-dev/kernel-3/kernel" "$T/lmx-dev/kernel-3/kernel" || exit 2
ln -s "$R/dev/k3-work/helper/process" "$T/lmx-dev/libraries/process" || exit 2
ln -s "$E/tree/third_party" "$T/third_party" || exit 2
ln -s "$R/tools/lmx_dev" "$T/tools/lmx_dev" || exit 2
cp "$S/pkg_nul.lm2" "$S/pkg_empty.lm2" "$S/pkg_both.lm2" "$S/pkg_5mb.lm2" "$S/pkg_same.lm2" "$S/pkg_notstarted.lm2" "$T/lmx-dev/kernel-3/tests/" || exit 2
{
    printf 'pkg_nul\tpkg_nul.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'pkg_empty\tpkg_empty.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'pkg_both\tpkg_both.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'pkg_5mb\tpkg_5mb.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'pkg_same\tpkg_same.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'pkg_notstarted\tpkg_notstarted.lm2\tProbe\\run\t0\tpackages: process;\n'
} > "$T/pkg-text.tsv"
echo "tool sha256 $(sha256sum "$TOOL" | cut -c1-64)"
bash "$R/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" /tmp/k3-coder-pkg-text --jobs 2 --table "$T/pkg-text.tsv" pkg_nul pkg_empty pkg_both pkg_5mb pkg_same pkg_notstarted > /tmp/pkg-text.log 2>&1
echo "acceptance exit $?"
cut -c1-260 /tmp/pkg-text.log | tail -n 14
for c in pkg_nul pkg_empty pkg_both pkg_5mb pkg_same pkg_notstarted; do
    for f in tool.out compile.out run.out run.err; do
        if [ -s "/tmp/k3-coder-pkg-text/$c/$f" ]; then
            echo "--- $c $f"
            head -n 6 "/tmp/k3-coder-pkg-text/$c/$f" | cut -c1-240
        fi
    done
done
