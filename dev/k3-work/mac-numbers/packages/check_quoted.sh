#!/bin/sh
# check_quoted.sh TOOL ROOT OUT — a folder named by a text in `packages:` is read (`"modules/db"`, the Structure `db`), and a folder that is not there is refused in words; the tool never crashes.
# No row of the acceptance table can ask it: prepare_case writes the `packages:` line itself. TOOL an LMX tool, ROOT a checkout with the unwrapped libraries, OUT a new folder
set -u
T=$1; ROOT=$2; O=$3
[ ! -e "$O" ] || exit 2
mkdir -p "$O/src/modules/db" "$O/src/kernel" "$O/quoted" "$O/number" || exit 2
cp "$ROOT"/lmx-dev/kernel-3/kernel/*.lm2 "$O/src/kernel/" && cp "$ROOT/lmx-dev/libraries/db/db.lm2" "$O/src/modules/db/" || exit 2
printf 'P:\n    return: int\n    run:\n        return: db.sqlite\\code\\ok()\n' > "$O/src/modules/p.lm2"
printf 'P.run()\n' > "$O/src/program.lm2"
recipe() { printf 'recipe:\n    components: kernel\n    packages: modules %s\n    product: "lmx.c"\n    checks:\n' "$1" > "$O/src/recipe.lm2"; }
recipe '"modules/db"'
"$T" "$O/src/recipe.lm2" "$O/src" "$O/src/program.lm2" "$O/quoted" > "$O/quoted.out" 2>&1
a=$?
recipe '"no/such"'
"$T" "$O/src/recipe.lm2" "$O/src" "$O/src/program.lm2" "$O/number" > "$O/number.out" 2>&1
b=$?
if [ $a = 0 ] && [ $b = 8 ] && grep -q 'is not read' "$O/number.out"; then echo "quoted: PASS"; else echo "quoted: FAIL (quoted exit $a, number exit $b)"; grep -v 'bytes taken' "$O/quoted.out" "$O/number.out" | tail -6; exit 1; fi
