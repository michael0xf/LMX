#!/bin/sh
# run_fix224.sh (mac-haiku, 27 December 2026): opus's advance fix over the clean 224 kernel (a705c, which is a705e6c4e): the copy build/mac-haiku/a705p,
# the three-part patch (apply_advance_fix.py), ONE generation with the tool of a705e6c4e (a705c-gen), then the checks on the patched tool.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
rm -rf build/mac-haiku/a705p && cp -R build/mac-haiku/a705c build/mac-haiku/a705p
python3 -B dev/k3-work/mac-haiku/hunt14/apply_advance_fix.py build/mac-haiku/a705p/kernel || { echo "the patch did not apply"; exit 1; }
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/hunt14/one_generation.py build/mac-haiku/a705c-gen/b/3/lmx build/mac-haiku/a705p build/mac-haiku/a705p-gen > build/mac-haiku/a705p-gen.log 2>&1
echo "one generation exit $?"
if [ -f build/mac-haiku/a705p-gen/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/fix_check.py build/mac-haiku/a705p-gen/lmx fix224
fi
rm -rf build/mac-haiku/a705p-gen/a build/mac-haiku/a705p-gen/b
echo "fix224 job done"
