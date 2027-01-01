"""Attach Commander Paint and the viewer to the private NT graph."""
import subprocess
import sys
from pathlib import Path

gui, modules = map(Path, sys.argv[1:])
work = modules.parents[1]
window = modules / 'window.lm2'
rules = (gui / 'picture.awk').read_text()
# Use upstream document/reader hooks. Paint takes the whole NT window so
# that its two pixel views and toolbar fit even on a 640x480 desktop.
rules = rules[:rules.index('section=="tool:"')] + '''
{ print }
END {if (opened!=1 || closed!=1 || pressed!=1 || painted!=1 || editImage!=1 || enterPaint!=1) exit 2}
'''
code = subprocess.run(['awk', '-f', '-', window], input=rules, text=True,
                      stdout=subprocess.PIPE, check=True).stdout

def after(section, line, addition):
    global code
    start = code.index('\n    ' + section + ':\n')
    pos = code.index(line + '\n', start) + len(line) + 1
    code = code[:pos] + addition + code[pos:]

after('surface', r'            NcConsole\frame\begin()', r'''            if: c.nc_paint_active()
                return: NcPaint.screen\draw(w h)
''')
after('event', '        press:', r'''            if: k = 1205
                return: 1
            if: c.nc_paint_active() && k > 0
                if: k = 1201
                    return: 1
                return: NcPaint.key\press(k)
''')
after('tool', '        choose:', r'''            if: c.nt_gdi() && c.strcmp(key "PAINT") = 0
                return: NcPaint.menu\open(p)
''')
viewer = (gui / 'picture.lm2').read_text()
move = '                c.nc_picture_move(k)'
if viewer.count(move) != 1:
    sys.exit('Unexpected picture key handler')
viewer = viewer.replace(move, """                if: k = 2000
                    text :@char NcConsole\\text\\key()
                    if: text[0] = 32
                        k := 32
                c.nc_picture_move(k)""")
window.write_text(code + viewer)
paint = (gui / 'paint.lm2').read_text()
# The NT toolbar uses the editor's own cell hit testing, not SDL buttons.
button = r'                return: NcChild.button\paint(col row (edge - col) 34 caption)'
if paint.count(button) != 1:
    sys.exit('Unexpected NT Paint toolbar')
(modules / 'paint.lm2').write_text(paint.replace(button, r'''                NcConsole.line\put(row col (edge - col) 31 caption)
                return: 0'''))

# Keep a single lmx.lmx, selecting the menu at runtime in the PE host.
menus = (work / 'menus.lmx').read_bytes()
source = (gui.parents[1] / 'menus.lmx').read_bytes()
start = source.rindex(b'            item:\n', 0, source.index(b'key: "PAINT"'))
end = source.index(b'            item:\n', start + 1)
anchor = source[end:source.index(b'\n', source.index(b'key:', end)) + 1]
if menus.count(anchor) != 1:
    sys.exit('Unexpected NT application menu')
menus = menus.replace(anchor, source[start:end] + anchor)
with (work / 'assets.h').open('a') as header:
    header.write('\nstatic unsigned char nt_paint_menu[]={\n')
    for i in range(0, len(menus), 32):
        header.write(','.join(map(str, menus[i:i+32])) + ',\n')
    header.write('0};\n#define nc_menus_doc (nt_gdi()?nt_paint_menu:nc_menus_doc)\n')
