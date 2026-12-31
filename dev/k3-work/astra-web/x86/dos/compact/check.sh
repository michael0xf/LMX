#!/bin/sh
# Invoke the same CLI in the standalone loader or either interactive package.
set -eu
[ "$#" = 1 ] || { echo "usage: check.sh PATH_TO_LMX.EXE" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
lib=$(cd "$here/../../../../../../lmx-dev/libraries" && pwd)
boot=$here/../threads/boot.sh
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export MEM=${MEM:-256} TIMEOUT=${TIMEOUT:-550} NOISE_SYS= NE2000_COM=
unset DOS_RESULT
cp "$1" "$work/LMX.EXE"
python3 - "$work/LMX.EXE" "$lib/install" <<'END'
from pathlib import Path
import sys
image, library = map(Path, sys.argv[1:])
exe = image.read_bytes()
if (library / "modules.v2.lmx").read_bytes() not in exe or (library / "modules.v2.pub").read_bytes().strip() not in exe:
    raise SystemExit("Loader does not contain this release's signed catalogue and public key.")
END
run() {
    command=$1
    shift
    sh "$boot" "$command" "$work/LMX.EXE" "$@" >"$work/log" || { cat "$work/log"; exit 1; }
    cat "$work/log"
}
run "lmx check"
grep -q 'OK: embedded graph, signed list .*target freedos-i386' "$work/log"
# The guest stores the signed list under an unambiguous FAT filename.
export DOS_RESULT=DATA/MODULES/MODULES2.LMX
run "lmx install list"
tail -c "$(wc -c <"$lib/install/modules.v2.lmx")" "$work/log" >"$work/cache"
cmp "$work/cache" "$lib/install/modules.v2.lmx"
unset DOS_RESULT
grep -q '^toy 1  lmx  any  [0-9][0-9]* bytes  MIT' "$work/log"

# FAT uses the first eight characters for the 'libraries' component of
# the signed toy path. Never rewrite the path in the signed list.
toy="$work/LMX-DEV/LIBRARIE/TOY"
mkdir -p "$toy"
cp "$lib/toy/toy.lm2" "$toy/TOY.LM2"
export DOS_RESULT=DATA/MODULES/TOY@1/TOY.LM2
run "lmx install add toy 1 --from . --yes" "$work/LMX-DEV"
grep -q '^Installed toy 1 at ' "$work/log"
tail -c "$(wc -c <"$toy/TOY.LM2")" "$work/log" >"$work/installed"
cmp "$work/installed" "$toy/TOY.LM2"
