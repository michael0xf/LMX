#!/bin/sh
# The kernel laid out by component (dev/k3-actors/fable/FILE-TO-COMPONENT-20261221.md, with the lead's decisions: memory in arena,
# platform in cdoor, clock in thread, sys in translator, graph_put and graph_tool in graph): from the flat folder, never a moved
# tree. The files still change every hour; the move itself is one commit of the lead at the end.
#   sh layout_src.sh <the flat lmx-dev/kernel-3> <the out folder, not there yet>
# The out folder: kernel/<component>/*.lm2, tool/ (recipe.lm2 and tool-program.lm2), tests/ (a copy). The tool and the reader of the
# recipe's fields are no component (CORE.md 0.3 gives them src/tool/): their files are joined before the root line into the
# program file (variant (a) of that page). The build is: <tool> <out>/tool/recipe.lm2 <out>/kernel <out>/tool/tool-program.lm2 <product>.
# Exit: 0 laid out; 1 the flat folder and the table do not agree (a file unlisted or a listed file missing: each said); 2 a wrong call.
set -u
FLAT=${1:-}
OUT=${2:-}
[ -d "$FLAT/kernel" ] && [ -f "$FLAT/tool-program.lm2" ] && [ -n "$OUT" ] || { echo "usage: sh layout_src.sh <the flat kernel-3> <the out folder>" >&2; exit 2; }
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT" >&2; exit 2; }

# the components in the order of the recipe line, each with its files
COMPONENTS="arena types records names parser graph expression binding translator interpreter l1 cdoor thread"
files_of() {
    case "$1" in
        arena) echo "arena checkpoint ownership tables memory" ;;
        types) echo "types common_table conversion_index conversion_table frame_types" ;;
        records) echo "records runtime_records record_words arrays array_commit array_snapshot" ;;
        names) echo "names" ;;
        parser) echo "reader scan text literal numbers square_parts source_document parser_service" ;;
        graph) echo "graph builder fold admission l1_graph printer writer graph_walk syntax_graph graph_put graph_tool address_table" ;;
        expression) echo "operations operand static" ;;
        binding) echo "modifiers" ;;
        interpreter) echo "interpreter interpreter_post door native_rows" ;;
        translator) echo "walk walk_text translator native_thunks unit unit_check unit_declarations unit_text calls lower_text target sys" ;;
        l1) echo "l1_cname l1_emit_decl l1_emit_expr l1_emit_fn l1_emit_header l1_emit_stmt l1_headers l1_path l1_platform l1_state l1_text l1_unit splice" ;;
        cdoor) echo "cdoor cdoor_records atomic_doors l1_receivers layout thread_tls callback platform" ;;
        thread) echo "message thread thread_mail post deliver exchange schedule turn executor executor_mail manager running_lane running_work service settle orphan child reparent process_deadline stub execution_roots retention collection graph_transfer clock" ;;
    esac
}
TOOL_FILES="recipe tool"

# the table against the folder: every file listed once, every listed file there
listed=$( { for c in $COMPONENTS; do files_of "$c"; done; echo "$TOOL_FILES"; } | tr ' ' '\n' | grep . | LC_ALL=C sort )
there=$(ls "$FLAT/kernel" | grep '\.lm2$' | sed 's/\.lm2$//' | LC_ALL=C sort)
bad=0
for f in $(printf '%s\n' "$listed" | uniq -d); do echo "listed twice: $f"; bad=1; done
for f in $there; do printf '%s\n' "$listed" | grep -qx "$f" || { echo "in the folder, in no component: $f.lm2"; bad=1; }; done
for f in $(printf '%s\n' "$listed" | uniq); do printf '%s\n' "$there" | grep -qx "$f" || { echo "listed, not in the folder: $f.lm2"; bad=1; }; done
[ "$bad" = 0 ] || exit 1

mkdir -p "$OUT/kernel" "$OUT/tool" || exit 2
for c in $COMPONENTS; do
    mkdir "$OUT/kernel/$c" || exit 2
    for f in $(files_of "$c"); do cp "$FLAT/kernel/$f.lm2" "$OUT/kernel/$c/" || exit 2; done
done
# the program file: the tool's own files before the root line, the recipe's reader first (the order the tool read them flat)
{
    for f in $TOOL_FILES; do cat "$FLAT/kernel/$f.lm2"; printf '\n'; done
    cat "$FLAT/tool-program.lm2"
} > "$OUT/tool/tool-program.lm2" || exit 2
sed "s/^\([[:space:]]*components:\).*/\1 $COMPONENTS/" "$FLAT/recipe.lm2" > "$OUT/tool/recipe.lm2" || exit 2
grep -q "components: $COMPONENTS" "$OUT/tool/recipe.lm2" || { echo "the recipe has no components line" >&2; exit 2; }
[ -d "$FLAT/tests" ] && { cp -r "$FLAT/tests" "$OUT/tests" || exit 2; }
echo "laid out: $(ls "$OUT"/kernel/*/*.lm2 | wc -l) files of the kernel in $(echo $COMPONENTS | wc -w) components, the tool in tool/; recipe: components: $COMPONENTS"
