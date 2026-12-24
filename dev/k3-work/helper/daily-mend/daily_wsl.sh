#!/bin/sh
# The daily cycle of the kernel on WSL, one command (AFTER-THE-BOOTSTRAP, sections 2 and 5; AGENT_RULES, full builds on WSL):
#   sh tools/lmx_dev/daily_wsl.sh [<clone; /opt/apps/LMX>] [<results; $HOME/lmx-daily>]
# git pull --ff-only of the clone; the clean-clone check of the seed (where seed/linux/lmx.c and src/ are laid); the generations,
# from the seed where it is laid; the self-build of the layout of src/; the form gate over that layout, its tests too (before the
# acceptance, so that a red gate is seen early); the call cases by product 1 and by product 2, side by side; the acceptance by
# product 2. One page of result, dated, with the commit, in a folder of its own under <results> (outside git; the last 7 are
# kept). Every run writes its page into <results>/ready/dev/daily/<date>.md, one file a day, to be committed. Where everything is
# green it leaves in <results>/ready/ the C of the self-build of src/, the sources laid out as src/ and the commit, for the refresh
# of seed/linux and src/. It commits nothing.
# Green: the generations equal; every call case passes under both products; no case of the acceptance fails, is refused or is not
# built (a known red is said, and is no failure); the self-build of the layout has its fixed point; the form gate has no finding;
# and the clean-clone check reproduces the seed, where the seed is laid.
# Exit: 0 green; 1 not green (the page says what); 2 the cycle could not run.
# The whole script is one function called on the last line: the pull may change this file while it runs.

# what the three checks of the acceptance say at their end, from their own output: the Reader's check by its four sets, the
# random check by its counts, the examples of the books
check_lines() {
    out="$1/reader_check/run.out"
    if [ -f "$out" ]; then
        awk '/^records [0-9]+$/ { name = "set"; total = $2 }
             /^(stream|own|own numbers)$/ { name = $0 }
             /^cases [0-9]+$/ { total = $2 }
             /^equal [0-9]+$/ { equal = $2 }
             /^operations, not compared [0-9]+$/ { apart = $4 }
             /^refused as expected [0-9]+$/ { refused = $4 }
             /^wrong [0-9]+$/ { printf "- reader_check, %s: %s cases, %s equal, %s refused as expected, %s not compared, %s wrong\n", name, total, equal, refused, apart, $2 }' "$out"
    else
        echo "- reader_check: no output"
    fi
    out="$1/parser_random/run.out"
    if [ -f "$out" ]; then
        families=$(grep -a -m1 '^families of the generator: ' "$out" | sed 's/^families of the generator: //')
        echo "- parser_random: ${families:+$families families, }$(grep -a -m1 -A1 '^parser random: ' "$out" | paste -sd' ' | sed 's/^parser random: //')"
        echo "    - $(awk '/^refused \(every code/ { on = 1 } /^kind$/ { on = 0 } on' "$out" | paste -d' ' - - | paste -sd'|' | sed 's/|/; /g')"
    else
        echo "- parser_random: no output"
    fi
    out="$1/doc_examples/run.out"
    if [ -f "$out" ]; then
        echo "- $(grep -a '^doc_examples: ' "$out" | sed 's/^doc_examples: //' | paste -sd'|' | sed 's/|/; /g; s/^/doc_examples: /')"
    else
        echo "- doc_examples: no output"
    fi
    # the Reader answers no code 99: a number of forms «not written yet» that any of the three still prints is red
    for c in reader_check parser_random doc_examples; do
        if [ -f "$1/$c/run.out" ] && grep -a -q -i -e 'not yet written' -e 'not written yet' -e 'names no row' "$1/$c/run.out"; then
            echo "- $c prints a count of forms not written"
        fi
    done
}

main() {
    CLONE=${1:-/opt/apps/LMX}
    RESULTS=${2:-$HOME/lmx-daily}
    TCCR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
    CC="$TCCR/bin/tcc -B$TCCR/lib/x86_64-linux-gnu/tcc"
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
    export CC ATOMIC
    # the cases of the call semantics (CORE.md 0.7): matching generations alone do not show a binding error
    CALL_CASES="places places_graph places_context running"
    mkdir -p "$RESULTS" || return 2
    mkdir "$RESULTS/lock" 2> /dev/null || { echo "a daily cycle runs already (or left $RESULTS/lock behind)"; return 2; }
    run="$RESULTS/$(date +%Y%m%d-%H%M%S)"
    mkdir "$run" || { rmdir "$RESULTS/lock"; return 2; }
    page="$run/page.md"
    # the acceptance takes an out folder under /tmp/k3-coder-* only
    W=$(mktemp -d /tmp/k3-coder-daily.XXXXXX) || { rmdir "$RESULTS/lock"; return 2; }
    trap 'rm -rf "$W"; rmdir "$RESULTS/lock" 2> /dev/null' EXIT INT TERM
    green=1
    say() { echo "$*" | tee -a "$page"; }
    red() { green=0; say "- **RED** $*"; }

    # ONLY_CASES (a space list of cases of the table) makes the second run: the generations of the commit are built as in the cycle,
    # then only those cases are run with that tool; nothing else is run and nothing is made ready. PIN_COMMIT names the commit of the
    # first run, so that the second run is of the same commit and no pull is made.
    if [ -n "$ONLY_CASES" ]; then say "## The second run, $(date '+%d.%m.%Y %H:%M'): only the named cases of the table, with the tool this cycle builds"
    else say "# The daily cycle, $(date '+%d.%m.%Y %H:%M')"; fi
    say ""
    cd "$CLONE" || { say "no clone at $CLONE"; return 2; }
    changed=$(git status --porcelain --untracked-files=no | wc -l)
    if [ "$changed" != 0 ]; then say "not run: the clone has $changed changed tracked files, its results would be of no commit"; return 2; fi
    if [ -n "$PIN_COMMIT" ]; then
        git cat-file -e "$PIN_COMMIT^{commit}" 2> /dev/null || { say "not run: the pinned commit $PIN_COMMIT is not in the clone"; return 2; }
        commit=$(git rev-parse "$PIN_COMMIT^{commit}")
        echo "pinned, no pull: $commit" > "$run/pull.log"
    else
        git pull --ff-only > "$run/pull.log" 2>&1 || { say "not run: git pull --ff-only failed (pull.log)"; return 2; }
        commit=$(git rev-parse HEAD)
    fi
    say "Commit $commit ($(git log -1 --format='%ad' --date=format:'%d.%m %H:%M')): $(git log -1 --format=%s | cut -c1-120)"
    say ""
    available=$(free -m | awk '/^Mem:/ {print $7}')
    if [ "$available" -lt 1500 ]; then say "not run: $available MiB of memory available, 1500 needed"; return 2; fi

    mkdir -p "$W/tree" || return 2
    # the trees the acceptance reads: the kernel, its tools and tests; lmx-dev/libraries, the sources of the packages (`packages:` rows:
    # numbers, sqlite; the driver reads them from <kernel-3>/../libraries); third_party, the C the products include (sljit, decNumber and
    # SQLite headers, the driver's LMX_LIBRARIES). Until 24 December the cycle copied neither: 23 cases wrote no result line and 13 more
    # failed for want of a file or a header (the daily page of that day, the second run of its named cases after this mend).
    paths="lmx-dev/kernel-3 lmx-dev/libraries tools tests third_party"
    for also in seed/linux/lmx.c seed/linux/lmx.lmx dev/k3-work/helper/probes html/LMX_grammar.en.md html/LMX_semantics.en.md; do
        ! git cat-file -e "$commit:$also" 2> /dev/null || paths="$paths $also"
    done
    git archive "$commit" $paths | tar -x -C "$W/tree" || { say "not run: the sources of the commit are not exported"; return 2; }
    echo "base=$commit" > "$W/tree/.k3-work"

    # 1. the clean-clone check of the seed (not in the second run)
    if [ -n "$ONLY_CASES" ]; then :
    elif git cat-file -e "$commit:seed/linux/lmx.c" 2> /dev/null && git cat-file -e "$commit:src/tool/recipe.lm2" 2> /dev/null; then
        mkdir -p "$W/clean" && git archive "$commit" seed src tools | tar -x -C "$W/clean" || { say "not run: the clean clone is not exported"; return 2; }
        start=$(date +%s)
        ( cd "$W/clean" && ulimit -v $((1212 * 1024)) && sh tools/build_from_seed.sh ) > "$run/clean.log" 2>&1
        code=$?
        if [ "$code" = 0 ]; then say "- the clean clone reproduces the seed, twice ($(($(date +%s) - start)) s)"
        else red "the clean-clone check: exit $code, $(grep -a -m1 'DIFFERENCE\|not \|exit [1-9]' "$run/clean.log" | cut -c1-160) (clean.log)"; fi
    else
        say "- the clean-clone check: not run, seed/linux/lmx.c and src/ are not laid yet"
    fi

    # 2. the generations of the kernel
    start=$(date +%s)
    bash "$W/tree/tools/lmx_dev/generations_wsl.sh" "$W/tree" "$W/gens" > "$run/generations.log" 2>&1
    code=$?
    if [ "$code" = 0 ]; then
        say "- the generations are equal ($(($(date +%s) - start)) s); C of generation 2 sha256 $(sha256sum < "$W/gens/b/3/lmx.c" | cut -c1-16), $(wc -c < "$W/gens/b/3/lmx.c") bytes"
        grep -a '^product 1 differs' "$run/generations.log" | cut -c1-200 | while read -r line; do say "- $line"; done
    else
        red "the generations: exit $code, $(grep -a '^===\|refused\|Refused' "$run/generations.log" | tail -n 1 | cut -c1-160) (generations.log)"
    fi

    # 3. the self-build of the layout of src/: what the refresh of seed/linux and src/ takes
    ready=0
    if [ "$code" = 0 ] && [ -z "$ONLY_CASES" ]; then
        ready=1
        if ! sh "$W/tree/tools/layout_src.sh" "$W/tree/lmx-dev/kernel-3" "$W/src" > "$run/layout.log" 2>&1; then
            red "the layout of src/: $(head -n 3 "$run/layout.log" | tr '\n' ' ' | cut -c1-200) (layout.log)"; ready=0
        else
            tool="$W/gens/b/3/lmx"
            # product 1: written by the tool of the flat tree; product 2: by product 1's binary; product 3: by product 2's binary.
            # Each is written with the same four arguments; the binary of products 1 and 2 is compiled from its C as product 1 was.
            for i in 1 2 3; do
                mkdir -p "$W/laid$i"
                if ! ( cd "$W/laid$i" && ulimit -v $((1212 * 1024)) && exec timeout 1800 "$tool" "$W/src/tool/recipe.lm2" "$W/src/kernel" "$W/src/tool/tool-program.lm2" "$W/laid$i" ) > "$run/laid$i.log" 2>&1; then
                    red "the self-build of the layout: product $i is not written (laid$i.log)"; ready=0; break
                fi
                if [ $i != 3 ]; then
                    . "$W/tree/tools/lmx_dev/target_row.sh"
                    lmx_target "$W/laid$i/lmx.build" "$ATOMIC"
                    $CC $CFLAGS -o "$W/laid$i/lmx" "$W/laid$i/lmx.c" $LIBS > "$run/laid$i.cc.log" 2>&1 || { red "the self-build of the layout: product $i is not compiled"; ready=0; break; }
                    tool="$W/laid$i/lmx"
                fi
            done
            if [ $ready = 1 ]; then
                # product 1 against product 2 is a note only: it names the lines that differ, and is not a red line
                if cmp -s "$W/laid1/lmx.c" "$W/laid2/lmx.c"; then say "- product 1 and product 2 of the layout: the same C"
                else
                    diff "$W/laid1/lmx.c" "$W/laid2/lmx.c" > "$run/laid1-laid2.diff"
                    say "- note, not red: product 1 and product 2 of the layout differ in $(grep -c '^<' "$run/laid1-laid2.diff") changed line(s) of the C, at $(grep -a '^[0-9]' "$run/laid1-laid2.diff" | paste -sd' ') (laid1-laid2.diff)"
                fi
                # product 2 against product 3, whole files and nothing masked: the red and green test
                if cmp -s "$W/laid2/lmx.c" "$W/laid3/lmx.c" && cmp -s "$W/laid2/lmx.lmx" "$W/laid3/lmx.lmx"; then say "- the self-build of the layout of src/ has its fixed point (product 2 = product 3, whole files); its C sha256 $(sha256sum < "$W/laid2/lmx.c" | cut -c1-16)"
                    # the flat tree's files in the order of src/ (the same folders of the components, the same files, the recipe of src/):
                    # each file of src/ is compared whole with the flat file of the same name, and the product of that arrangement, by
                    # product 1's binary, whole with product 2 of the layout. Nothing is masked or sorted; line 2 alone (the mark of the
                    # program's text) is named and passes, any other changed line is red with its lines.
                    flat="$W/flatord"
                    rm -rf "$flat" && mkdir -p "$flat/tool" "$flat/kernel" || { red "the flat check: no folder"; ready=0; }
                    (cd "$W/src/kernel" && find . -name '*.lm2' | LC_ALL=C sort) > "$run/flat-order.txt"
                    differ=""
                    while read -r f; do
                        name=$(basename "$f")
                        mkdir -p "$flat/kernel/$(dirname "$f")" || { red "the flat check: no folder for $f"; ready=0; }
                        cp "$W/tree/lmx-dev/kernel-3/kernel/$name" "$flat/kernel/$f" || { red "the flat check: $name is not copied"; ready=0; }
                        cmp -s "$W/src/kernel/$f" "$flat/kernel/$f" || differ="$differ $f"
                    done < "$run/flat-order.txt"
                    if [ -n "$differ" ]; then red "the layout of src/ does not copy these flat files whole:$differ"; ready=0; else say "- the layout copies every file whole ($(wc -l < "$run/flat-order.txt") files of src/)"; fi
                    cp "$W/src/tool/recipe.lm2" "$W/src/tool/tool-program.lm2" "$flat/tool/" || { red "the flat check: no recipe copied"; ready=0; }
                    mkdir -p "$W/flat2"
                    if ! ( cd "$W/flat2" && ulimit -v $((1212 * 1024)) && exec timeout 1800 "$W/laid1/lmx" "$flat/tool/recipe.lm2" "$flat/kernel" "$flat/tool/tool-program.lm2" "$W/flat2" ) > "$run/flat2.log" 2>&1; then
                        red "the flat arrangement: its product is not written (flat2.log)"; ready=0
                    elif cmp -s "$W/flat2/lmx.c" "$W/laid2/lmx.c"; then
                        say "- the layered seed translates itself: section 4 shows it"
                    else
                        diff "$W/flat2/lmx.c" "$W/laid2/lmx.c" > "$run/flat2-laid2.diff"
                        changed=$(grep -c '^<' "$run/flat2-laid2.diff")
                        at=$(grep -a '^[0-9]' "$run/flat2-laid2.diff" | paste -sd' ')
                        if [ "$at" = "2c2" ] && sed -n '2p' "$W/flat2/lmx.c" | grep -q '^/\* text .* \*/$' && sed -n '2p' "$W/laid2/lmx.c" | grep -q '^/\* text .* \*/$'; then
                            say "- the flat sources in the order of src/ and the layout differ in line 2 by its mark alone (the length, checksum, count and writer of the program's text)"
                        else
                            red "the C of the flat sources in the order of src/ and of the layout differ in $changed lines, whole files, at $at (flat2-laid2.diff)"
                        fi
                    fi
                else
                    diff "$W/laid2/lmx.c" "$W/laid3/lmx.c" > "$run/laid2-laid3.diff"; cmp "$W/laid2/lmx.lmx" "$W/laid3/lmx.lmx" >> "$run/laid2-laid3.diff" 2>&1
                    red "the self-build of the layout: product 2 and product 3 differ, whole files (laid2-laid3.diff)"; ready=0
                fi
            fi
        fi
    else
        ready=0
    fi

    # 4. the form gate over the layout, which is what the refresh makes src/
    if [ "$code" = 0 ] && [ -d "$W/src/kernel" ] && [ -z "$ONLY_CASES" ]; then
        if [ -d "$W/clean/src" ]; then
            say "- src/ of the commit and the layout of its sources: $(diff -rq "$W/clean/src" "$W/src" 2> /dev/null | grep -v -x "Only in $W/clean/src: README.md" | wc -l) entries differ (README.md, which the layout does not write, apart)"
        fi
        rm -rf "$W/tree/src" && cp -r "$W/src" "$W/tree/src" || { say "not run: the layout is not placed for the gate"; return 2; }
        start=$(date +%s)
        LMX_GATE_TOOL="$W/gens/b/3/lmx" sh "$W/tree/tools/lmx_dev/form_gate_wsl.sh" "$W/tree" "$W/gate" > "$run/gate.log" 2>&1
        gate=$?
        counted=$(grep -a '^--- clean ' "$run/gate.log" | tail -n 1 | sed 's/^--- //')
        if [ $gate = 0 ]; then say "- the form gate over src/: $counted ($(($(date +%s) - start)) s)"
        else red "the form gate over src/: exit $gate, ${counted:-no summary (gate.log)} ($(($(date +%s) - start)) s)"; fi
        grep -a '^FINDING\|^UNREAD\|^UNPROVED\|^WRONG\|^CRASH' "$W/gate/findings.txt" 2> /dev/null | cut -c1-160 | while read -r line; do say "    - $line"; done
        in_tests=$(grep -a '^== ' "$W/gate/tests.txt" 2> /dev/null | sed 's/^== tests\///; s/\.lm2$//' | tr '\n' ' ')
        [ -z "$in_tests" ] || say "    - tests with findings: $in_tests"
        cp "$W/gate/table.txt" "$W/gate/findings.txt" "$W/gate/tests.txt" "$run/" 2> /dev/null
    else
        say "- the form gate: not run (no layout, or the second run of named cases)"
    fi

    # 5. the acceptance: the call cases by product 1, then every case by product 2 (in the second run: only the named cases, by product 2)
    if [ "$code" = 0 ]; then
        if [ -z "$ONLY_CASES" ]; then
            bash "$W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$W/tree" "$W/gens/a/2/lmx" "$W/calls" --jobs 3 $CALL_CASES > "$run/calls.log" 2>&1
        fi
        start=$(date +%s)
        bash "$W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$W/tree" "$W/gens/b/3/lmx" "$W/acceptance" --jobs 3 $ONLY_CASES > "$run/acceptance.log" 2>&1
        summary=$(grep -a '^=== [0-9]' "$run/acceptance.log" | tail -n 1 | sed 's/^=== //')
        win32_line=$(grep -a '^win32: ' "$run/acceptance.log" | tail -n 1)
        case $win32_line in "win32: RED"*) red "the acceptance: $win32_line" ;; ?*) say "- the acceptance: $win32_line" ;; esac
        failed=$(grep -a -c '| \(FAIL\|REFUSED\|TCC\)' "$run/acceptance.log")
        if [ -n "$summary" ] && [ "$failed" = 0 ]; then say "- the acceptance: $summary ($(($(date +%s) - start)) s)"
        else
            red "the acceptance: ${summary:-no summary} ($(($(date +%s) - start)) s)"
            grep -a '| \(FAIL\|REFUSED\|TCC\)' "$run/acceptance.log" | cut -c1-200 | while read -r line; do say "    - $line"; done
        fi
        grep -a '| KNOWN RED' "$run/acceptance.log" | cut -c1-160 | while read -r line; do say "    - $line"; done
        # every case of the table (or of the second run) has a result line. The driver writes none for a case whose preparation fails
        # (a package or a file it does not find, exit 2 before its result): the page named none of them until 24 December, so they are named here
        if [ -n "$ONLY_CASES" ]; then want=$(printf '%s\n' $ONLY_CASES | LC_ALL=C sort -u)
        else want=$(tr -d '\r' < "$W/tree/tools/lmx_dev/acceptance_cases.tsv" | grep -v '^#' | grep . | awk -F'\t' '{ print $1 }' | LC_ALL=C sort -u); fi
        printf '%s\n' "$want" > "$W/want.txt"
        awk -F'\t' '{ print $1 }' "$W/acceptance/results.tsv" 2> /dev/null | LC_ALL=C sort -u > "$W/got.txt"
        missing=$(LC_ALL=C comm -23 "$W/want.txt" "$W/got.txt" | tr '\n' ' ')
        if [ -n "$missing" ]; then
            red "the acceptance: $(echo $missing | wc -w) of $(wc -l < "$W/want.txt") cases have no result line (their preparation failed; acceptance.log says why): $missing"
            grep -a 'the case names the package\|no such file or no kernel\|there is nothing to translate' "$run/acceptance.log" | sed 's#/tmp/k3-coder-daily[^ ]*#<W>#g' | LC_ALL=C sort | uniq -c | while read -r line; do say "    - $line"; done
        fi
        # the cases the translator refuses with exit 15 because the form is not written yet (the table's note says so), named apart from the refusals by rule
        notwritten=$(tr -d '\r' < "$W/tree/tools/lmx_dev/acceptance_cases.tsv" | awk -F"$(printf '\t')" '$4 == "refused:15" && index($5, "not written yet") { print $1 }')
        nw=""
        for c in $notwritten; do grep -a -q "^$c  *| PASS" "$run/acceptance.log" && nw="${nw:+$nw }$c"; done
        say "- not written yet (exit 15): ${nw:-none}"
        awk -F'\t' '$2 ~ /^N\/A/ { print $1 }' "$W/acceptance/results.tsv" 2> /dev/null | while read -r c; do
            say "- not applicable: $c, $(tr -d '\r' < "$W/tree/tools/lmx_dev/acceptance_cases.tsv" | awk -F'\t' -v c="$c" '$1 == c { sub(/ \(.*/, "", $5); sub(/;.*/, "", $5); print $5 }')"
        done
        # the three checks of the acceptance (the Reader's, the random parser's, the books' examples) belong to the whole table: in the
        # second run of named cases they were not run, so their absence is not a red (24 December: the named-cases run read them as none)
        if [ -z "$ONLY_CASES" ]; then
            check_lines "$W/acceptance" > "$run/checks.txt"
            while IFS= read -r line; do say "$line"; done < "$run/checks.txt"
            if grep -q 'is not in the tree\|: no output' "$run/checks.txt"; then red "a check of the acceptance read nothing or left no output (the lines above)"; fi
            if grep -q ' prints a count of forms not written$' "$run/checks.txt"; then red "a check prints a count of forms not written (the lines above)"; fi
        else
            say "- the three checks of the acceptance (reader, random parser, examples): not run in the second run of named cases"
        fi
        if [ -z "$ONLY_CASES" ]; then
            say ""
            say "| call case | product 1 | product 2 |"
            say "| --- | --- | --- |"
            unmet=""
            for c in $CALL_CASES; do
                one=$(grep -a -m1 "^$c  *|" "$run/calls.log" | sed 's/^[^|]*| //' | cut -c1-90)
                two=$(grep -a -m1 "^$c  *|" "$run/acceptance.log" | sed 's/^[^|]*| //' | cut -c1-90)
                say "| $c | ${one:-no row} | ${two:-no row} |"
                [ "$one" = PASS ] && [ "$two" = PASS ] || unmet="$unmet $c"
            done
            say ""
            [ -z "$unmet" ] || red "the call cases under both products:$unmet"
        fi
    else
        say "- the acceptance: not run, no product"
    fi

    # 5a. the win32 branches of the self-build of the layout, which Linux never compiles: compiled and linked, not run (the
    # tool's and the cases' are in the acceptance)
    if [ -z "$ONLY_CASES" ]; then
        win32_line=$(sh "$W/tree/tools/lmx_dev/win32_check.sh" "$run" "layout=$W/laid2/lmx.c") && say "- the layout: $win32_line" || red "the layout: $win32_line"
    fi

    # 6. the examples of the site: the cycle builds its own native checker from its own tree (tools/lmx_dev/syntax_build_wsl.sh,
    # with the pinned TinyCC and libatomic, the request the service writes), then every lmx block of html/**/*.en.md through that
    # checker in one start: one line for the site, and the refused blocks by file and line. Report only: a refusal does not make
    # the day red, and a checker that cannot be built is said on the page.
    syn="$W/syntax"
    if [ -n "$ONLY_CASES" ]; then :
    elif [ "$code" != 0 ] || [ ! -x "$W/gens/b/3/lmx" ]; then
        say "- examples of the site: not run (no generations to build the checker with)"
    elif [ ! -f "$CLONE/tools/lmx_dev/site_examples.py" ]; then
        say "- examples of the site: not run (no tools/lmx_dev/site_examples.py in the clone)"
    else
        mkdir -p "$syn/request" || return 2
        . "$W/tree/tools/lmx_dev/target_row.sh"
        lmx_target "$W/gens/b/3/lmx.build" "$ATOMIC"
        {
            echo "request_id=daily-$(date +%Y%m%d%H%M%S)"
            echo "sources=$W/tree/lmx-dev/kernel-3"
            echo "seed="
            echo "tool=$W/gens/b/3/lmx"
            echo "binary=$syn/syntax_check_kernel3"
            echo "tcc=$TCCR/bin/tcc"
            echo "tcc_sha256=fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89"
            echo "tcc_libdir=$TCCR/lib/x86_64-linux-gnu/tcc"
            echo "libatomic=$ATOMIC"
            echo "libatomic_sha256=d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36"
            echo "cflags=$CFLAGS"
            echo "ldflags="
        } > "$syn/request/request.env"
        if sh "$W/tree/tools/lmx_dev/syntax_build_wsl.sh" "$syn/request" > "$run/syntax-build.log" 2>&1; then
            sbin="$syn/syntax_check_kernel3"
            sha=$(sha256sum < "$sbin" | cut -d' ' -f1)
            examples="$W/examples.txt"
            python3 "$CLONE/tools/lmx_dev/site_examples.py" --clone "$CLONE" --binary "$sbin" --expect-sha256 "$sha" > "$examples" 2>&1
            examples_code=$?
            say "- $(head -n 1 "$examples")"
            tail -n +2 "$examples" | while read -r line; do say "    - $line"; done
            [ "$examples_code" = 0 ] || say "    - the examples step exits $examples_code (its line above says why)"
        else
            say "- examples of the site: not run (the checker build failed: $(grep -a -v '^$' "$run/syntax-build.log" | tail -n 1 | cut -c1-160); syntax-build.log)"
        fi
    fi

    say ""
    if [ -n "$ONLY_CASES" ]; then
        say "**The second run: nothing is made ready; only the whole cycle makes it.**"
    elif [ $green = 1 ] && [ $ready = 1 ]; then
        rm -rf "$RESULTS/ready.new" && mkdir -p "$RESULTS/ready.new" && cp "$W/laid2/lmx.c" "$RESULTS/ready.new/lmx.c" && { [ ! -f "$W/laid2/lmx.build" ] || cp "$W/laid2/lmx.build" "$RESULTS/ready.new/lmx.build"; } && cp -r "$W/src" "$RESULTS/ready.new/src" && echo "$commit" > "$RESULTS/ready.new/COMMIT" || { say "the ready C is not kept"; return 2; }
        [ ! -d "$RESULTS/ready/dev" ] || cp -r "$RESULTS/ready/dev" "$RESULTS/ready.new/dev" || return 2
        rm -rf "$RESULTS/ready" && mv "$RESULTS/ready.new" "$RESULTS/ready" || return 2
        say "**GREEN.** For the refresh of seed/linux and src/: $RESULTS/ready/ (lmx.c, lmx.build, src/, COMMIT). Nothing is committed."
    else
        green=0
        if [ -f "$RESULTS/ready/COMMIT" ]; then say "**NOT GREEN.** Nothing is made ready; $RESULTS/ready/ stays of commit $(cat "$RESULTS/ready/COMMIT")."
        else say "**NOT GREEN.** Nothing is made ready."; fi
    fi
    # the page of the day, to be kept in git; the second run goes after the first run's page of that day, which it does not replace
    mkdir -p "$RESULTS/ready/dev/daily" || return 2
    day="$RESULTS/ready/dev/daily/$(date +%F).md"
    if [ -n "$ONLY_CASES" ] && [ -f "$day" ]; then { echo; echo "---"; echo; cat "$page"; } >> "$day" || return 2
    else cp "$page" "$day" || return 2; fi
    # the last 7 runs stay
    ls -d "$RESULTS"/2[0-9]*-* 2> /dev/null | LC_ALL=C sort | head -n -7 | while read -r old; do rm -rf "$old"; done
    echo "the page: $page"
    [ $green = 1 ] && return 0
    return 1
}
main "$@"; exit $?
