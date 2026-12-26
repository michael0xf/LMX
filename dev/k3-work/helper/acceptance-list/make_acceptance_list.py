#!/usr/bin/env python3
"""make_acceptance_list.py (helper, 26 December 2026): the list road of the acceptance, LMX_CASE_START=list (opus, 26 December).

usage: python3 make_acceptance_list.py BASE.sh OUT.sh

BASE.sh is tools/lmx_dev/acceptance_by_tool_wsl.sh as it stands on origin main. OUT.sh is the same script with the list road added:
  1. every case is prepared first, one by one (one.sh with the mode `prepare`: its sources, recipe and program, and a line for the list);
  2. ONE start of the tool translates every prepared case: the list road, with the seconds of a case (900) and JOBS places;
  3. as each case's line appears in road.stream, its build and its run go on (one.sh with the exit of that line), JOBS at once;
  4. a case the list road never gave a line for is told as a red.
With LMX_CASE_START unset or single, the script is the same as BASE.sh (the one-by-one road). Every anchor must be found exactly once,
or nothing is written.
"""
import sys

BASE, OUT = sys.argv[1], sys.argv[2]
text = open(BASE, encoding="utf-8").read()


def once(old, new):
    global text
    count = text.count(old)
    assert count == 1, ("anchor found %d times" % count, old[:90])
    text = text.replace(old, new)


# 1. the header: the list road, in the same words as the rest of the header
once('[ -n "${BASH_VERSION:-}" ] || exec bash "$0" "$@"\n',
     '# LIST ROAD (LMX_CASE_START=list, 26 December 2026, Opus): every case is prepared first; then ONE start of the tool translates them all with\n'
     '# JOBS places (its launch values: the list of the prepared cases, the seconds of a case, the places); the build and the run of each case go on\n'
     '# as its line appears in road.stream (`case NAME exit N S.HH`). The exit of the line is the translation exit that the one-by-one road gives.\n'
     '[ -n "${BASH_VERSION:-}" ] || exec bash "$0" "$@"\n')

# 2. one.sh: the mode, the preparation only, and the translation given by the list
once('prep "$SOURCES" "$folder/sources" "$SOURCES/tests/$file" "$entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }\n',
     '# the mode: empty (the one-by-one road), `prepare` (the list road prepares the case and stops), or the exit of the list road\'s line for the case\n'
     'mode="${6:-}"\n'
     'if [ -z "$mode" ] || [ "$mode" = prepare ]; then\n'
     '    prep "$SOURCES" "$folder/sources" "$SOURCES/tests/$file" "$entry" 2> "$folder/prepare.err" || { not_prepared; exit 0; }\n'
     'fi\n'
     'if [ "$mode" = prepare ]; then\n'
     '    printf \'%s\\t%s\\t%s\\t%s\\t%s\\n\' "$name" "$folder/sources/recipe.lm2" "$folder/sources" "$folder/sources/program.lm2" "$folder/product" > "$folder/road.line"\n'
     '    exit 0\n'
     'fi\n')

translate_old = ('if [ "$ENVLAUNCH" = 1 ]; then\n'
                 '    ( cd "$folder" && ulimit -v $((1212 * 1024)) && LMX_TOOL_RECIPE')
assert text.count(translate_old) == 1, "translation block start not unique"
start = text.index(translate_old)
end_marker = "told=$?\n"
end = text.index(end_marker, start) + len(end_marker)
block = text[start:end]
wrapped = ('if [ -n "$mode" ]; then\n'
           '    # the list road translated this case in its one start: the exit is the line\'s, the words are the case\'s own (both streams together)\n'
           '    : > "$folder/tool.out"\n'
           '    cp "$folder/$name.words" "$folder/tool.err" 2> /dev/null || : > "$folder/tool.err"\n'
           '    told=$mode\n'
           'else\n'
           + block
           + "fi\n")
text = text[:start] + wrapped + text[end:]

# 3. the main loop: the list road in its three phases; the one-by-one road stays as it was
loop_start_marker = 'while IFS= read -r row; do\n    row=${row%"$CR"}\n    [ -n "$row" ] || continue\n    if fault=$(row_fault "$row"); then'
assert text.count(loop_start_marker) == 1, "main loop start not unique"
loop_end_marker = 'done < "$LIST"\nwait\n'
assert text.count(loop_end_marker) == 1, "main loop end not unique"
ls = text.index(loop_start_marker)
le = text.index(loop_end_marker) + len(loop_end_marker)
old_loop = text[ls:le]
# not indented: the heredoc terminators (ROW) must stay at the start of their lines
indented = old_loop
list_road = r'''if [ "${LMX_CASE_START:-single}" = list ]; then
    ROADLIST="$OUT/road.list"
    : > "$ROADLIST"
    # phase 1: every case is prepared, one by one; a case that is wrong, not prepared or n/a is told here and joins no list
    while IFS= read -r row; do
        row=${row%"$CR"}
        [ -n "$row" ] || continue
        if fault=$(row_fault "$row"); then
            bad=$(printf '%s\n' "$row" | cut -f1 | tr -cd 'A-Za-z0-9_.-')
            mkdir -p "$OUT/${bad:-unnamed_row}"
            printf '%s\tFAIL the row is wrong: %s\n' "${bad:-unnamed_row}" "$fault" > "$OUT/${bad:-unnamed_row}/result.tsv"
            continue
        fi
        IFS="$TAB" read -r name file entry expected note <<ROW
$row
ROW
        expected=$(printf '%s' "$expected" | tr -d '\r')
        entry=$(printf '%s' "$entry" | tr -d '\r')
        mkdir -p "$OUT/$name"
        rm -f "$OUT/$name/road.line"
        "$OUT/one.sh" "$name" "$file" "$entry" "$expected" "$note" prepare
        [ -f "$OUT/$name/road.line" ] && cat "$OUT/$name/road.line" >> "$ROADLIST"
    done < "$LIST"
    # phase 2: ONE start of the tool translates the prepared cases: the list, the seconds of a case, the places (JOBS)
    ( cd "$OUT" && ulimit -v $((1212 * 1024)) && exec "$TOOL" "$ROADLIST" 900 "$JOBS" > "$OUT/road.stream" 2> "$OUT/road.err" ) &
    ROADPID=$!
    # phase 3: as each case's line appears, its build and its run go on, JOBS at once (the list road's own children are not counted)
    seen=0
    take_new() {
        n=$(grep -c '^case ' "$OUT/road.stream" 2> /dev/null)
        n=${n:-0}
        while [ "$seen" -lt "$n" ]; do
            seen=$((seen + 1))
            cline=$(grep '^case ' "$OUT/road.stream" | sed -n "${seen}p")
            cname=$(printf '%s\n' "$cline" | awk '{ print $2 }')
            ccode=$(printf '%s\n' "$cline" | awk '{ print $4 }')
            crow=$(tr -d '\r' < "$LIST" | awk -F'\t' -v n="$cname" '$1 == n { print; exit }')
            [ -n "$crow" ] || continue
            IFS="$TAB" read -r name file entry expected note <<ROW
$crow
ROW
            while [ "$(jobs -rp | grep -v -x "$ROADPID" | wc -l)" -ge "$JOBS" ] || { [ "$(jobs -rp | grep -v -x "$ROADPID" | wc -l)" -gt 0 ] && [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt 1200 ]; }; do sleep 0.3; done
            "$OUT/one.sh" "$name" "$file" "$entry" "$expected" "$note" "$ccode" &
        done
    }
    while :; do
        take_new
        if ! jobs -rp | grep -q -x "$ROADPID"; then
            take_new
            break
        fi
        sleep 0.5
    done
    wait "$ROADPID"
    roadrc=$?
    # a case the list road never gave a line for is told as a red, with the exit of the start
    while IFS= read -r roadline; do
        rname=$(printf '%s' "$roadline" | cut -f1)
        grep -q "^case $rname " "$OUT/road.stream" 2> /dev/null || printf '%s\tFAIL the list road gave no line for it (the start exited %s)\n' "$rname" "$roadrc" > "$OUT/$rname/result.tsv"
    done < "$ROADLIST"
    wait
else
''' + indented + "fi\n"
text = text[:ls] + list_road + text[le:]

open(OUT, "w", encoding="utf-8", newline="\n").write(text)
print("written", OUT, len(text.splitlines()), "lines")
