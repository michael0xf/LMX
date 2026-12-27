#!/bin/sh
# run_debug2.sh (mac-haiku, 26 December 2026): the third instrumented kernel build/mac-haiku/a705f (instrument_walk3.py) built by the generations
# on Mac with the clang of the a705c generations, then the eight paths once each (debug8.py, tag c); the intermediate generations are removed.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/a705c-gen/b/3/lmx build/mac-haiku/a705f build/mac-haiku/a705f-gen > build/mac-haiku/a705f-gen.log 2>&1
echo "generations exit $?"
tail -n 2 build/mac-haiku/a705f-gen.log
if [ -f build/mac-haiku/a705f-gen/b/3/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/debug8.py build/mac-haiku/a705f-gen/b/3/lmx c
fi
rm -rf build/mac-haiku/a705f-gen/a build/mac-haiku/a705f-gen/b/4
find build/mac-haiku/a705f-gen/b/3 -mindepth 1 -maxdepth 1 ! -name lmx ! -name lmx.lmx -exec rm -rf {} +
echo "debug job c done"
