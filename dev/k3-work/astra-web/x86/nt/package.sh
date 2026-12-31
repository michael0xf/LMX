#!/bin/sh
# Build one panels translation and package each NT subsystem with its own graph.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh package.sh NEW_OUTPUT_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
x=$(cd "$here/.." && pwd)
export LC_ALL=C
export CC=${NT_CC:-i686-w64-mingw32-gcc-win32}
ulimit -s 65536
mkdir "$1"
out=$(cd "$1" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$x/core.sh" "$work"
sh "$x/panels/generate.sh" "$work/host/lmx" "$work/src"
for kind in gui terminal; do
    NT_FRONTEND=$kind sh "$here/build.sh" "$work/src/lmx.c" "$work/$kind"
    cmp "$work/src/lmx.lmx" "$work/$kind/lmx.lmx"
done
python3 - "$work" "$out" <<'PY'
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

work, out = map(Path, argv[1:])
files = ("lmx.exe", "lmx.lmx")
checks = []
for kind, name in (("gui", "gdi"), ("terminal", "console")):
    payload = {f: (work / kind / f).read_bytes() for f in files}
    dest = out / ("lmx-commander-nt4-x86-" + name + ".zip")
    with ZipFile(dest, "x", allowZip64=False) as z:
        for f, data in payload.items():
            # Fixed DOS timestamp, order and attributes, no paths from the builder.
            entry = ZipInfo(f, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 0
            entry.external_attr = 0x20
            z.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(dest) as z:
        if z.namelist() != list(files) or any(not b or z.read(f) != b for f, b in payload.items()):
            raise SystemExit("ZIP verification failed: " + dest.name)
    checks.append(sha256(dest.read_bytes()).hexdigest() + "  " + dest.name)
(out / "SHA256SUMS").write_text("\n".join(checks) + "\n", encoding="ascii")
PY
cd "$out"
sha256sum -c SHA256SUMS
cat SHA256SUMS
