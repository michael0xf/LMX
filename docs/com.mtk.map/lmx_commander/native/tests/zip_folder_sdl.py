"""Exercise writable archives through actual panel, keyboard and touch events."""
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED
import sys

from keyboard_sdl import Sdl, tap
from dialogs_sdl import answer


def confirm(ui):
    frame = ui.wait('Y Confirm', 6)
    assert '.lmx-part-' not in frame
    answer(ui, 'Y Confirm', 1)
    ui.wait('Done', 8)


def mkdir(ui, name):
    ui.event('F7')
    ui.wait('New folder', 5)
    ui.send(name)
    ui.event('Return')
    confirm(ui)


def roundtrip(exe, root):
    left, right = root/'Left', root/'Right'
    left.mkdir()
    right.mkdir()
    source = left/'alpha.txt'
    source.write_text('alpha\n')
    (right/'beta.txt').write_text('beta\n')
    archive = left/'alpha.txt.zip'
    ui = Sdl(exe, root, LMX_SDL_TEST_FONT='20')
    try:
        ui.wait(source.name, 6)
        ui.event('Down')
        ui.event('Alt+F5')
        ui.wait('Упаковать в ZIP', 5)
        ui.event('Return')
        ui.wait('Done', 8)
        with ZipFile(archive) as z:
            assert z.read(source.name) == source.read_bytes()
        ui.event('Return')
        ui.wait('Left > alpha.txt.zip', 5)
        ui.event('Down')
        ui.event('F5')
        confirm(ui)
        assert (right/source.name).read_bytes() == source.read_bytes()
        ui.event('Tab')
        ui.event('End')
        ui.event('F5')
        confirm(ui)
        ui.event('Tab')
        mkdir(ui, 'Пусто')
        with ZipFile(archive) as z:
            assert z.testzip() is None
            assert set(z.namelist()) == {'Пусто/', source.name, 'beta.txt'}
            assert z.read('beta.txt') == b'beta\n'
        ui.event('End')
        ui.event('F8')
        confirm(ui)
        with ZipFile(archive) as z:
            assert set(z.namelist()) == {'Пусто/', source.name}
        ui.event('Home')
        ui.event('Return')
        ui.wait('alpha.txt.zip', 5)
        ui.event('Alt+F9')
        ui.wait('Распаковать ZIP', 5)
        ui.send('-out')
        ui.event('Return')
        ui.wait('Done', 8)
        assert (right/'alpha.txt-out'/'Пусто').is_dir()
        assert (right/'alpha.txt-out'/source.name).read_bytes() == source.read_bytes()
    finally:
        ui.close()


def nested(exe, root):
    left = root/'Left'
    left.mkdir()
    (root/'Right').mkdir()
    data = BytesIO()
    with ZipFile(data, 'w', ZIP_DEFLATED) as z:
        z.writestr('readme.txt', b'content')
    archive = left/'outer.zip'
    with ZipFile(archive, 'w', ZIP_DEFLATED) as z:
        z.writestr('inner.zip', data.getvalue())
    ui = Sdl(exe, root, LMX_SDL_TEST_FONT='20')
    try:
        tap(ui, 'outer.zip')
        tap(ui, 'inner.zip')
        ui.wait('readme.txt', 5)
        mkdir(ui, 'inner-dir')
        with ZipFile(archive) as z, ZipFile(BytesIO(z.read('inner.zip'))) as child:
            assert child.read('readme.txt') == b'content'
            assert 'inner-dir/' in child.namelist()
        ui.event('Escape')
        ui.wait('inner.zip', 5)
        assert 'readme.txt' not in ui.frame()
        ui.event('Escape')
        ui.wait('outer.zip', 5)
        assert 'inner-dir' not in ui.frame()
    finally:
        ui.close()


def restart(exe, root):
    (root/'Left').mkdir()
    (root/'Right').mkdir()
    (root/'data').mkdir()
    saved = root/'data'/'lastState.lmx'
    archive = root/'Left'/'items.zip'
    with ZipFile(archive, 'w', ZIP_DEFLATED) as z:
        z.writestr('folder/document.txt', b'one')
    saved.write_text('workspace: "LMX Commander"\n'
                     f'panel: name("left") directory("{archive.parent}") view("files")\n'
                     f'panel: name("right") directory("{root / "Right"}") view("files")\n')
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        tap(ui, 'items.zip')
        tap(ui, 'folder')
        ui.event('Return')
        ui.wait('document.txt', 6)
    finally:
        ui.close()
    state = saved.read_text()
    assert '.lmx-part-' not in state and 'items.zip/folder' in state, state
    (root/'sdl.frame').unlink(missing_ok=True)
    ui = Sdl(exe, root, startup=True, LMX_APPLICATIONS='')
    try:
        ui.wait('document.txt', 8)
        ui.event('Home')
        ui.event('Return')
        ui.wait('folder', 6)
        assert 'document.txt' not in ui.frame()
        ui.event('Home')
        ui.event('Return')
        assert 'items.zip' in ui.wait('1 file', 6)
    finally:
        ui.close()


def conflict(exe, root):
    (root/'Left').mkdir()
    (root/'Right').mkdir()
    archive = root/'Left'/'external.zip'
    with ZipFile(archive, 'w') as z:
        z.writestr('before.txt', 'first')
    ui = Sdl(exe, root)
    try:
        tap(ui, 'external.zip')
        ui.wait('before.txt', 6)
        with ZipFile(archive, 'w') as z:
            z.writestr('outside.txt', 'external change')
        current = archive.read_bytes()
        ui.event('F7')
        ui.wait('New folder', 6)
        ui.send('recover')
        ui.event('Return')
        answer(ui, 'Y Confirm', 1)
        assert '.lmx-part-' in ui.wait('изменён снаружи', 6)
        ui.event('Return')
        ui.event('Home')
        ui.event('Return')
        ui.wait('external.zip', 6)
        assert 'before.txt' not in ui.frame()
    finally:
        ui.close()
    assert archive.read_bytes() == current
    assert any(d.is_dir() for d in (root/'data').rglob('recover'))


if __name__ == '__main__':
    for scenario in (roundtrip, nested, restart, conflict):
        with TemporaryDirectory() as tmp:
            scenario(str(Path(sys.argv[1]).resolve()), Path(tmp))
        print('PASS SDL ZIP', scenario.__name__)
