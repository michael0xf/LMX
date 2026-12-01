#!/bin/sh
# Suite B: spoil and missing-file refusals, --check on both sides.
S=/c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteB
rm -rf "$S"
mkdir -p "$S"
cp -r /c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteC/P "$S/BP"
cp -r /c/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/suiteC/M "$S/BM"
# scenario 1: append one byte to the validation json in both trees
echo -n "x" >> "$S/BP/docs/spec/validation/expression_slices_examples_20261127.json"
echo -n "x" >> "$S/BM/docs/spec/validation/expression_slices_examples_20261127.json"
cd "$S/BP/docs"
python -X utf8 -B spec/tools/register_expression_slices_examples.py --check > "$S/BP_s1.txt" 2>"$S/BP_s1.err"
echo "BP_S1_EXIT=$?"
cd "$S/BM/docs"
./spec/tools/register_expression_slices_examples.exe --check > "$S/BM_s1.txt" 2>"$S/BM_s1.err"
echo "BM_S1_EXIT=$?"
cmp "$S/BP_s1.txt" "$S/BM_s1.txt" && echo S1-STDOUT-EQUAL
echo "--- s1 stdout:"; cat "$S/BM_s1.txt"
echo "--- s1 BP stderr:"; cat "$S/BP_s1.err"
echo "--- s1 BM stderr:"; cat "$S/BM_s1.err"
# scenario 2: delete index.tsv in both trees
rm "$S/BP/docs/spec/examples/expression_slices/doc_examples/index.tsv"
rm "$S/BM/docs/spec/examples/expression_slices/doc_examples/index.tsv"
cd "$S/BP/docs"
python -X utf8 -B spec/tools/register_expression_slices_examples.py --check > "$S/BP_s2.txt" 2>"$S/BP_s2.err"
echo "BP_S2_EXIT=$?"
cd "$S/BM/docs"
./spec/tools/register_expression_slices_examples.exe --check > "$S/BM_s2.txt" 2>"$S/BM_s2.err"
echo "BM_S2_EXIT=$?"
cmp "$S/BP_s2.txt" "$S/BM_s2.txt" && echo S2-STDOUT-EQUAL
echo "--- s2 stdout:"; cat "$S/BM_s2.txt"
# scenario 3: CRLF-only change is NOT a difference for either side
printf 'x\r\n' >> "$S/BP/docs/spec/examples/expression_slices/doc_examples/src/expression_slices__006_group_rotation.lm3"
printf 'x\r\n' >> "$S/BM/docs/spec/examples/expression_slices/doc_examples/src/expression_slices__006_group_rotation.lm3"
cd "$S/BP/docs"
python -X utf8 -B spec/tools/register_expression_slices_examples.py --check > "$S/BP_s3.txt" 2>"$S/BP_s3.err"
echo "BP_S3_EXIT=$?"
cd "$S/BM/docs"
./spec/tools/register_expression_slices_examples.exe --check > "$S/BM_s3.txt" 2>"$S/BM_s3.err"
echo "BM_S3_EXIT=$?"
echo "--- s3 BP stdout:"; cat "$S/BP_s3.txt"
echo "--- s3 BM stdout:"; cat "$S/BM_s3.txt"
