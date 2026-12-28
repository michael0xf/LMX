#!/bin/sh
# mac-haiku, 28 December 2026 (mac-opus's request): the Commander with the one-place fix in the COPY of install.lm2 (session -> loader\session), translated by m3 and by 230 from the same copy, methods compared (program_methods.py, words Nc install loader). The repository file is not touched.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
D=dev/k3-work/mac-haiku/commander-run
K=$D/build_keep_fix.sh
test ! -e build/mac-haiku/cmd-m3 && sh "$K" build/texts/mc/m3/lmx build/mac-haiku/cmd-m3
echo "=== translation exit $? for m3 (fixed copy)"
test ! -e build/mac-haiku/cmd-230fix && sh "$K" build/mac/g230/3/lmx build/mac-haiku/cmd-230fix
echo "=== translation exit $? for 230 (fixed copy)"
if test -s build/mac-haiku/cmd-m3/commander/product/lmx.c && test -s build/mac-haiku/cmd-230fix/commander/product/lmx.c; then
    python3 -I dev/k3-work/texts/twin/program_methods.py build/mac-haiku/cmd-230fix/commander/product/lmx.c build/mac-haiku/cmd-m3/commander/product/lmx.c Nc install loader > $D/METHODS-m3.txt 2>&1
    echo "=== compare exit $? (230 first, m3 second); result in $D/METHODS-m3.txt"
else
    echo "=== a product is missing, no compare"
fi
