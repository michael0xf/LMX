"""Check workspace documents in an NC_SDL_CHECK=1 build.

python3 -B tests/state_sdl.py /path/to/lmx
"""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from navigation_sdl import buttons


def applications_highlight(ui, active):
    # Check the actual top strip. The current directory alone cannot
    # distinguish a shortcut invoked from the menu from a normal folder.
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    stride = (width * bits + 31) // 32 * 4
    offset = start + (height - 1 if height > 0 else 0) * stride + (width // 2) * (bits // 8)
    colour = int.from_bytes(bmp[offset:offset+3], 'little')
    assert colour == (0xffff55 if active else 0x00aaaa), hex(colour)


def idle_line(frame):
    return frame.splitlines()[1].split() == ['>', 'Ctrl+Tab', 'Controls']


def check(exe, root):
    for name in ('Left', 'Right', 'Другая'):
        (root / name).mkdir()
    (root / 'Другая/after.txt').write_text('After')
    (root / 'Right/before.txt').write_text('Before')
    auto = root / 'data/lastState.lmx'
    home = root / 'Left'
    copy = home / 'copy.lmx'
    bad = home / 'broken.LMX'
    large = home / 'large.lmx'
    note = 'Учебная заметка'
    marker = 'workspace: "LMX Commander"\n'

    def document(folder):
        return (f'{marker}unknown: "Extra"\nnote: "{note}"\n'
                f'panel: name("left") directory("{folder}") file("copy.lmx")\n'
                f'panel: name("right") directory("{root / "Right"}") view("notes")\n')

    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        frame = ui.wait('Base64.link', 10)
        assert 'Roots' in frame and idle_line(frame), frame
        applications_highlight(ui, False)
        ui.send('abc')
        assert ui.wait('> abc', 5).splitlines()[1] == '> abc'
        ui.event('Escape')
        ui.event('Escape')
        assert idle_line(ui.wait('Base64.link', 5))
        applications_highlight(ui, False)
    finally:
        ui.close()
    first = auto.read_text()
    assert first.startswith(marker) and 'view("files")' in first and 'view("roots")' in first
    assert 'origin(' not in first and 'view("applications")' not in first
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        assert 'Roots' in ui.wait('Base64.link', 10)
        applications_highlight(ui, False)
        ui.event('Alt+Y')
        applications_highlight(ui, True)
        ui.event('Ctrl+R')
        applications_highlight(ui, True)
        tap(ui, 'Applications')
        applications_highlight(ui, False)
        ui.wait('Base64.link', 5)
    finally:
        ui.close()
    assert auto.read_text() == first
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        ui.wait('Roots', 10)
        ui.event('Tab')
        ui.event('Alt+Y')
        assert 'Roots' not in ui.frame()
        applications_highlight(ui, True)
        ui.event('Escape')
        ui.wait('Roots', 5)
        applications_highlight(ui, False)
    finally:
        ui.close()

    copy.write_text(document(root / 'Другая'))
    bad.write_text(marker + 'panel: name("left") directory("/this-directory-does-not-exist")\n')
    large.write_text(marker + '# ' + 'x' * (1024 * 1024))
    auto.write_text(document(home))
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        frame = ui.wait('copy.lmx', 10)
        assert frame.count(note) == 1 and idle_line(frame), frame
        ui.event('Up')
        ui.event('Return')
        frame = ui.wait('Не удалось открыть каталоги сеанса', 5)
        assert 'Terminal' not in frame and 'copy.lmx' in frame, frame
        ui.event('Down')
        ui.event('Return')
        frame = ui.wait('after.txt', 5)
        assert frame.count(note) == 1 and idle_line(frame), frame
        ui.event('resize 1000 720')
        ui.event('divider 40')
        # The notebook starts at the divider, without a file-frame inset.
        assert buttons(ui, 1)[1][0] == 40
    finally:
        ui.close()
    saved = auto.read_text()
    assert saved.count(note) == 1 and str(root / 'Другая') in saved
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        assert ui.wait('after.txt', 10).count(note) == 1
        # A workspace stores a proportion, independent of window width.
        ui.event('resize 1100 720')
        assert buttons(ui, 1)[1][0] == 44
    finally:
        ui.close()
    # Explicit panel paths bypass automatic restore and automatic saving.
    saved = auto.read_bytes()
    ui = Sdl(exe, root)
    try:
        frame = ui.wait('copy.lmx', 10)
        assert 'before.txt' in frame, frame
        tap(ui, 'large.lmx')
        frame = ui.wait('больше 1 МиБ', 5)
        assert 'copy.lmx' in frame and 'before.txt' in frame, frame
        tap(ui, 'copy.lmx')
        frame = ui.wait('after.txt', 5)
        assert frame.count(note) == 1 and 'before.txt' not in frame, frame
    finally:
        ui.close()
    assert auto.read_bytes() == saved


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as temp:
        check(Path(sys.argv[1]).resolve(), Path(temp))
    print('Session autosave, split ratio, restore, copied documents, Enter and click OK')
