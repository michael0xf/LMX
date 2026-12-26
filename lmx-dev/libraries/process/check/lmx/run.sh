#!/bin/sh
# helper, 26 December 2026: the three checks of the process package's result Model, as three acceptance rows on a small tree of links (read only
# on the kernel and on the libraries): the same layout (status and code read back by the caller, expected 0), another layout (refused by words),
# and no result (refused by words). Output: /tmp/process-probe3.log and /tmp/k3-coder-process-probe3/.
set -u
R=/mnt/c/Nyasha_Planet/LMX
P=/mnt/c/Nyasha_Planet/LMX/lmx-dev/libraries/process/check/lmx
T=/tmp/process-tree3
rm -rf "$T" /tmp/k3-coder-process-probe3
mkdir -p "$T/lmx-dev/kernel-3/tests" "$T/tools" || exit 2
ln -s /tmp/k3-tree-opus-j220/lmx-dev/kernel-3/kernel "$T/lmx-dev/kernel-3/kernel" || exit 2
ln -s "$R/lmx-dev/libraries" "$T/lmx-dev/libraries" || exit 2
ln -s /tmp/k3-tree-opus-j220/third_party "$T/third_party" || exit 2
ln -s "$R/tools/lmx_dev" "$T/tools/lmx_dev" || exit 2
cp "$P/process_probe.lm2" "$P/process_probe_other.lm2" "$P/process_probe_no_result.lm2" "$T/lmx-dev/kernel-3/tests/" || exit 2
{
    printf 'process_same\tprocess_probe.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'process_other_layout\tprocess_probe_other.lm2\tProbe\\run\t0\tpackages: process;\n'
    printf 'process_no_result\tprocess_probe_no_result.lm2\tProbe\\run\t0\tpackages: process;\n'
} > "$T/probe3.tsv"
bash "$R/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-j220/generations/b/3/lmx /tmp/k3-coder-process-probe3 --jobs 3 --table "$T/probe3.tsv" process_same process_other_layout process_no_result > /tmp/process-probe3.log 2>&1
echo "acceptance exit $?"
cat /tmp/process-probe3.log | cut -c1-260 | tail -n 14
for c in process_same process_other_layout process_no_result; do
    for f in prepare.err tool.out tool.err compile.out run.out run.err; do
        if [ -s "/tmp/k3-coder-process-probe3/$c/$f" ]; then
            echo "--- $c $f"
            head -n 8 "/tmp/k3-coder-process-probe3/$c/$f" | cut -c1-240
        fi
    done
done
