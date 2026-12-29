#!/bin/bash
# gen-t234.sh: the folder of the Astra checks on mac's shared tree 234 (mac-haiku, 30 December 2026). It copies mac's tool and its sources
# (nothing is built here), adds the Astra programs and mac-opus's three programs to tests, and the tests of the prepared table that the tree lacks.
set -eu
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
T=$ROOT/build/mac/t234
PREP=/private/tmp/claude-501/s/431164140249/scratchpad/astra/work
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra2
if [ ! -x "$T/3/lmx" ] || [ ! -d "$T/sources/tests" ]; then echo "tree 234 is not there yet: $T (mac writes when the generations are equal)"; exit 1; fi
rm -rf "$W"; mkdir -p "$W/gen/3"
cp -c "$T/3/lmx" "$W/gen/3/lmx"
cp -c "$T/3/lmx.build" "$W/gen/3/lmx.build"
cp -cR "$T/sources" "$W/gen/sources"
TESTS="$W/gen/sources/tests"
for f in nested scalar pending models; do cp "$ROOT/lmx-dev/review/astra/collection/turns/$f.lm2" "$TESTS/turn_$f.lm2"; done
cp "$ROOT/lmx-dev/review/astra/collection/turns/idle-drop.lm2" "$TESTS/turn_idle_drop.lm2"
cp "$ROOT/dev/k3-work/texts/collect-turns/tests/"*.lm2 "$TESTS/"
for f in "$PREP/tree/lmx-dev/kernel-3/tests/"*; do [ -e "$TESTS/$(basename "$f")" ] || cp "$f" "$TESTS/"; done
echo "generation folder ready: $W/gen (tests: $(ls "$TESTS" | wc -l | tr -d ' ') files)"
