"""Check the ClearShell calculator's visible controls on an NC_SDL_CHECK build."""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, press, tap


def button(ui, row_label, caption):
    # Use the painted caption as the target, without duplicating the layout.
    frame = ui.frame()
    for y, row in enumerate(frame.splitlines()):
        if row_label in row and caption in row:
            ui.event(f'tap {row.index(caption) + len(caption) // 2} {y}')
            return
    raise AssertionError((row_label, caption, frame))


def round_hit(ui, frame):
    # Find the first key in the actual SDL output. A click inside its grid
    # cell but outside the painted circle must not enter the digit.
    rows = (ui.tmp / 'sdl.frame').read_text().splitlines()
    row = next(i for i, line in enumerate(rows) if 'Backspace' in line)
    column = rows[row].index('2')
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, depth = unpack_from('<iiHH', bmp, 18)
    stride = (width * depth + 31) // 32 * 4
    cw, ch = width // len(rows[0]), abs(height) // len(rows)

    def pixel(x, y):
        address = start + (height - 1 - y if height > 0 else y) * stride + x * (depth // 8)
        return int.from_bytes(bmp[address:address+3], 'little')

    key = [(x, y) for y in range((row - 2) * ch, (row + 2) * ch)
           for x in range(column * cw) if pixel(x, y) == 0x80ff80]
    xs, ys = zip(*key)
    assert max(xs) - min(xs) == max(ys) - min(ys) > cw, key[:5]
    assert pixel(min(xs), min(ys)) == 0x010180
    ui.event(f'pixel {min(xs)} {min(ys)}')
    assert ui.frame() == frame
    ui.event(f'pixel {(min(xs) + max(xs)) // 2} {(min(ys) + max(ys)) // 2}')
    ui.wait('> 1', 3)
    button(ui, 'Backspace', 'Backspace')


def open_panel(ui):
    ui.event('Alt+Y')
    ui.wait('Калькулятор', 6)
    links = ui.tmp / '.lmx/app'
    apps = sorted(links.iterdir(), key=lambda path: (path.is_file(), path.name))
    ui.event('Home')
    for _ in range(1 + apps.index(links / 'Калькулятор.link')):
        ui.event('Down')
    ui.event('Return')
    return ui.wait('Enter Eval', 6)


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / f'{side}.txt').touch()
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
        try:
            ui.wait('Left.txt', 45)
            frame = open_panel(ui)
            assert 'Right.txt' in frame and 'Left.txt' not in frame, frame
            for caption in ('Backspace', 'sin', 'cos', 'tan', 'pi', '√', 'Round2',
                            'Round20', 'Show', 'Clear', 'variables', 'Space', 'Eval line', '↩'):
                assert caption in frame, frame
            actions = next(row for row in frame.splitlines() if 'Eval line' in row)
            assert 'Edit' not in actions and 'Result' not in actions, actions
            round_hit(ui, frame)
            ui.event('setclip a := 4\r\nb := 7')
            button(ui, 'Copy line', 'Paste')
            frame = ui.wait('> b := 7', 3)
            assert 'a := 4' in frame and 'b := 7 # ' not in frame, frame
            button(ui, 'Copy line', 'Copy line')
            ui.event('clipboard')
            assert (root / 'sdl.clipboard').read_text() == 'b := 7'
            button(ui, 'Copy line', 'Del line')
            assert 'b := 7' not in ui.wait('> a := 4', 3)
            button(ui, 'Copy line', 'Clear')
            ui.wait('Clear text?', 3)
            ui.event('Escape')
            ui.wait('> a := 4', 3)
            button(ui, 'Copy line', 'Clear')
            ui.event('Return')
            assert 'a := 4' not in ui.wait('Enter Eval', 3)
            # Tab and mouse share the same button order and activation path.
            ui.event('Tab')
            ui.wait('Enter Press', 3)
            ui.event('Tab')
            ui.event('Shift+Tab')
            ui.event('Return')
            ui.wait('> 1', 3)
            button(ui, 'Backspace', 'Backspace')
            button(ui, 'Backspace', '2')
            button(ui, '√', '*')
            button(ui, 'Backspace', '3')
            ui.wait('> 2 * 3', 3)
            button(ui, 'Eval', 'Eval line')
            frame = ui.wait('2 * 3 # 6', 6)
            assert 'Right.txt' in frame, frame
            button(ui, 'Eval', 'Result')
            ui.send(' + 1\r')
            ui.wait(' + 1 # 7', 6)
            # Edit a previous row without losing or recomputing its neighbour.
            button(ui, '2 * 3', '3')
            ui.event('Delete')
            ui.send('4\r')
            frame = ui.wait('2 * 4 # 8', 6)
            assert ' + 1 # 7' in frame, frame
            ui.event('Down')
            ui.send('12')
            ui.event('Left')
            button(ui, 'Eval', '↩')
            ui.wait('> 2', 3)
            button(ui, 'Backspace', 'Backspace')
            ui.wait('> 12', 3)
            ui.send(' + \r')
            ui.wait('1 + 2 # 3', 6)
            # Rejected input stays verbatim. Fix the error at the caret.
            ui.send('2+3\r')
            ui.wait('> 2+3', 6)
            ui.event('Home')
            ui.event('Right')
            ui.send(' ')
            ui.event('Right')
            ui.send(' \r')
            ui.wait('2 + 3 # 5', 6)
            ui.send('я')
            button(ui, 'Backspace', 'Backspace')
            ui.send('(120 + 80) * 1.15\r')
            frame = ui.wait('(120 + 80) * 1.15 # 230.00', 6)
            assert 'я(' not in frame, frame
            ui.event('Ctrl+Tab')
            open_panel(ui)
            ui.send('9 + 2\r')
            frame = ui.wait('9 + 2 # 11', 6)
            assert '# 230.00' in frame, frame
            ui.event('Escape')
            ui.wait('Right.txt', 6)
            ui.event('Ctrl+Tab')
            ui.event('Escape')
            ui.wait('Left.txt', 6)
            frame = open_panel(ui)
            assert '# 230.00' in frame and 'Right.txt' in frame, frame
            button(ui, 'Backspace', '2')
            button(ui, '√', '**')
            button(ui, 'Backspace', '3')
            button(ui, '√', '**')
            button(ui, 'Backspace', '2')
            ui.wait('> 2 ** 3 ** 2', 3)
            ui.event('Return')
            result = '2 ** 3 ** 2 # 512'
            frame = ui.wait(result, 6)
            position = next(i for i, row in enumerate(frame.splitlines()) if result in row)
            tap(ui, '[Kbd]')
            keyboard = ui.wait('Alt+K Keypad', 6)
            assert result in keyboard.splitlines()[position], keyboard
            assert all(key not in keyboard for key in ('Round20', 'Backspace', 'Eval line', 'Copy line')), keyboard
            press(ui, 'US', '2', '3', '←', '⌫', '1', '↵')
            ui.wait('13 # 13', 6)
            tap(ui, '[Kbd]')
            assert '13 # 13' in ui.wait('Round20', 5)
            button(ui, '√', '√')
            ui.send('9) + ')
            button(ui, 'sin', 'cos')
            ui.send('0)')
            ui.wait('> sqrt(9) + cos(0)', 3)
            button(ui, 'Round20', 'Round20')
            ui.wait('sqrt(9) + cos(0) # 4', 6)
            ui.send('x')
            button(ui, '√', ':=')
            ui.send('3\r')
            ui.wait('x := 3 # 3', 6)
            button(ui, 'Show', 'Show')
            frame = ui.wait('x := 3', 6)
            assert 'Variables' in frame and 'pi :double 3.14' in frame, frame
            ui.event('Tab')  # Save .var
            ui.event('Return')
            ui.wait('Enter OK', 3)
            ui.send('data')
            ui.event('Tab')  # Enter OK
            ui.event('Return')
            ui.wait('Сохранено', 5)
            exported = root / 'Left' / 'data.var'
            assert 'x := 3\n' in exported.read_text()
            # Loading a ClearShell set accepts its built-ins and a decimal exponent.
            (root / 'Left' / 'cost.var').write_text(
                'pi=3.141592653589793\ne=2.718281828459045\nc=299792458\nprice=1.20E+2\n')
            (root / 'Left' / 'bad.var').write_text('price=30\nbad=4 + 2\n')
            button(ui, 'Load .var', 'Load .var')
            ui.send('cost.var\r')
            frame = ui.wait('Загружено', 5)
            assert 'price := 120' in frame and 'x := 3' not in frame, frame
            ui.event('F3')
            ui.send('bad\r')
            ui.wait('Ошибка в файле переменных', 5)
            ui.event('Escape')
            ui.wait('price := 120', 5)
            ui.event('Escape')
            ui.send('price * 1.15\r')
            ui.wait('price * 1.15 # 138.', 6)
            button(ui, 'Show', 'Show')
            ui.event('F3')
            ui.send('data\r')
            frame = ui.wait('Загружено', 5)
            assert 'x := 3' in frame and 'price := 120' not in frame, frame
            button(ui, 'Show', 'Clear')
            button(ui, 'Show', 'Show')
            frame = ui.wait('Variables', 6)
            assert 'x := 3' not in frame and 'pi :double 3.14' in frame, frame
            ui.event('Escape')
            ui.wait('Enter Eval', 3)
            button(ui, 'Round2', 'Round2')
            ui.send('0.1 + 0.2')
            ui.event('resize 560 540')
            button(ui, '↩', 'Eval')
            frame = ui.wait('0.1 + 0.2 # 0.3', 6)
            assert 'Right.txt' in frame, frame
            # A comment is part of the source passed to the LMX reader.
            ui.send('2 + 3 # note\r')
            ui.wait('2 + 3 # note # 5.00', 6)
            ui.send('7 * 7 # ' + 'tail ' * 11 + 'end\r')
            frame = ui.wait('# 49.00', 6)
            assert any(row.startswith(' # 49.00') for row in frame.splitlines()), frame
            ui.event('Up')
            frame = ui.wait('> 7 * 7 #', 3)
            assert '# 49.00' in frame, frame
            ui.event('End')
            frame = ui.wait('tail end', 3)
            assert '# 49.00' in frame, frame
            ui.event('Down')
            ui.event('resize 1024 720')
            ui.send('1234')
            button(ui, 'Round20', 'Round20')
            ui.wait('1234 # 1234.' + '0' * 20, 6)
            ui.event('resize 560 540')
            frame = ui.wait('# 1234.', 6)
            # The numeric answer alone is wider than the input field.
            edge = len((ui.tmp / 'sdl.frame').read_text().splitlines()[0]) // 2
            assert edge <= 28, frame
            left = ''.join(row[:edge].strip() for row in frame.splitlines())
            assert '# 1234.' + '0' * 20 in left, frame
        finally:
            ui.close()


def restart(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / f'{side}.txt').touch()
        for first in (True, False):
            ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
            try:
                ui.wait('Left.txt', 45)
                open_panel(ui)
                if first:
                    ui.send('x := 3\r')
                    ui.wait('x := 3 # 3.00', 6)
                    ui.send('x := x + 1\r')
                    ui.wait('x := x + 1 # 4.00', 6)
                    ui.send('y := x / 2.0\r')
                    ui.wait('y := x / 2.0 # 2.00', 6)
                    ui.send('x := 1.0 / 0.0\r')
                    button(ui, 'Show', 'Show')
                    ui.wait('x := 4', 6)
                    ui.event('Escape')
                else:
                    ui.send('x + y\r')
                    ui.wait('x + y # 6.00', 6)
                    ui.send('round(-1.5) + log10(100.0)\r')
                    ui.wait('round(-1.5) + log10(100.0) # 1.00', 6)
                    ui.send('sin(toRadians(90)) + cos(0)\r')
                    ui.wait('sin(toRadians(90)) + cos(0) # 2.00', 6)
                ui.event('Ctrl+Tab')
                open_panel(ui)
                if first:
                    ui.send('x := 90\r')
                    ui.wait('x := 90 # 90.00', 6)
                else:
                    ui.send('x + 1\r')
                    ui.wait('x + 1 # 91.00', 6)
            finally:
                ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: python3 -B calculator_sdl.py /path/to/lmx_commander')
    exercise(Path(sys.argv[1]).resolve())
    restart(Path(sys.argv[1]).resolve())
    print('Calculator panel, mouse, UTF-8 input and independent results OK')
