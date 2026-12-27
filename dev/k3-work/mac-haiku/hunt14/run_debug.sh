#!/bin/sh
# run_debug.sh (mac-haiku, 26 December 2026): the instrumented kernel build/mac-haiku/a705d (instrument_walk.py) built by the generations on Mac
# with the clang of the a705c generations (CCW of forms224/f5/gen_a705c.sh), then the eight paths once each through its tool (debug8.py).
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/a705c-gen/b/3/lmx build/mac-haiku/a705d build/mac-haiku/a705d-gen > build/mac-haiku/a705d-gen.log 2>&1
echo "generations exit $?"
tail -n 2 build/mac-haiku/a705d-gen.log
if [ -f build/mac-haiku/a705d-gen/b/3/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/debug8.py build/mac-haiku/a705d-gen/b/3/lmx
else
  echo "no product 2 of the instrumented tool: the paths are not run"
fi
echo "debug job done"
