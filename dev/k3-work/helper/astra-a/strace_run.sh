#!/bin/sh
# Helper astra-a, 24 December 2026: the tool of main dc29fac81 (generation 3) under strace, on the Count program with the
# catalogue recipe (`catalogue: "lmx.rows"`), openat calls only, following forks. Private folder inside the VM; nothing else touched.
export PYTHONDONTWRITEBYTECODE=1
W=/tmp/k3-helper-astra-a/strace
rm -rf "$W"
mkdir -p "$W/sources" "$W/product" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    catalogue: "lmx.rows"\n    checks:\n' > "$W/sources/recipe.lm2"
printf 'Count:\n    return: int\n    read:\n        return: 23\nCount\\read()\n' > "$W/sources/program.lm2"
cd "$W" || exit 2
strace -f -e trace=openat -o "$W/openat.txt" /tmp/k3-helper-astra/gen/b/3/lmx "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product"
echo "tool rc=$?"
echo "== openat lines naming the program, the recipe, or the products (in trace order)"
grep -nE 'program\.lm2|recipe\.lm2|lmx\.lmx|lmx\.c"|lmx\.rows|lmx\.build' "$W/openat.txt"
echo "== total openat lines: $(wc -l < "$W/openat.txt")"
cp "$W/openat.txt" /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/astra-a/openat.txt && echo "copied to the helper folder: openat.txt"
