#!/bin/sh
# table.sh [<answers.tsv>] : writes RULES.tsv from the hand-made rows of rules/*.tsv (rule, line, phrase, program, expected, note) and the
# answers of run.sh (answers.tsv beside this script: program, c, gc, i, kernel); rulings.tsv (program TAB verdict) holds the verdicts given by hand, which stand
# in place of the computed one. The counts of each chapter go to the standard output.
# The computed verdict of a program that expects 0: «верно» where every road answers 0; «иначе» where a road gives another number, stops
# by a signal, or the translator's C is refused by a C compiler; «отказ» where a road refuses in words that do not say «not written yet»
# or «not interpreted yet»; «не записано» where they say so. Of a program that expects a refusal: «верно (отказ)» where every road
# refuses, «иначе: принято» where a road runs it. The worst of the roads names the verdict, and the roads it comes from follow it.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
A=${1:-$HERE/answers.tsv}
[ -f "$A" ] || { echo "no answers: $A (run.sh writes them)"; exit 2; }
[ -f "$HERE/rulings.tsv" ] || : > "$HERE/rulings.tsv"
awk -F'\t' -v OFS='\t' -v answers="$A" -v rulings="$HERE/rulings.tsv" '
function kind(a) {
    sub(/ \| Tool: .*$/, "", a)
    # what the tool adds after its refusal about the unit it could not print is no part of the refusal
    sub(/ the unit as the walk left it is refused by L1Unit: .*$/, "", a); sub(/ L1Unit prints the unit as the walk left it.*$/, "", a)
    if (a == "0") return 0
    if (a ~ /^(TinyCC|gcc) refused/) return 4
    # the program stops itself with words (abort): the failure of the book told by the running program
    if (a ~ /^134 \(the exit, or the signal 6\) [a-z]/) return 2
    # the same by an exit of its own: `16 required: no actual supplied the input a`
    if (a ~ /^[1-9][0-9]* [a-z]/) return 2
    if (a ~ /^Tool 15/ || a ~ /not written yet|not interpreted yet|(is|are) not written in this|does not hold yet|holds no machine code of a method whose address is taken|the arena of the Thread has no TYPE in this graph/) return 1
    if (a ~ /^Tool / || a ~ /^no answer/ || a ~ /a Thread stops/ || a ~ /^0 [a-z]/) return 2
    return 3
}
function rank(v) { return v ~ /^иначе/ ? 5 : v ~ /^отказ/ ? 4 : v ~ /^книга/ ? 3 : v ~ /^не записано/ ? 2 : v ~ /^верно/ ? 0 : 1 }
function roads(k, kc, kg, ki,   s) {
    s = ""
    if (kc == k || kg == k) s = "переводчик"
    if (ki == k) s = s (s == "" ? "" : ", ") "интерпретатор"
    return s
}
function verdict(expected, c, gc, i,   kc, kg, ki, w) {
    kc = kind(c); kg = (gc == "-") ? kc : kind(gc); ki = kind(i)
    if (expected == "0") {
        w = kc; if (kg > w) w = kg; if (ki > w) w = ki
        if (w == 0) return "верно"
        if (w == 1) return "не записано: " roads(1, kc, kg, ki)
        if (w == 2) return "отказ: " roads(2, kc, kg, ki)
        if (w == 4 && ki != 3) return "иначе, C не собирается: переводчик"
        return "иначе: " roads(3, kc, kg, ki)
    }
    if (kc == 0 || kg == 0 || ki == 0 || kc == 3 || kg == 3 || ki == 3) return "иначе, принято без отказа: " (kc == 0 || kc == 3 || kg == 0 || kg == 3 ? "переводчик" : "") ((kc == 0 || kc == 3 || kg == 0 || kg == 3) && (ki == 0 || ki == 3) ? ", " : "") (ki == 0 || ki == 3 ? "интерпретатор" : "")
    if (kc == 4 || kg == 4) return "иначе, C не собирается: переводчик"
    if (kc == 1 || kg == 1 || ki == 1) return "не записано: " roads(1, kc, kg, ki)
    return "верно (отказ)"
}
BEGIN {
    while ((getline line < answers) > 0) { split(line, f, "\t"); ac[f[1]] = f[2]; ag[f[1]] = f[3]; ai[f[1]] = f[4]; ak[f[1]] = f[5] }
    while ((getline line < rulings) > 0) { split(line, f, "\t"); if (f[1] != "") ruled[f[1]] = f[2] }
    print "rule", "book", "line", "phrase", "program", "expected", "c: TinyCC", "gc: gcc -O1", "i: interpreter", "verdict", "note", "kernel"
}
FNR == 1 { next }
{
    rule = $1; book = (rule ~ /^g/) ? "html/LMX_grammar.en.md" : "html/LMX_semantics.en.md"
    chapter = FILENAME; sub(/^.*\//, "", chapter); sub(/\.tsv$/, "", chapter)
    if ($4 == "-") { v = $6; sub(/:.*$/, "", v); c = g = i = "-"; program = "-"; class = "none" }
    else if ($4 ~ /^books:/) { v = "есть своя программа"; c = g = i = "-"; program = "dev/k3-work/astra-web/" $4; sub(/books:/, "books/", program); class = "own" }
    else if ($4 ~ /^kernel:/) { v = "есть своя программа"; c = g = i = "-"; program = "lmx-dev/kernel-3/" $4; sub(/kernel:/, "", program); class = "own" }
    else {
        program = "programs/" $4 ".lm2"
        if (!($4 in ac)) { v = "не прогнано"; c = g = i = "?" } else { c = ac[$4]; g = ag[$4]; i = ai[$4]; v = verdict($5, c, g, i) }
        if ($4 in ruled) v = ruled[$4]
        class = "mine"
        if (!((chapter, $4) in counted)) { counted[chapter, $4] = 1; programs[chapter]++; if (v ~ /^верно/) rightp[chapter]++ }
    }
    print rule, book, $2, $3, program, $5, c, g, i, v, ($6 == "" ? "-" : $6), (class == "mine" && ($4 in ak) && ak[$4] != "" ? ak[$4] : "-")
    if (!((chapter, rule) in seen)) { seen[chapter, rule] = 1; order[chapter, ++n[chapter]] = rule; kindof[chapter, rule] = class; worst[chapter, rule] = "верно" }
    if (class == "mine" && rank(v) > rank(worst[chapter, rule])) worst[chapter, rule] = v
    if (class == "none") worst[chapter, rule] = v
}
END {
    for (ch in n) {
        own = mine = none = right = 0; delete tally
        for (k = 1; k <= n[ch]; k++) {
            rule = order[ch, k]; cl = kindof[ch, rule]
            if (cl == "own") own++
            else if (cl == "none") { none++; tally[worst[ch, rule]]++ }
            else { mine++; if (worst[ch, rule] == "верно") right++; else { w = worst[ch, rule]; sub(/[:,(].*$/, "", w); sub(/ $/, "", w); tally2[ch, w]++ ; names[ch, w] = names[ch, w] " " rule } }
        }
        printf "%s: фраз %d; со своей программой %d; без неё %d, из них проверено %d (программ %d, верных %d), не проверено %d\n", ch, n[ch], own, mine + none, mine, programs[ch], rightp[ch], none > "/dev/stderr"
        printf "%s: из %d проверенных фраз верно на всех дорогах %d\n", ch, mine, right > "/dev/stderr"
        for (key in tally2) { split(key, p, SUBSEP); if (p[1] == ch) printf "%s:   %s: %d (%s )\n", ch, p[2], tally2[key], names[key] > "/dev/stderr" }
        for (w in tally) printf "%s:   без программы, %s: %d\n", ch, w, tally[w] > "/dev/stderr"
    }
}' "$HERE"/rules/*.tsv > "$HERE/RULES.tsv.new" && mv "$HERE/RULES.tsv.new" "$HERE/RULES.tsv"
