# apply.sh KERNEL3FOLDER: examples' four parts of 229, in their order, over the commit of 228 (and under or over mac-opus's stack-229: they touch other places).
# depth-call (`.(d)F(…)`), lmx-operator (needs bare-local, in mac-opus's stack or in 228), canonical-names (over depth-call), library-path (section 71).
# Rows: ACCEPTANCE-ROWS-228.tsv (`depth_*`, `lmx_*`) and ACCEPTANCE-ROWS-229.tsv (`canonical_*`, `library_path_*`); their programs are copied into the folder's programs/
set -e
R=$(cd "$(dirname "$0")/../../../.." && pwd); K=$1; X=$R/dev/k3-work/examples
for p in depth-call lmx-operator canonical-names library-path; do python3 -I "$X/$p/apply.py" "$K/kernel" || { echo "STOP at $p"; exit 1; }; done
cp "$X"/rows-228/programs/depth_*.lm2 "$X"/rows-228/programs/lmx_*.lm2 "$X"/rows-229/programs/*.lm2 "$K/programs/"
echo "examples' parts lie"
