"""Check workspace documents in an NC_SDL_CHECK=1 build.

python3 -B tests/state_sdl.py /path/to/lmx
"""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from navigation_sdl import buttons
from orientation_sdl import hit, viewport


def applications_highlight(ui, active):
    # Check the actual top strip. The current directory alone cannot
    # distinguish a shortcut invoked from the menu from a normal folder.
    menu = ui.frame().splitlines()[1]
    view = viewport(ui)
    x = (menu.index('Applications') + len('Applications') // 2) * view.cw
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    stride = (width * bits + 31) // 32 * 4
    assert width == view.canvas_width
    # Sample the face inside the inset, above and below the centred label.
    for y in (view.ch // 4, 2 * view.ch - 1 - view.ch // 4):
        offset = start + (height - 1 - y if height > 0 else y) * stride + x * (bits // 8)
        colour = int.from_bytes(bmp[offset:offset+3], 'little')
        assert colour == (0xffff55 if active else 0x00aaaa), (y, hex(colour))


def idle_line(frame):
    return frame.splitlines()[2].split() == ['>', 'Ctrl+Tab', 'Controls']


def follow_right(ui, branch, label):
    # Applications also appears in the left title on the same row. Touch
    # the exact right-hand visit, scrolling the physical viewport if needed.
    rows = ui.frame().splitlines()
    view = viewport(ui)
    row, = [i for i, line in enumerate(rows) if branch in line]
    col = rows[row].index(branch) + branch.index(label)
    assert col * view.cw >= view.canvas_width // 2, rows[row]
    hit(ui, (2 * col + len(label)) * view.cw // 2, row * view.ch + view.ch // 2)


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
        assert ui.wait('> abc', 5).splitlines()[2] == '> abc'
        ui.event('Escape')
        ui.event('Escape')
        assert idle_line(ui.wait('Base64.link', 5))
        applications_highlight(ui, False)
    finally:
        ui.close()
    first = auto.read_text()
    assert first.count('visit(key("ROOTS")') == 1
    left, right = [line for line in first.splitlines() if line.startswith('panel:')]
    assert 'name("left")' in left and '/data/app")' in left
    assert 'name("right")' in right and 'view("roots")' in right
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
        branch = 'Все корни > Приложения'
        assert branch in ui.wait('Base64.link', 5, occurrences=2)
        applications_highlight(ui, True)
        ui.event('Escape')
        assert branch in ui.wait('Local /', 5)
        applications_highlight(ui, False)
    finally:
        ui.close()
    # A restored forward visit must keep both the target and the
    # Applications shortcut's return point, even after a rotation.
    saved_roots = auto.read_text()
    assert 'current("0") visit(key("ROOTS")' in saved_roots, saved_roots
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        assert branch in ui.wait('Local /', 5)
        ui.event('portrait')
        follow_right(ui, branch, 'Приложения')
        ui.wait('Base64.link', 5, occurrences=2)
        applications_highlight(ui, True)
        follow_right(ui, branch, 'Все корни')
        assert branch in ui.wait('Local /', 5)
        applications_highlight(ui, False)
        # The local root is an actual row. Following a different entry
        # from this point must replace just the old Applications suffix.
        ui.event('Home')
        ui.event('Return')
        frame = ui.wait('Все корни > /', 5)
        assert branch not in frame and 'Base64.link' in frame, frame
        ui.event('Return')
        assert 'Все корни > /' in ui.wait('Local /', 5)
    finally:
        ui.close()
    right = auto.read_text().split('name("right")')[-1]
    assert 'visit(key("ROOTS")' in right and '/data/app")' not in right, right

    # A disappearing underlying volume must not hide Roots. An
    # unavailable opposite directory falls back to its own default.
    missing = root / 'removed-volume'
    auto.write_text(f'{marker}panel: name("left") directory("{missing}") view("files")\n'
                    f'panel: name("right") directory("{missing}") view("roots")\n')
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        frame = ui.wait('Local /', 8)
        assert 'Base64.link' in frame and 'removed-volume' not in frame, frame
    finally:
        ui.close()

    # Exercise the Android-only migration with an unavailable old
    # Download path. A new workspace of the same shape is intentional.
    legacy = (f'{marker}active: "1"\nexpanded: "1"\n'
              'panel: name("left") directory("/storage/emulated/9090/Download") view("files")\n'
              f'panel: name("right") directory("{root / "data/app"}") view("files")\n')
    auto.write_text(legacy)
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='', LMX_SDL_ANDROID_STATE='1')
    try:
        frame = ui.wait('Local /', 8)
        assert 'Base64.link' in frame, frame
        ui.event('portrait')
        frame = ui.frame()
        view = viewport(ui)
        mid = view.canvas_width // (2 * view.cw)
        assert any('Base64.link' in row[:mid] for row in frame.splitlines()), frame
        assert any('Local /' in row[mid:] for row in frame.splitlines()), frame
    finally:
        ui.close()
    recovered = auto.read_text()
    assert 'trailVersion: "1"' in recovered and 'expanded: "0"' in recovered
    assert 'name("right")' in recovered and 'view("roots")' in recovered
    auto.write_text(legacy + 'trailVersion: "1"\n')
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='', LMX_SDL_ANDROID_STATE='1')
    try:
        assert 'Local /' not in ui.wait('Base64.link', 8)
    finally:
        ui.close()
    assert 'expanded: "1"' in auto.read_text()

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
        ui.event('columns 100')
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
        # A 40% split restores at column 32 on the default 80-cell canvas.
        # Changing the window alone keeps it there. Changing the logical
        # width to 110 columns moves the notebook to column 44.
        assert buttons(ui, 1)[1][0] == 32
        ui.event('resize 1100 720')
        assert buttons(ui, 1)[1][0] == 32
        ui.event('columns 110')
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
