#!/bin/sh
# run_cast226.sh (mac-haiku, 26 December 2026): opus's order: haiku's cast226 laid over the 224 kernel (build/mac-haiku/k224c, patched by
# cast226/1-cast-key.py), ONE generation with the 224 tool, then the cast tests on that tool (the result table cast-test-224c.tsv).
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/hunt14/one_generation.py build/mac-haiku/join224-full/base-gen/b/3/lmx build/mac-haiku/k224c build/mac-haiku/k224c-gen1 > build/mac-haiku/k224c-gen1.log 2>&1
echo "one generation exit $?"
if [ -f build/mac-haiku/k224c-gen1/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/cast_variants.py build/mac-haiku/k224c-gen1/lmx -224c
fi
echo "cast226 job done"
