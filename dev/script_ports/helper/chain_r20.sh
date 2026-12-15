#!/bin/bash
# chain r20: slot-wait -> build p05 -> build p09 -> matrix_p05 -> matrix_p09
# sources and scripts live in dev/script_ports/helper (author rule 28748238c);
# builds, logs and matrix outputs stay in build2/helper-ports-20261129
SRC=/c/Nyasha_Planet/LMX/dev/script_ports/helper
H=/c/Nyasha_Planet/LMX/build2/helper-ports-20261129
S=$H/../sonnet-ports-20261129
cd "$H" || exit 1

build () { # $1 = script path, $2 = log path
  local k out
  for k in $(seq 1 2400); do
    out=$(powershell -NoProfile -ExecutionPolicy Bypass -File "$1" 2>&1)
    if ! printf '%s' "$out" | grep -q 'Pipeline busy'; then
      printf '%s' "$out" > "$2"
      return 0
    fi
    sleep 2
  done
  printf '%s' "$out" > "$2"
  return 2
}

echo "=== chain start $(date) ==="
rm -rf p05-m20 p09-m20 p05/build-r20.log p09/build-r20.log

build "$SRC/p05/build_p05.ps1" p05/build-r20.log
b5=$?
echo "build_p05 rc=$b5"
if [ $b5 != 0 ]; then echo "CHAIN-ABORT build_p05"; tail -5 p05/build-r20.log; exit 1; fi
ls -l p05/build/register_operator_depth_examples.exe || { echo "CHAIN-ABORT no exe5"; exit 1; }

build "$SRC/p09/build_p09.ps1" p09/build-r20.log
b9=$?
echo "build_p09 rc=$b9"
if [ $b9 != 0 ]; then echo "CHAIN-ABORT build_p09"; tail -5 p09/build-r20.log; exit 1; fi
ls -l p09/build/register_expression_slices_examples.exe || { echo "CHAIN-ABORT no exe9"; exit 1; }

echo "=== matrix p05 $(date) ==="
python -I "$S/matrix_p05.py" p05-m20 p05/build/register_operator_depth_examples.exe "$S/p05-ref" > p05-m20.txt 2>&1
echo "matrix_p05 rc=$? tail:"
tail -4 p05-m20.txt

echo "=== matrix p09 $(date) ==="
python -I "$S/matrix_p09.py" p09-m20 p09/build/register_expression_slices_examples.exe "$S/p09-ref" > p09-m20.txt 2>&1
echo "matrix_p09 rc=$? tail:"
tail -4 p09-m20.txt

echo "ALL-DONE $(date)"
