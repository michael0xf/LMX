# the outcomes of one output file of the counting tool
f=$1
n() { tr -cd "$(printf '\\%03o' $1)" < $f | wc -c; }
echo "match $(n 1) refusals-match $(n 2) mismatches $(grep -a -c '^Fdiff' $f)"
echo "deferred copy/merge $(( $(n 16)+$(n 17) )) (would-match $(n 17)); os $(( $(n 18)+$(n 19) )) (would-match $(n 19)); import $(( $(n 20)+$(n 21) )) (would-match $(n 21)); two $(( $(n 22)+$(n 23) )) (would-match $(n 23))"
grep -a '^Fdiff' $f | sort | uniq -c | sort -rn | head -n 12 | cut -c1-200
echo "records today, by F: owed kept $(n 3), aimed kept $(n 4), the language's own $(n 5); lost $(grep -a -c '^Rlost' $f)"
grep -a '^Rlost' $f | sort | uniq -c | sort -rn | head -n 30 | cut -c1-200
echo "F would make where today's builder does not: $(grep -a -c '^Rmore' $f)"
grep -a '^Rmore' $f | sort | uniq -c | sort -rn | head -n 30 | cut -c1-200
echo "declaring checks that disagree: $(grep -a -c '^Rdecl' $f)"
grep -a '^Rdecl' $f | sed 's/ inside=.*//' | sort | uniq -c | sort -rn | head -n 12
grep -a '^Rdecl' $f | sort -u | head -n 12 | cut -c1-200
echo "at the walk's own sites the two checks disagree: $(grep -a -c '^Rsite' $f)"
grep -a '^Rsite' $f | sort | uniq -c | sort -rn | head -n 12
echo "a nearer place of the same name below the Structure taken: $(grep -a -c '^Rplace' $f) asks, $(grep -a '^Rplace' $f | sort -u | wc -l) distinct"
grep -a '^Rplace' $f | sort | uniq -c | sort -rn | head -n 20 | cut -c1-160
echo "of names written with the dot (not a case, counted apart): $(grep -a -c "^Rdotplace" $f)"
echo "list against scan: asks compared $(tr -cd '\006' < $f | wc -c), differences $(grep -a -c '^Rlist' $f)"
grep -a '^Rlist' $f | sort | uniq -c | sort -rn | head -n 8 | cut -c1-160
