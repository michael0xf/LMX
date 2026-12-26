#!/bin/sh
# helper, 26 December 2026: the two text forms on kernel 221 (its tool and tree): form 1 (sys.resize and @text[0]) and form 2 (Literal and made@),
# each with a NUL byte inside (n = 3) and empty (n = 0). Output: /tmp/texts-forms.log and /tmp/k3-coder-texts/.
set -u
R=/mnt/c/Nyasha_Planet/LMX
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad/texts
K=/tmp/k3-tree-opus-j221
T=/tmp/texts-forms-tree
rm -rf "$T" /tmp/k3-coder-texts
mkdir -p "$T/lmx-dev/kernel-3/tests" "$T/tools" || exit 2
ln -s "$K/lmx-dev/kernel-3/kernel" "$T/lmx-dev/kernel-3/kernel" || exit 2
ln -s "$R/lmx-dev/libraries" "$T/lmx-dev/libraries" || exit 2
ln -s "$K/third_party" "$T/third_party" || exit 2
ln -s "$R/tools/lmx_dev" "$T/tools/lmx_dev" || exit 2
cp "$S/form1_nul.lm2" "$S/form1_zero.lm2" "$S/form2_nul.lm2" "$S/form2_zero.lm2" "$T/lmx-dev/kernel-3/tests/" || exit 2
{
    printf 'form1_nul\tform1_nul.lm2\tProbe\\run\t0\tform 1, NUL inside\n'
    printf 'form1_zero\tform1_zero.lm2\tProbe\\run\t0\tform 1, empty\n'
    printf 'form2_nul\tform2_nul.lm2\tProbe\\run\t0\tform 2, NUL inside\n'
    printf 'form2_zero\tform2_zero.lm2\tProbe\\run\t0\tform 2, empty\n'
} > "$T/texts.tsv"
bash "$R/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-j221/generations/b/3/lmx /tmp/k3-coder-texts --jobs 2 --table "$T/texts.tsv" form1_nul form1_zero form2_nul form2_zero > /tmp/texts-forms.log 2>&1
echo "acceptance exit $?"
cut -c1-260 /tmp/texts-forms.log | tail -n 12
for c in form1_nul form1_zero form2_nul form2_zero; do
    for f in tool.out compile.out run.out run.err; do
        if [ -s "/tmp/k3-coder-texts/$c/$f" ]; then
            echo "--- $c $f"
            head -n 6 "/tmp/k3-coder-texts/$c/$f" | cut -c1-240
        fi
    done
done
