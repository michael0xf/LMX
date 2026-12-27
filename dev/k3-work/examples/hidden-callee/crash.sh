#!/bin/sh
# The proof of hidden-callee (opus, 27 December): the 25 files of the library (crash/lh/lh.lm2, a snapshot) as the package `lh`, translated by a tool.
# usage, from the root of the repository:  sh dev/k3-work/examples/hidden-callee/crash.sh TOOL KERNEL-SOURCES      (the final tool of 227 and its sources)
# Without the mend the tool dies (exit 139); with it, it answers by words.
TOOL=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); K=$(cd "$2" && pwd)
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../../../.." && pwd); A=$(mktemp -d); mkdir -p "$A/w/product" "$A/K"; cp -R "$K/." "$A/K/"
printf 'Probe:\n    return: int\n    run:\n        return: 7\n' > "$A/K/programs/hidden_callee_plain.lm2"
cd "$REPO" || exit 2
# the preparation program is built by a tool: the same one, unless another is named
export LMX_PREPARE_TOOL="${LMX_PREPARE_TOOL:-$TOOL}"
LMX_CASE_WAY=short LMX_PACKAGES="$HERE/crash" LMX_CASE_PACKAGES=lh sh tools/lmx_dev/prepare_case.sh "$A/K" "$A/w/sources" "$A/K/programs/hidden_callee_plain.lm2" 'Probe\run' > "$A/w/prep" 2>&1 || { tail -3 "$A/w/prep"; rm -rf "$A"; exit 2; }
( cd "$A/w" && "$TOOL" "$A/w/sources/recipe.lm2" "$A/w/sources" "$A/w/sources/program.lm2" "$A/w/product" > out 2>&1 ); code=$?
echo "exit $code (139: the crash)"; grep -a -v '^ *$\|^every\|^the graph\|^the C\|^warning' "$A/w/out" | head -4
rm -rf "$A"
