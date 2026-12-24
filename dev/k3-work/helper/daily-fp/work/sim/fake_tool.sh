#!/bin/sh
# stand-in for the translator (sim only): <writer> <recipe> <kernel> <tool-program> <out folder>. Writer 0 is the flat tool
# (writes the layout's product 1), writer 1 is product 1's binary (writes product 2), writer 2 is product 2's binary (writes product 3).
# The C written is a copy of the daily's own product, so the comparisons of the mended section are real.
id=$1; shift
out=$4
case "$id" in
    0) src=$E/laid1/lmx.c ;;
    1) src=$E/laid2/lmx.c ;;
    2) if [ "$SCEN" = red ]; then src=$S/red-lmx.c; else src=$E/laid2/lmx.c; fi ;;
    *) echo "fake_tool: writer $id unknown" >&2; exit 1 ;;
esac
mkdir -p "$out" && cp "$src" "$out/lmx.c" && cp "$E/laid2/lmx.build" "$out/lmx.build" && cp "$F/harness/laid2/lmx.lmx" "$out/lmx.lmx" || exit 1
echo "fake_tool: writer $id wrote $out from $src"
