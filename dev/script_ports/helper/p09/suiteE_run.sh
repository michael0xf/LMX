#!/bin/sh
# Suite E: argparse token forms; exit codes and stdout parity.
S=/c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteE
rm -rf "$S"
mkdir -p "$S"
run_pair() {
    label="$1"; shift
    cd /c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteC/P/docs
    python -X utf8 -B spec/tools/register_expression_slices_examples.py "$@" > "$S/${label}_P_out.txt" 2> "$S/${label}_P_err.txt"
    pe=$?
    cd /c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteC/M/docs
    ./spec/tools/register_expression_slices_examples.exe "$@" > "$S/${label}_M_out.txt" 2> "$S/${label}_M_err.txt"
    me=$?
    echo "== $label args=($*) P_EXIT=$pe M_EXIT=$me"
    if cmp -s "$S/${label}_P_out.txt" "$S/${label}_M_out.txt"; then echo "   stdout EQUAL"; else echo "   stdout DIFF:"; diff "$S/${label}_P_out.txt" "$S/${label}_M_out.txt" | head -6; fi
    echo "   P stderr bytes: $(wc -c < "$S/${label}_P_err.txt")  M stderr bytes: $(wc -c < "$S/${label}_M_err.txt")"
}
run_pair help_h -h
run_pair help_long --help
run_pair check_eq --check=1
run_pair bogus --bogus
run_pair positional foo
run_pair negative -5
run_pair abbrev --che
run_pair err_then_h --bogus -h
run_pair h_then_err -h --bogus
run_pair check_twice --check --check
# help body equality beyond the usage line (program names itself in line 1)
echo "== help body comparison (skip line 1)"
for f in help_h help_long; do
    tail -n +2 "$S/${f}_P_out.txt" > "$S/${f}_P_body.txt"
    tail -n +2 "$S/${f}_M_out.txt" > "$S/${f}_M_body.txt"
    cmp -s "$S/${f}_P_body.txt" "$S/${f}_M_body.txt" && echo "   $f body EQUAL" || { echo "   $f body DIFF:"; diff "$S/${f}_P_body.txt" "$S/${f}_M_body.txt"; }
done
