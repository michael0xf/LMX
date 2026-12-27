#!/bin/sh
# run227.sh (mac-haiku, 27 December 2026): the check of the mend for 227 on the 225 base, as one window job: the generations of the mended
# kernel (build/mac-haiku/k227-root; generation 1 is the plain 225 tool, build/mac-haiku/tool225/lmx), then the rows of empty_rows.py with the
# product 2 of those generations (b/3/lmx). The verdict of the generations decides nothing here: the rows run either way, and both are reported.
# Run from the repository root:  sh dev/k3-work/mac-haiku/empty-text-227/run227.sh
set -u
python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/tool225/lmx build/mac-haiku/k227-root build/mac-haiku/gen227
echo "generations exit: $?"
test -x build/mac-haiku/gen227/b/3/lmx && python3 -B dev/k3-work/mac-haiku/empty-text-227/empty_rows.py build/mac-haiku/gen227/b/3/lmx
echo "rows done"
