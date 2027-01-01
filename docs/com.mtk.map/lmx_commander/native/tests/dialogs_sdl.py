"""Exercise modal documents through the SDL event queue and rendered grid."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from keyboard_sdl import Sdl, cell_row, tap


def bounds(ui, message):
    ui.wait(message, 8)
    lines = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    top, = [i for i, line in enumerate(lines) if '╔' in line]
    bottom, = [i for i, line in enumerate(lines) if '╚' in line]
    left = cell_row(lines[top]).index('╔')
    right = cell_row(lines[top]).index('╗')
    assert '╚' == cell_row(lines[bottom])[left] and '╝' == cell_row(lines[bottom])[right], lines
    assert any(message in cell_row(line)[left:right+1] for line in lines[top:bottom+1]), lines
    return left, top, right + 1 - left, bottom + 1 - top


def sizes(ui):
    small = bounds(ui, 'Y Confirm')
    x, y, w, h = small
    assert x == 0 and y > 0 and w > 20, small
    # The two header rows are one hit target, for both size controls.
    ui.event(f'tap {x+w-3} {y}')
    panel = bounds(ui, 'Y Confirm')
    assert panel[:3] == small[:3] and panel[3] in (2*h-1, 2*h), (small, panel)
    ui.event(f'tap {x+w-3} {y+1}')
    full = bounds(ui, 'Y Confirm')
    assert full[:2] == (0, 0) and full[2] > w and full[3] > panel[3], full
    ui.event(f'tap {full[2]-3} 1')
    assert bounds(ui, 'Y Confirm') == panel
    ui.event(f'tap {x+w-7} {y}')
    assert bounds(ui, 'Y Confirm') == small
    ui.event(f'tap {x+w-3} {y}')
    assert bounds(ui, 'Y Confirm') == panel
    return small


def answer(ui, caption, half):
    # The caption may be recorded on only one row. Both rows of the
    # button above the dialog border must perform the same action.
    lines = ui.wait(caption, 5).splitlines()
    bottom, = [i for i, line in enumerate(lines) if '╚' in line]
    label, = [cell_row(row) for row in lines[bottom-2:bottom] if caption in row]
    ui.event(f'tap {label.index(caption) + len(caption) // 2} {bottom - 2 + half}')


def check(exe, root):
    src = root / 'Left' / 'dialog.txt'
    dst = root / 'Right' / src.name
    src.parent.mkdir()
    dst.parent.mkdir()
    src.write_text('contents', encoding='utf-8')
    ui = Sdl(str(exe), root)
    try:
        ui.wait(src.name, 30)
        ui.event('resize 1280 960')
        ui.event('Down')
        ui.event('F5')
        small = sizes(ui)
        ui.event('tap 0 0')
        # The original click opens Panel and never confirms the copy.
        ui.wait('Панель', 5)
        assert 'Y Confirm' not in ui.frame() and not dst.exists()
        ui.event('Escape')
        ui.wait(src.name, 5)
        ui.event('F5')
        assert bounds(ui, 'Y Confirm') == small  # New document returns to half a panel.
        ui.event('portrait')
        bounds(ui, 'Y Confirm')
        answer(ui, 'Esc Cancel', 0)
        ui.wait('Cancelled', 5)
        assert not dst.exists()
        ui.event('resize 1024 720')
        ui.event('F5')
        bounds(ui, 'Y Confirm')
        ui.event('Tab')
        ui.event('Shift+Tab')
        ui.event('Tab')
        ui.event('Return')
        ui.wait('Done', 5)
        assert dst.read_bytes() == src.read_bytes()
        ui.event('F4')
        ui.wait('contents', 5)
        ui.event('text X')
        ui.event('F2')
        bounds(ui, 'Y Confirm')
        answer(ui, 'Y Confirm', 1)
        ui.wait('Saved', 5)
        assert src.read_bytes() == b'Xcontents'
        ui.event('Escape')
        ui.wait(src.name, 5)
        tap(ui, 'Options')
        tap(ui, 'Служба')
        bounds(ui, 'Служба устройства не подключена.')
        answer(ui, 'Enter OK', 0)
        assert 'Информация' not in ui.frame()
        tap(ui, 'Options')
        tap(ui, 'About')
        bounds(ui, 'MIT License')
        ui.event('End')
        ui.wait('SOFTWARE.', 5)
        answer(ui, 'Esc Close', 1)
        assert 'MIT License' not in ui.frame()
        tap(ui, 'Options')
        tap(ui, 'Служба')
        bounds(ui, 'Служба устройства не подключена.')
        ui.send('аб')
        ui.wait('> аб', 5)
        assert 'Информация' not in ui.frame()
        ui.event('Escape')
        tap(ui, 'Options')
        tap(ui, 'Служба')
        bounds(ui, 'Служба устройства не подключена.')
        tap(ui, 'Quit')
        assert ui.app.wait(timeout=5) == 0
    finally:
        ui.close()


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS SDL dialog size changes, reset, information, About, confirmation, focus, resize and pointer capture')
