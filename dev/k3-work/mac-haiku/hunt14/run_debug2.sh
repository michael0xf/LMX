#!/bin/sh
# run_debug2.sh (mac-haiku, 26 December 2026): the second instrumented kernel build/mac-haiku/a705e (instrument_walk2.py) built by the generations
# on Mac with the clang of the a705c generations, then the eight paths once each (debug8.py, tag b); the intermediate generations are removed.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/a705c-gen/b/3/lmx build/mac-haiku/a705e build/mac-haiku/a705e-gen > build/mac-haiku/a705e-gen.log 2>&1
echo "generations exit $?"
tail -n 2 build/mac-haiku/a705e-gen.log
if [ -f build/mac-haiku/a705e-gen/b/3/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/debug8.py build/mac-haiku/a705e-gen/b/3/lmx b
fi
rm -rf build/mac-haiku/a705e-gen/a build/mac-haiku/a705e-gen/b/4
find build/mac-haiku/a705e-gen/b/3 -mindepth 1 -maxdepth 1 ! -name lmx ! -name lmx.lmx -exec rm -rf {} +
echo "debug job b done"
