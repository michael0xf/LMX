#!/usr/bin/env bash
# Compare both FreeDOS Full kits, boot each UI and check the 198 archives
# twice. The second link uses only files read back from a guest FAT16 disk.
set -euo pipefail
if [[ $# != 4 ]]; then echo 'usage: release.sh HEADERS_DIR OUTPUT GRAPHICS.zip TERMINAL.zip' >&2; exit 2; fi
headers=$1
out=$2
shift 2
here=tools/full/dos/clients
mkdir -p "$out"
python3 -B tools/full/verify_freedos.py "$@" >"$out/inventory.json"
python3 -Bu "$here/launch.py" --output "$out/screens" "$@"
for archive in "$@"; do
    file=${archive##*/}
    for mode in direct fat16; do
        opts=()
        if [[ $mode == fat16 ]]; then opts+=(--fat16); fi
        echo "Checking $file ($mode)"
        sh "$here/check.sh" "$archive" "$headers" "$out/$file/$mode" "${opts[@]}"
    done
done
