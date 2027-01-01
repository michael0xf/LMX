"""Check both rows of child toolbars at opposite pane offsets."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from orientation_sdl import viewport
from picture_preview_sdl import image, IMAGES


def press(ui, col, row):
    view = viewport(ui)
    x = col * view.cw + view.cw // 2
    y = row * view.ch + view.ch // 2
    ui.event(f'finger down {x} {y}')
    ui.event(f'finger up {x} {y}')


def paint(ui):
    # A file opened with F3 places Paint inside the right pane.
    ui.event('Down')
    ui.event('F3')
    ui.wait('100 x 60', 5)
    ui.event('F4')
    for half in (0, 1):
        frame = ui.wait('LMX Paint', 5).splitlines()
        row, col = next((y, line.index('F5')) for y, line in enumerate(frame)
                        if 'F5 Изобра' in line)
        assert col >= 40 and 'жение' in frame[row + 1], frame
        press(ui, col + 1, row + half)
        ui.wait('Ширина', 5)
        ui.event('Escape')
    ui.event('Escape')
    ui.event('Escape')


def markdown(ui):
    # An action on a file opens a split child inside the left pane.
    frame = ui.frame().splitlines()
    row, col = next((y, line.index('…')) for y, line in enumerate(frame)
                    if 'sample.md' in line and '…' in line)
    ui.event(f'tap {col} {row}')
    ui.event('End')  # Reach the lower actions in the initial half-pane menu.
    tap(ui, 'Markdown')
    for half in (0, 1):
        frame = ui.wait('F3 Размер', 5).splitlines()
        assert 'Исходник' in ''.join(frame) and 'Quit' in frame[-1], frame
        label = next(i for i, row in enumerate(frame) if 'F3 Размер' in row)
        press(ui, frame[label].index('F3') + 1, label - 1 + half)
        ui.wait('[−]', 5)
        tap(ui, '[−]')
        ui.wait('[+]', 5, occurrences=2)
    ui.event('Escape')


def exercise(exe, scale, tool):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        left = root / 'Left'
        left.mkdir()
        (root / 'Right').mkdir()
        if tool is paint:
            image(left, *IMAGES[0])
        else:
            (left / 'sample.md').write_text('# Hello\n\nHi\n\n# Test\n', encoding='utf-8')
        ui = Sdl(exe, root, LMX_SDL_TEST_FONT='20', LMX_SDL_HIDPI=str(scale - 1))
        try:
            ui.wait('a.png' if tool is paint else 'sample.md', 5)
            ui.event('resize 800 800')
            tool(ui)
        finally:
            ui.close()
    print(f'PASS {scale}x {tool.__name__} child buttons')


if __name__ == '__main__':
    for scale in (1, 2):
        for tool in (paint, markdown):
            exercise(str(Path(sys.argv[1]).resolve()), scale, tool)
