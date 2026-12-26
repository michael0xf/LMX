#!/bin/sh
# rows.sh : the programs of RULES.tsv that expect 0 and are «верно» on every road, made ready for the acceptance table:
#   kernel-3/programs/rules/<name>.lm2              the program as it is in programs/ (the row's entry is Probe\run)
#   kernel-3/programs/rules/<name>_interpreted.lm2  the same with a root of its own: Probe\run is asked for by a letter, so the interpreter runs it
#   ACCEPTANCE-ROWS.tsv                             two rows for each: case, file from tests/, entry, exit, note (the book's line and phrase)
#   ACCEPTANCE-ROWS-refused.tsv                     one row for each program that expects a refusal and gets it from the translator
# The folder kernel-3/programs/rules is written anew at each run. Run table.sh first.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
D=$HERE/kernel-3/programs/rules
rm -rf "$D"; mkdir -p "$D" || exit 2
# a program that posts letters to its own Thread has the direct row alone (its verdict is given by hand in rulings.tsv)
awk -F'\t' 'NR > 1 && $6 == "0" && ($10 == "верно" || $10 ~ /^верно: программа сама шлёт письма/) && $5 ~ /^programs\// && !seen[$5]++ {
    name = $5; sub(/^programs\//, "", name); sub(/\.lm2$/, "", name)
    book = $2; sub(/^html\//, "", book)
    phrase = $4; gsub(/[[:cntrl:]]/, " ", phrase); if (length(phrase) > 150) phrase = substr(phrase, 1, 150) "…"
    print name "\t" book ":" $3 ": " phrase "\t" ($10 == "верно" ? "both" : "direct")
}' "$HERE/RULES.tsv" > "$HERE/rows.tmp"
: > "$HERE/ACCEPTANCE-ROWS.tsv"
while IFS="$(printf '\t')" read -r name note roads; do
    cp "$HERE/programs/$name.lm2" "$D/$name.lm2" || exit 2
    printf 'rule_%s\t../programs/rules/%s.lm2\tProbe\\run\t0\t%s\n' "$name" "$name" "$note" >> "$HERE/ACCEPTANCE-ROWS.tsv"
    [ "$roads" = both ] || continue
    { cat "$HERE/programs/$name.lm2"
      cat <<'DRIVER'
# the same in the interpreter: the method is called by a letter alone, and its answer is the value of the program (126: no answer came)
RuleDriver:
    turns :int 0
    result :int 126
    receive:
        value :int
        put:
            RuleDriver\result := value
    ---
    return: int
    start:
        RuleDriver\turns += 1
        if: RuleDriver\turns = 1
            me :@ Thread.ref_lmx\current()
            post:
                ask:
                    me\Probe\run()
                answer:
                    RuleDriver\receive\put
        if: RuleDriver\turns < 20 && RuleDriver\result = 126
            sys.endturn()
        return: RuleDriver\result
RuleDriver\start()
DRIVER
    } > "$D/${name}_interpreted.lm2"
    printf 'rule_%s_interpreted\t../programs/rules/%s_interpreted.lm2\t-\t0\tthe same in the interpreter\n' "$name" "$name" >> "$HERE/ACCEPTANCE-ROWS.tsv"
done < "$HERE/rows.tmp"
rm -f "$HERE/rows.tmp"
# the programs that expect a refusal: where the translator refuses with 11, a row `refused:11 <its words> in <the method>`; where the built
# program stops itself with the words of the failure, a row `abort` or the number of its own exit. One row each, called from the root.
: > "$HERE/ACCEPTANCE-ROWS-refused.tsv"
awk -F'\t' 'NR > 1 && $6 == "отказ" && $5 ~ /^programs\// && !seen[$5]++ {
    name = $5; sub(/^programs\//, "", name); sub(/\.lm2$/, "", name)
    book = $2; sub(/^html\//, "", book)
    phrase = $4; gsub(/[[:cntrl:]]/, " ", phrase); if (length(phrase) > 150) phrase = substr(phrase, 1, 150) "…"
    c = $7
    words = c; sub(/ \| Tool: .*$/, "", words); sub(/ L1Unit prints the unit as the walk left it.*$/, "", words); sub(/ the unit as the walk left it is refused.*$/, "", words)
    if (c ~ /^Tool 11 / && words ~ / in [A-Za-z_][A-Za-z0-9_\\]*$/) {
        print name "\trefused:11 " substr(words, 9) "\t" book ":" $3 ": " phrase
    } else if (c ~ /^[1-9][0-9]* [a-z]/ && $8 == c) {
        code = c; sub(/ .*$/, "", code); said = c; sub(/^[0-9]+ /, "", said)
        print name "\t" code "\t" book ":" $3 ": " phrase "; it stops with the words: " substr(said, 1, 120)
    } else if (c ~ /^134 \(the exit, or the signal 6\) [a-z]/) {
        said = c; sub(/^134 \(the exit, or the signal 6\) /, "", said); sub(/ \| Tool: .*$/, "", said)
        print name "\tabort\t" book ":" $3 ": " phrase "; it stops with the words: " substr(said, 1, 120)
    }
}' "$HERE/RULES.tsv" | while IFS="$(printf '\t')" read -r name expected note; do
    cp "$HERE/programs/$name.lm2" "$D/$name.lm2" || exit 2
    printf 'rule_%s\t../programs/rules/%s.lm2\tProbe\\run\t%s\t%s\n' "$name" "$name" "$expected" "$note" >> "$HERE/ACCEPTANCE-ROWS-refused.tsv"
done
echo "$(wc -l < "$HERE/ACCEPTANCE-ROWS-refused.tsv") rows of refusals"
echo "$(wc -l < "$HERE/ACCEPTANCE-ROWS.tsv") rows, $(ls "$D" | wc -l) files in kernel-3/programs/rules"
