"""Exercise IDE documents shared by Math, Calculator and Commander in SDL."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, press


def keys(ui, *events):
    for event in events:
        ui.event(event)


def math_documents(ui):
    ui.send('application: "MATH"\r')
    ui.wait('h :double 0.0', 8)
    ui.event('text # Draft ')
    ui.wait('# Draft', 5)

    # Cancel and accept the same choice. Only acceptance may replace a draft.
    for key in ('Escape', 'Return'):
        keys(ui, 'Fβ', 'text 2')
        frame = ui.wait('Заменить несохранённый текст?', 5)
        assert '# Draft' in frame, frame
        ui.event(key)
        if key == 'Escape':
            assert 'Заменить' not in ui.wait('# Draft', 5)
    frame = ui.wait('ω :double 2.01', 5)
    assert '# Draft' not in frame and 'IDE Edit *' not in frame, frame

    # A real file with the same name as the sample must open in its own tab.
    keys(ui, 'F1', 'Down', 'Return')
    ui.wait('# Math on disk', 5)
    keys(ui, 'F1', 'End', 'Return')
    ui.wait('# Other on disk', 5)
    for source in ('# Math on disk', 'ω :double 2.01', '# Other on disk'):
        ui.event('Ctrl+T')
        ui.wait(source, 5)
    keys(ui, 'Escape', 'Escape')
    ui.wait('ω :double 2.01', 5)

    # A pending filename must not share the command line on the other side.
    keys(ui, 'F1', 'Return', 'text new.lmx')
    ui.wait('Name: new.lmx', 5)
    keys(ui, 'Tab', 'text other')
    frame = ui.wait('> other', 5)
    assert 'Name: new.lmx' in frame and 'new.lmxother' not in frame, frame
    keys(ui, 'Escape', 'Tab', 'Escape', 'Escape')
    ui.wait('ω :double 2.01', 5)

    # Neither restoring a saved session nor exiting from the file panel can
    # silently discard a changed Math document on the other side.
    keys(ui, 'text # Unsaved ', 'Tab', 'Down', 'Return')
    frame = ui.wait('Сначала закройте открытые приложения', 5)
    assert '# Unsaved' in frame, frame
    ui.event('Fα')
    frame = ui.wait('F2 Save   Esc Close', 5)
    assert '# Unsaved' in frame, frame
    ui.event('Escape')
    ui.wait('DISCARD CHANGES', 5)
    ui.event('text y')
    ui.wait('Other.lmx', 5)


def peer_editor(ui):
    # Exiting from a scratch calculator must respect an ordinary F4 draft.
    keys(ui, 'Home', 'Down', 'F4')
    ui.wait('# Math on disk', 5)
    keys(ui, 'text # Edit ', 'Tab')
    ui.send('application: "CALC"\r')
    ui.wait('Calculator.lmx', 5)
    ui.event('Fα')
    frame = ui.wait('F2 Save   Esc Close', 5)
    assert '# Edit' in frame and 'Calculator.lmx' in frame, frame
    ui.event('Escape')
    ui.wait('DISCARD CHANGES', 5)
    ui.event('text y')
    # F4 displayed the file in the right pane. Its original folder returns.
    frame = ui.wait('session.lmx', 5)
    assert '# Edit' not in frame and 'Calculator.lmx' in frame, frame


def function_keys(program, root):
    # Exercise the actual keycaps through Math, including exit after reset.
    (root / 'Left').mkdir()
    (root / 'Right').mkdir()
    ui = Sdl(str(program), root, XKB_DEFAULT_LAYOUT='us')
    try:
        ui.wait('Panel', 20)
        ui.send('application: "MATH"\r')
        ui.wait('import: @Plot', 20)
        ui.event('Alt+K')
        press(ui, 'Fβ')
        ui.wait('Парабола', 10)
        keys(ui, 'Escape', 'text # keyboard ')
        ui.wait('# keyboard', 8)
        press(ui, 'Fγ')
        assert '# keyboard' not in ui.wait('import: @Plot', 8)
        press(ui, 'Fα')
        assert ui.app.wait(timeout=12) == 0
    finally:
        ui.close()
    print('PASS Klava to Math: Fβ, Fγ and Fα')


def check(program, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir()
    right.mkdir()
    (left / 'Math.lmx').write_text('# Math on disk\n')
    (left / 'Other.lmx').write_text('# Other on disk\n')
    (right / 'session.lmx').write_text(
        'workspace: "LMX Commander"\n'
        f'panel: name("left") directory("{right}") file("session.lmx")\n')
    ui = Sdl(str(program), root)
    try:
        ui.wait('Other.lmx', 20)
        math_documents(ui)
        peer_editor(ui)
    finally:
        ui.close()
    assert (left / 'Math.lmx').read_text() == '# Math on disk\n'
    assert not (left / 'new.lmx').exists()
    print('PASS SDL Math replacement, IDE tab identity, filename, session and exit guards')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
    with TemporaryDirectory() as tmp:
        function_keys(Path(sys.argv[1]).resolve(), Path(tmp))
