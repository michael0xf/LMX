# Single texts through the counting tool (LMX_COUNT_TOOL, or build/mac-numbers/axc, built by axcount/build.sh), one after another; nothing is compiled or run.
#   sh dev/k3-work/mac-numbers/axcount/texts.sh OUTDIR LIST          (from the root of the checkout, through window.py --jobs 1; OUTDIR under build/<agent>/, must not exist)
# LIST: one text a line, `path<TAB>entry`; the entry is empty or `-` where the file has its own root code. Paths from the root of the checkout.
# The counting lines go to OUTDIR/texts.log; the folder in a line is OUTDIR/<number>, OUTDIR/numbers.tsv says which text it is.
# Prints one line a text: translated, or why not. A text that is not translated stays for the search of texts.
set -u
[ -f "${2:-}" ] || { sed -n 2,6p "$0"; exit 2; }
ROOT=$PWD
A=${LMX_COUNT_TOOL:-$ROOT/build/mac-numbers/axc}
TOOL=$A/gen/3/lmx
[ -x "$TOOL" ] || { echo "no counting tool: build.sh first"; exit 2; }
mkdir "$1" || exit 2
D=$(cd "$1" && pwd)
export LMX_PACKAGES=$A/tree/lmx-dev/libraries LMX_AXES_LOG=$D/texts.log LMX_PREPARE_TOOL=$TOOL LMX_DEV_TOOLS=$ROOT/tools/lmx_dev LMX_CASE_WAY=short
n=0
while IFS="$(printf '\t')" read -r file entry || [ -n "$file" ]; do
    case $file in ''|'#'*) continue ;; esac
    n=$((n + 1))
    W=$D/$n
    mkdir -p "$W/product"
    printf '%s\t%s\n' "$n" "$file" >> "$D/numbers.tsv"
    if ! sh tools/lmx_dev/prepare_case.sh "$A/gen/sources" "$W/sources" "$file" "${entry:--}" > "$W/prep.out" 2>&1 < /dev/null; then
        printf '%s\t%s\tnot prepared: %s\n' "$n" "$file" "$(grep -v '^$' "$W/prep.out" | tail -1 | cut -c1-160)"
        continue
    fi
    if (cd "$W" && "$TOOL" sources/recipe.lm2 sources sources/program.lm2 product > tool.out 2> tool.err < /dev/null); then
        printf '%s\t%s\ttranslated\n' "$n" "$file"
    else
        printf '%s\t%s\trefused: %s\n' "$n" "$file" "$(grep -v 'bytes taken\|is walked\|another kernel\|kernel of the graph\|^warning' "$W/tool.out" | head -2 | tr '\n' ' ' | cut -c1-160)"
    fi
done < "$2"
echo "texts: $n; counting lines: AXES $([ -f "$D/texts.log" ] && grep -c ^AXES "$D/texts.log" || echo 0), NAMES $([ -f "$D/texts.log" ] && grep -c ^NAMES "$D/texts.log" || echo 0)"
