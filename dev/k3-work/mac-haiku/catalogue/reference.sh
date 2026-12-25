#!/bin/sh
# dev/k3-work/mac-haiku/catalogue/reference.sh (mac-haiku, 25 December 2026): the reference catalogue of one target, as ONE command.
# Each target's entry produces that target's lmx.rows (beside the product: OUT/product/lmx.rows) and build.sqlite (OUT/build.sqlite):
#   program  python3 program_reference.py: the case's sources, the tool with the recipe line `catalogue: "lmx.rows"`, then catalogue.py's
#            build_application (the normal catalogue of the program, all tables).
#   server   docs/runtime_server/native/build.sh: the author's server built with that tool, its lmx.rows, and its build.sqlite written by
#            commander_rows.py (the PUBLIC projection: roots only, no diag and no kernel_call rows). Nothing of the server is changed.
# TOOL is the folder of a tool built from a commit (lmx and sources/): build/mac-haiku/tool-cat204/b. OUT is a new folder, not there yet.
# Run from the root of the checkout, through the window (one heavy job at a time):
#   python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 15 --mib 300 "mac-haiku: catalogue reference program" -- \
#       sh dev/k3-work/mac-haiku/catalogue/reference.sh program build/mac-haiku/tool-cat204/b build/mac-haiku/catalogue/reference/program
set -u
[ $# = 3 ] || { echo "usage: reference.sh program|server TOOL OUT" >&2; exit 2; }
[ -f tools/lmx_dev/catalogue.py ] || { echo "run it from the root of the checkout" >&2; exit 2; }
case $1 in
    program) exec python3 -B dev/k3-work/mac-haiku/catalogue/program_reference.py "$2" "$3" ;;
    server) CC=${CC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}; export CC   # build.sh compiles with $CC (tcc, not on the PATH of this Mac)
            sh docs/runtime_server/native/build.sh "$2" "$3" || exit $?
            # the FULL database (mac-opus, CATALOGUE.md section 5): kept in OUT/full/full.sqlite; build.sqlite stays the public projection
            python3 -B dev/k3-work/mac-haiku/catalogue/full_reference.py "$3" "$3/full" ;;
    *) echo "no target $1: program or server" >&2; exit 2 ;;
esac
