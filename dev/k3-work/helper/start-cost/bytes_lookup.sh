#!/bin/sh
# bytes_lookup.sh (helper, 29 December 2026; opus's step 0, sonnet's question): build the 233 tool (fifth's b/3: lmx.c) with -g -O0 in a scratch folder of its own,
# then look up the symbol and the parameter names of the continued append of the builder (Builder\arena_root_bytes_count_refusal\continued). Read only apart from
# /tmp/k3-helper-bytes. Output: the symbol lines and the parameter names.
set -u
B=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-bytes
rm -rf "$W"
mkdir -p "$W/tool" || exit 2
ln -f "$B/lmx.c" "$W/tool/lmx.c" && ln -f "$B/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
cd "$W/tool" || exit 2
gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
echo "== symbols of the continued append:"
gdb -batch -ex "info functions bytes_count_refusal" ./lmx 2>&1 | grep -a "continued\|bytes_count_refusal_" | head -n 12 | cut -c1-220
