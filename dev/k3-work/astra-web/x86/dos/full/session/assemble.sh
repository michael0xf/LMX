#!/bin/sh
# Called once, after the common layer has staged the native Commander.
set -eu
python3 - "$1" <<'PY'
from pathlib import Path
import sys
modules = Path(sys.argv[1])
p = modules / "tools_ui.lm2"
source = p.read_text()
i = source.index(r'                if: c.nc_apps_mac && c.S_ISDIR')
j = source.index('            return: 0\n    applications:', i)
source = source[:i] + r'''                if: c.S_ISREG(info\st_mode) = 0 || c.nc_dos_ext(extension) = 0 || extension = name
                    continue
                if: catalogue\has(shelf path + relative)
                    continue
                extension[0] := 0
                if: collect\add(shelf path + relative name "" path @info)
                    return: 1
''' + source[j:]
i = source.index("            if: c.nc_apps_android\n", source.index("        discover:"))
j = source.index("    row:\n", i)
source = source[:i] + r'''            while: i < 64
                if: c.nc_apps_folder(i @path[0] 8192) && applications\scan(shelf @path[0]) < 0
                    return: 0
                i += 1
            return: 1
''' + source[j:]
p.write_text(source.replace('c.nc_apps_windows', 'c.nc_apps_dos'))
p = modules / 'sessions.lm2'
# DOS lends the full screen to interactive programs while they run.
source = p.read_text()
# The Win32 child now supplies its own non-ConPTY fallback. DOS hands the
# screen to COMMAND.COM and restores it in nc_dos_run for every tty job.
begin = source.index('            if: tty && c.nc_conpty_available() = 0\n')
end = source.index('            if: direct = 2\n', begin)
source = source[:begin] + source[end:]
assert 'nc_dos_local_shell(' not in source and 'c.nc_dos_spawn(' in source
p.write_text(source)
p = modules / 'script.lm2'
# Child DJGPP startup may reopen descriptor 0 in DOS text mode.
source = p.read_text()
i = source.index("        snapshot:\n") + len("        snapshot:\n")
source = source[:i] + """            if: c.setmode(0 c.O_BINARY) < 0
                return: 2
""" + source[i:]
p.write_text(source)
PY
