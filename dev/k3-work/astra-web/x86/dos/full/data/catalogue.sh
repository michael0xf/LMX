#!/bin/sh
# Build the application catalogue on the host, including cross-builds.
set -eu
[ "$#" = 3 ] || { echo "usage: catalogue.sh HOST_TOOL PRODUCT_DIR OUT" >&2; exit 2; }
root=$(cd "$(dirname "$0")/../../../../../../.." && pwd)
ulimit -s 65536
mkdir -p "$3"
tmp=$(mktemp -d "$3/.catalogue.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
CC=${HOSTCC:-gcc} sh "$root/docs/com.mtk.map/http/network/kit/catalogue.sh" "$1" "$2" "$tmp/LMX.DB"
python3 - "$tmp/LMX.DB" <<'PY'
import sqlite3
import sys
db = sqlite3.connect(sys.argv[1])
if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
    sys.exit("Invalid LMX catalogue")
if db.execute("PRAGMA application_id").fetchone()[0] != int.from_bytes(b"LMXD", "big"):
    sys.exit("Missing catalogue identifier")
db.close()
PY
mv -f "$tmp/LMX.DB" "$3/LMX.DB"
