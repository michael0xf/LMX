#!/bin/sh
# check_gz.sh VARIANT (run from the checkout root). Rebuilds the tracked .gz files of docs/core_catalog at e1ab3493a9 in a copy of
# its own (build/mac-haiku/gz-run/VARIANT, removed by window.py --drop) and compares them with the tracked files, which are the
# pristine reference build/mac-haiku/gz-rebuild (never run in). VARIANT:
#   catalog-keep  build_c_catalog.py --regenerate-projections, the old catalog_index.json.gz present
#   catalog-nold  the same, the old catalog_index.json.gz removed from the copy first
#   reading-keep  build_reading_pages.py --capture-context, the old reference_context.json.gz present
#   reading-nold  the same, the old file removed first
#   help-keep     build_adapter_drafts.py --generate, the old bindings/index.json.gz and both help files present
#   help-nold     the same, the three old files removed first
# The copy holds docs/, html/, third_party/ and tools/ (the writers import tools.astra_mcp from the repository root: PYTHONPATH).
# The help chain reads git history at its source_revision through GIT_DIR=build/mac-haiku/gz-pins.git (alternates to the checkout).
# A file counts as written only if it is newer than a stamp made just before the writer runs; a failed writer is not compared.
# Output: build/mac-haiku/gz-results/VARIANT.txt and VARIANT.log. Exit: 0 all written and equal, 1 some differ or not written, 2 writer failed.
set -u
REV=e1ab3493a9
R=$(pwd)
REF=$R/build/mac-haiku/gz-rebuild
PINS=$R/build/mac-haiku/gz-pins.git
RES=$R/build/mac-haiku/gz-results
v=${1:-}
case $v in
    catalog-keep|catalog-nold|reading-keep|reading-nold|help-keep|help-nold) ;;
    *) echo "no such variant: $v"; exit 2 ;;
esac
W=$R/build/mac-haiku/gz-run/$v
mkdir -p "$R/build/mac-haiku/gz-run" "$RES" || exit 2
[ ! -e "$W" ] || { echo "exists: $W"; exit 2; }
[ -d "$REF/docs/core_catalog" ] || { echo "no reference copy at $REF"; exit 2; }
if [ ! -e "$PINS/HEAD" ]; then
    git init -q --bare "$PINS" || exit 2
    (cd "$R" && cd "$(git rev-parse --git-common-dir)/objects" && pwd) > "$PINS/objects/info/alternates" || exit 2
    git --git-dir="$PINS" update-ref HEAD "$REV" || exit 2
fi
mkdir -p "$W" && git archive "$REV" -- docs html third_party tools | tar -x -C "$W" || exit 2
T=$W/docs/core_catalog
case $v in
    catalog-*) TARGETS="docs/core_catalog/catalog_index.json.gz" ;;
    reading-*) TARGETS="docs/core_catalog/reading/reference_context.json.gz" ;;
    help-*)    TARGETS="docs/core_catalog/bindings/index.json.gz docs/core_catalog/bindings/help/index.json.gz docs/core_catalog/bindings/help/implementations.json.gz" ;;
esac
OLD=present
case $v in
    *-nold) OLD=removed; for t in $TARGETS; do rm -f "$W/$t" || exit 2; done ;;
esac
LOG=$RES/$v.log
: > "$RES/$v.stamp" || exit 2
sleep 1
START=$(date +%s)
case $v in
    catalog-*) PYTHONPATH=$W python3 -B "$T/tools/build_c_catalog.py" --catalog-root "$T" --regenerate-projections > "$LOG" 2>&1 ;;
    reading-*) PYTHONPATH=$W python3 -B "$T/tools/build_reading_pages.py" --root "$W" --capture-context > "$LOG" 2>&1 ;;
    help-*)    GIT_DIR=$PINS PYTHONPATH=$W python3 -B "$T/tools/build_adapter_drafts.py" --catalog-root "$T" --project "$W" --generate > "$LOG" 2>&1 ;;
esac
WRITER=$?
SECS=$(( $(date +%s) - START ))
ANY=0
{
    echo "variant $v at $REV: writer exit $WRITER in $SECS s; old files $OLD"
    if [ "$WRITER" -ne 0 ]; then
        echo "writer failed: nothing is compared (its output is in $v.log)"
        ANY=2
    else
        for t in $TARGETS; do
            if [ -z "$(find "$W/$t" -newer "$RES/$v.stamp" 2>/dev/null)" ]; then
                echo "$t: NOT WRITTEN by the writer"; ANY=1; continue
            fi
            cp "$W/$t" "$RES/$v.$(echo "$t" | sed 's#/#_#g')" || ANY=1
            if cmp -s "$W/$t" "$REF/$t"; then echo "$t: written, bytes equal"; continue; fi
            gzip -dc "$W/$t" > "$RES/$v.new.txt" 2>/dev/null
            gzip -dc "$REF/$t" > "$RES/$v.ref.txt" 2>/dev/null
            if cmp -s "$RES/$v.new.txt" "$RES/$v.ref.txt"; then
                echo "$t: written, bytes DIFFER, decompressed content equal"
            else
                echo "$t: written, DIFFERS in content"; ANY=1
            fi
            rm -f "$RES/$v.new.txt" "$RES/$v.ref.txt"
        done
    fi
} > "$RES/$v.txt"
cat "$RES/$v.txt"
exit "$ANY"
