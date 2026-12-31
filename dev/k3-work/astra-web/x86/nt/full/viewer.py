"""Attach the upstream picture viewer, without the SDL paint and math tools."""
import subprocess
import sys
from pathlib import Path

gui, modules = map(Path, sys.argv[1:])
window = modules / 'window.lm2'
rules = (gui / 'picture.awk').read_text()
# Keep the hooks for opening, closing, drawing, keys and read-only input.
end = rules.index('section=="document:" && $0==')
rules = rules[:end] + '''
{ print }
END {if (opened!=1 || closed!=1 || pressed!=1 || painted!=1 || editImage!=1) exit 2}
'''
code = subprocess.run(['awk', '-f', '-', window], input=rules, text=True,
                      stdout=subprocess.PIPE, check=True).stdout
viewer = (gui / 'picture.lm2').read_text()
edit = r'return: NcPaint.start\edit(0)'
if viewer.count(edit) != 1:
    sys.exit('Unexpected Commander picture controls')
viewer = viewer.replace(edit, 'return: 1').replace('F4 Paint  ', '')
window.write_text(code + viewer)
