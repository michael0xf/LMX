#!/bin/bash
# Refresh seed/ (the C snapshot that starts the L2 build chain; seed/README.md) from an accepted full s5 build.
# Opus, 4 Dec 2026 (the author's rule: the C snapshot of the kernel is in git, nothing else of build2/ is).
# K19, 5 Dec 2026: ONE entry for both targets. On the acceptance machine (the Linux host) the target is the
# linux seed by default (LMX_SEED_TARGET overrides): `bash tools/seed_refresh.sh STAGE_LABEL` takes the
# accepted FULL-build stage build2/opus-lw/stage-STAGE_LABEL with the usual stage names, and the seed's
# base stage and PRODUCTS.tsv come from the same stage (the linux seed holds no rt0/).
#
#   bash tools/seed_refresh.sh STAGE_LABEL [--stage DIR] [--base-stage DIR]
#
# STAGE_LABEL names the accepted build: its stage is build2/opus-lw/stage-STAGE_LABEL (--stage overrides); the win target
# takes the base stage build2/opus-s3/stage-s3-01 (--base-stage overrides) and the rt0 stage. From the stage it takes the
# generated C of the frontend, the L1 backend, libc glue, runtime and tool and the stage headers they include; from the
# base stage the input files that git does not hold unchanged. It rewrites seed/ (c, headers, base, PRODUCTS.tsv,
# MANIFEST.tsv) and nothing else. Then compile it once with tools/build_from_seed.sh --label NAME and commit seed/.
set -u
if [[ $# -lt 1 || $1 == -* ]]; then
  echo "usage: bash tools/seed_refresh.sh STAGE_LABEL [--stage DIR] [--base-stage DIR]" >&2; exit 2
fi
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# The python of the host (python3 on Linux, python on Windows) -- the rule of tools/build_from_seed.sh.
# The interpreter that actually runs (see build_from_seed.sh: the Windows python3 may be a
# foreign broken one).
PYBIN=
for _c in python3 python; do
  if command -v "$_c" >/dev/null 2>&1 && "$_c" -I -B -c pass >/dev/null 2>&1; then PYBIN=$(command -v "$_c"); break; fi
done
[ -n "$PYBIN" ] || { echo "SEED-REFRESH-REFUSED: no python" >&2; exit 6; }
"$PYBIN" -I -B "$HERE/seed_tool.py" refresh "$@" || exit $?
"$PYBIN" -I -B "$HERE/seed_tool.py" verify || exit $?
echo "seed refreshed; next: bash tools/build_from_seed.sh --label ${1}-check, then the commit of seed/ (tools/check_docs.py after git add)"
