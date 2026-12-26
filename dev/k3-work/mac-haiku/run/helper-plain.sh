#!/bin/sh
# helper's width script (dev/k3-work/helper/width/run-width.sh) on my generation 3 of kernel 221 (the plain join, = 18faae8e54). From the repository root.
G3="$PWD/build/mac-haiku/join221a/plain/gen/b/3"
OUT="$PWD/build/mac-haiku/width/helper-run-plain"
sh dev/k3-work/helper/width/run-width.sh "$G3" "$OUT"
