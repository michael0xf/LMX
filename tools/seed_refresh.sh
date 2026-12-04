#!/bin/bash
# Refresh seed/ (the C snapshot that starts the L2 build chain; seed/README.md) from an accepted full s5 build.
# Opus, 4 Dec 2026 (the author's rule: the C snapshot of the kernel is in git, nothing else of build2/ is).
#
#   bash tools/seed_refresh.sh STAGE_LABEL [--stage DIR] [--base-stage DIR]
#
# STAGE_LABEL names the accepted build: its stage is build2/opus-lw/stage-STAGE_LABEL (--stage overrides), the base stage is
# build2/opus-s3/stage-s3-01 (--base-stage overrides). From the stage it takes the generated C of the frontend, the L1
# backend, libc glue, runtime and tool and the stage headers they include; from the base stage the input files that git does
# not hold unchanged. It rewrites seed/ (c, headers, base, PRODUCTS.tsv, MANIFEST.tsv) and nothing else, reads build2/ and
# changes nothing there. Then compile it once with tools/build_from_seed.sh --label NAME and commit seed/.
set -u
if [[ $# -lt 1 || $1 == -* ]]; then
  echo "usage: bash tools/seed_refresh.sh STAGE_LABEL [--stage DIR] [--base-stage DIR]" >&2; exit 2
fi
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
python -I -B "$HERE/seed_tool.py" refresh "$@" || exit $?
python -I -B "$HERE/seed_tool.py" verify || exit $?
echo "seed refreshed; next: bash tools/build_from_seed.sh --label ${1}-check, then git add seed && git commit"
