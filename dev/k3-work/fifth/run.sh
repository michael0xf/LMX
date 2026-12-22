#!/bin/sh
# Fifth: the native checks of one tree, run inside WSL Ubuntu by the kernel's own tool (no bootstrap; TinyCC only; runs under /tmp).
# usage: sh run.sh <out under /tmp/k3-fifth-*> <case> [<case> ...]
#   a case: reader | printer | lines | walk | probe:<list of sources to dump> | each:<file, one source a line>; paths relative to the tree
# The tree is `git archive <BASE> lmx-dev tests tools` plus the files of this folder (kernel-3/...; probe/* into kernel-3/tests); an out
# folder that ends in -bare holds BASE alone. The cases are translated by tools/lmx_dev/acceptance_by_tool_wsl.sh of the tree with a table
# of their own, one at a time, and the output of each native is $OUT/acc/<case>/run.out.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
ME="$REPO/dev/k3-work/fifth"
OUT="$1"; shift
case "$OUT" in /tmp/k3-fifth-*) ;; *) echo "the out folder is to stand under /tmp/k3-fifth-*: $OUT" >&2; exit 2 ;; esac
BASE=$(head -n 1 "$ME/BASE" | tr -d '\r ')
rm -rf "$OUT"
mkdir -p "$OUT/tree" || exit 2
git -C "$REPO" archive "$BASE" lmx-dev tests tools | tar -x -C "$OUT/tree" || exit 2
T="$OUT/tree"
case "$OUT" in *-bare) ;; *) [ -d "$ME/kernel-3" ] && cp -r "$ME/kernel-3/." "$T/lmx-dev/kernel-3/" ;; esac
[ -d "$ME/probe" ] && cp "$ME/probe/"* "$T/lmx-dev/kernel-3/tests/"
# the fixtures that are being changed (outside this folder) go into the tree too
case "$OUT" in *-bare) ;; *) cp -r "$REPO/tests/parser/current/." "$T/tests/parser/current/" ;; esac

TABLE="$OUT/cases.tsv"
: > "$TABLE"
NAMES=""
for c in "$@"; do
    case "$c" in
        probe:*) export LMX_PROBE_SOURCE="${c#probe:}"; c=probe ;;
        each:*) export LMX_PROBE_SOURCES="${c#each:}"; c=each ;;
    esac
    case "$c" in
        reader) printf 'reader\treader_check.lm2\tReaderCheck\\run\t0\n' >> "$TABLE" ;;
        printer) printf 'printer\tprinter.lm2\tPrinterCheck\\run\t0\n' >> "$TABLE" ;;
        lines) printf 'lines\tkernel_lines_check.lm2\tKernelLinesCheck\\run\t0\n' >> "$TABLE" ;;
        walk) printf 'walk\twalk_check.lm2\tWalkCheck\\run\t5\n' >> "$TABLE" ;;
        set) printf 'set\tparser_set.lm2\tParserSetCheck\\run\t0\n' >> "$TABLE" ;;
        probe) printf 'probe\tfifth_probe.lm2\tFifthProbe\\run\t0\n' >> "$TABLE" ;;
        each) printf 'each\treader_probe.lm2\tReaderProbe\\run\t0\n' >> "$TABLE" ;;
        *) echo "no case $c" >&2; exit 2 ;;
    esac
    NAMES="$NAMES $c"
done
rm -rf "/tmp/k3-coder-fifth-acc-$(basename "$OUT")"
ACC="/tmp/k3-coder-fifth-acc-$(basename "$OUT")"
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /home/mtk/k3-tool/lmx "$ACC" --jobs 1 --table "$TABLE" $NAMES 2>&1 | cut -c1-200
mv "$ACC" "$OUT/acc"
echo DONE
