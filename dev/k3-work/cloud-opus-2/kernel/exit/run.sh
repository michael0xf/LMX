#!/bin/sh
# The exit of each program here against expected.tsv: sh run.sh <the runner> ; the runner is ../../run/runner.lm2 built for this system
here=$(cd "$(dirname "$0")" && pwd); wrong=0; t=$(mktemp -d); printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$t/recipe.lm2"
while IFS="$(printf '\t')" read -r name want why; do
    cp "$here/$name.lm2" "$t/program.lm2"; timeout 20 "$1" "$t/recipe.lm2" "$t" "$t/program.lm2" > "$t/said" 2>&1; got=$?
    [ $got = "$want" ] && ok='ok ' || { ok=NOT; wrong=$((wrong + 1)); }
    echo "$ok $name: $got, $want expected: $why$([ "$ok" = NOT ] && tr '\n' ' ' < "$t/said")"
done < "$here/expected.tsv"
rm -r "$t"; echo "$wrong wrong"; [ $wrong = 0 ]
