#!/bin/sh
# Prints the cells of a small LMX text by both routes (the cells mode of tests/l1_two_routes.lm2, LMX_L1_ROUTE=3). The binary is built once
# by the gate of that test into /tmp/l1_cells of the VM (thread_gate.py with --case … --env LMX_L1_ROUTE=3; /tmp is cleared when the VM
# restarts: build it again there). By the one Reader a text it refuses prints «no graph»; by the parser service its cells.
# Usage: sh cells_dump.sh <text in the VM> <root folder>
set -u
cp "$1" "$2/cells_input.txt"
cd "$2" || exit 2
LMX_KERNEL_TEST_ROOT="$2" LMX_L1_TEXT="cells_input.txt" LMX_L1_ROUTE=3 timeout 120 /tmp/l1_cells/l1_two_routes_cells.bin 2>&1 | cut -c1-150
