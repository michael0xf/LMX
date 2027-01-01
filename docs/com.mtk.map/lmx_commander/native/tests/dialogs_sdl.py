"""Exercise modal documents through the SDL event queue and rendered grid."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from keyboard_sdl import Sdl, cell_row, tap


def centered(ui, message):
    ui.wait(message, 8)
    lines = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    top, = [i for i, line in enumerate(lines) if '╔' in line]
    bottom, = [i for i, line in enumerate(lines) if '╚' in line]
    left = lines[top].index('╔')
    right = lines[top].index('╗')
    assert abs(left + right + 1 - len(lines[top])) <= 1, lines
    assert abs(top + bottom + 1 - len(lines)) <= 1, lines
    assert any(message in line[left:right+1] for line in lines[top:bottom+1]), lines
    return lines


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
        ui.event('Down')
        ui.event('F5')
        centered(ui, 'Y Confirm')
        ui.event('tap 0 0')
        centered(ui, 'Esc Cancel')
        ui.event('Return')  # No implicit confirmation of a file operation.
        ui.wait('Cancelled', 5)
        assert not dst.exists()
        ui.event('F5')
        ui.event('portrait')
        centered(ui, 'Y Confirm')
        answer(ui, 'Esc Cancel', 0)
        ui.wait('Cancelled', 5)
        assert not dst.exists()
        ui.event('resize 1024 720')
        ui.event('F5')
        centered(ui, 'Y Confirm')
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
        centered(ui, 'Y Confirm')
        answer(ui, 'Y Confirm', 1)
        ui.wait('Saved', 5)
        assert src.read_bytes() == b'Xcontents'
        ui.event('Escape')
        ui.wait(src.name, 5)
        tap(ui, 'Options')
        tap(ui, 'Служба')
        centered(ui, 'Служба устройства не подключена.')
        answer(ui, 'Enter OK', 0)
        assert 'Информация' not in ui.frame()
        tap(ui, 'Options')
        tap(ui, 'About')
        centered(ui, 'MIT License')
        ui.event('End')
        ui.wait('SOFTWARE.', 5)
        answer(ui, 'Esc Close', 1)
        assert 'MIT License' not in ui.frame()
    finally:
        ui.close()


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS SDL centered information, About, confirmation, focus, resize and pointer capture')
