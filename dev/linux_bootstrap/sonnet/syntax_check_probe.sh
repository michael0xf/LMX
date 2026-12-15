#!/bin/bash
# sonnet, 4 Dec 2026: syntax-check a C file that the Windows chain translated for the POSIX target, with the Linux gcc.
#   bash syntax_check_probe.sh DRIVER_C HEADERS_DIR [OUT_OBJ]
set -u
F="-pipe -std=c99 -O0 -w -DLMX_OBSERVE_WALK=0 -D_POSIX_C_SOURCE=200809L -D_DEFAULT_SOURCE -pthread --param ggc-min-heapsize=16384 --param ggc-min-expand=20"
if [[ -n ${3:-} ]]; then gcc $F -I "$2" -c "$1" -o "$3" 2> /tmp/probe_cc.err; else gcc $F -fsyntax-only -I "$2" "$1" 2> /tmp/probe_cc.err; fi
rc=$?
echo "rc=$rc errors=$(grep -c ' error' /tmp/probe_cc.err)"
grep ' error' /tmp/probe_cc.err | head -12 | cut -c1-220
