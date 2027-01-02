#!/usr/bin/env bash
# Build the units that need their own configure step. check.py verifies
# these archives and compiles the rest from the collection's CMake graph.
set -euo pipefail
work=${1:?absolute directory holding bare/recipe}
[[ "$work" == /* ]]
here=tools/full/dos
dos=dev/k3-work/astra-web/x86/dos
export DOS_CC="$CC" DOS_AR="$AR" PYTHONDONTWRITEBYTECODE=1
sh "$dos/full/watt.sh" "${WATT_TAR_GZ:?prepare the FreeDOS SDK first}" "$work/watt"
for step in build sdl sokol; do
    bash "$here/threads/$step.sh" "$work/thrlib"
done
sh "$here/support/build.sh" "$work/support"
sh "$here/data.sh" "$work/data"
options=()
if [[ -n ${OPENSSL_TAR_GZ:-} ]]; then options+=(--openssl "$OPENSSL_TAR_GZ"); fi
python3 -B "$here/net/build.py" "$work/netlib" "$work/watt" "${options[@]}"
python3 -B "$here/postgres.py" "$work/pg" "$work/watt" "$work/thrlib" "$work/netlib"
python3 -B "$here/science.py" "$work/science"
python3 -B "$here/pnetcdf.py" "$work/mpi"
