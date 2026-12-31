#!/bin/sh
set -eu
[ "$#" = 2 ] || { echo 'usage: package.sh OUT_DIR ARCHIVE.zip' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
python3 - "$here" "$1" "$2" <<'PY'
from pathlib import Path
import sys, re
from zipfile import ZipFile, ZIP_DEFLATED
here, out, archive = map(Path, sys.argv[1:])
entries = {"README.MD": here/"README.md", "NOTICES.TXT": out/"NOTICES.TXT",
           "LICENSE.TXT": here.parents[5]/"LICENSE", "FONT.TXT": here/"screen/FONT.TXT"}
for display in ("terminal", "graphics"):
    for suffix in ("EXE", "LMX", "DB"):
        name = "LMX." + suffix
        entries[display.upper()+"/"+name] = out/display/name
for suffix in ("LMX", "DB"):
    if entries["TERMINAL/LMX."+suffix].read_bytes()!=entries["GRAPHICS/LMX."+suffix].read_bytes():
        sys.exit("Mismatched "+suffix)
for source in entries.values():
    if not source.is_file() or not source.stat().st_size:
        sys.exit("Missing "+str(source))
with ZipFile(archive, "x", ZIP_DEFLATED, compresslevel=9) as package:
    for member, source in entries.items():
        if member=="README.MD":
            # Keep links to build scripts and component docs usable in the zip.
            def link(m):
                target=(here/m.group(1)).resolve().relative_to(here.parents[5])
                return "](https://github.com/michael0xf/LMX/blob/main/"+target.as_posix()+")"
            text = source.read_text().replace(
                "Установите DPMI-хост,\n   например CWSDPMI.",
                "CWSDPMI уже встроен в LMX.EXE.")
            package.writestr(member,re.sub(r"\]\(([^:()]+)\)",link,text))
        else:
            package.write(source, member)
with ZipFile(archive) as package:
    if package.testzip() is not None:
        sys.exit("Archive check failed")
PY
