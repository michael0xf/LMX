"""Connect local NT cmd to the normal interactive job and VT screen."""
from pathlib import Path
import sys

# A bare cmd selects a persistent terminal. Keep cmd /c and other commands
# on the existing non-interactive path. Do not route arbitrary text to a shell.
path = Path(sys.argv[1]) / 'window.lm2'
source = path.read_text()
original = r'launched :int program\start(p s 0)'
if source.count(original) != 1:
    raise SystemExit('Unexpected Commander command entry point')
source = source.replace(original, r'''interactive :int c.strcasecmp(s "cmd") = 0 || c.strcasecmp(s "cmd.exe") = 0
                    launched :int program\start(p s interactive)''')

# The plain-text fallback loses the foreground/background of every cell.
# Leave history, SSH and non-PTY jobs on their existing output path.
original = r'                    NcConsole\line\put(y + 1 0 w 3 NcSessions\screen\line(id y))'
if source.count(original) != 1:
    raise SystemExit('Unexpected local terminal paint path')
path.write_text(source.replace(original, r'''                    if: NcSessions\localRow\paint(id y w) = 0
                        NcConsole\line\put(y + 1 0 w 3 NcSessions\screen\line(id y))'''))

path = path.with_name('sessions.lm2')
source = path.read_text()
if source.count('\n    screen:\n') != 1:
    raise SystemExit('Unexpected session book')
path.write_text('include: "<port_machine_term.h>"\n' + source.replace('\n    screen:\n', r'''
    localRow:
        id :int
        row :int
        width :int
        return: int
        paint:
            record :@Job NcSessions\slots\find(id)
            if: record = 0 || record\vt = 0 || record\ssh != 0 || row < 0 || row >= record\height
                return: 0
            return: c.nc_rt_row((cast: (@c.VTerm) record\vt) row (row + 1) 0 width)
    screen:
'''))
