#!/bin/sh
# Probe the reference's argparse behavior token by token.
D=/c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteC/P/docs
probe() {
    label="$1"; shift
    cd "$D"
    python -X utf8 -B spec/tools/register_expression_slices_examples.py "$@" > "/tmp/pe_$label.out" 2> "/tmp/pe_$label.err"
    code=$?
    echo "== $label exit=$code stdout_bytes=$(wc -c < "/tmp/pe_$label.out")"
    head -c 400 "/tmp/pe_$label.err" | sed 's/^/   ERR| /'
    head -2 "/tmp/pe_$label.out" | sed 's/^/   OUT| /'
}
probe c --c
probe h --h
probe checkq --checkq
probe checks --checks
probe cheq --cheq
probe hx -hx
probe hh -hh
probe helpdash -help
probe h_eq -h=x
probe h_dash -h-x
probe che_eq --che=1
probe dashdash_eq --=x
probe dd_check -- --check
probe neg5 -5
probe hx_space -h x
