"""Launch a Linux SDL kit from a different directory, with no profile overrides."""
from pathlib import Path
from shutil import copy2
from tempfile import TemporaryDirectory
import sys

from keyboard_sdl import Sdl
from state_sdl import applications_highlight, idle_line


def check(program, root):
    kit, cwd = root / 'Папка LMX', root / 'other'
    window = kit / 'window'
    window.mkdir(parents=True)
    cwd.mkdir()
    # A legacy profile must neither restore a session nor receive updates.
    legacy = cwd / '.lmx'
    legacy.mkdir()
    old = legacy / 'lastState.lmx'
    previous = b'workspace: "LMX Commander"\npanel: directory("/absent")\n'
    old.write_bytes(previous)
    for file in program.parent.iterdir():
        if file.name in (program.name, program.name + ".lmx", 'lmx', 'lmx-gui', 'lmx.lmx') or '.so' in file.name:
            copy2(file, window / file.name)
    data = kit / 'data'
    for i in range(2):
        ui = Sdl(window / program.name, cwd, startup=True, installed=True, LMX_APPLICATIONS='')
        try:
            frame = ui.wait('Base64.link', 10)
            assert 'Roots' in frame and idle_line(frame)
            applications_highlight(ui, False)
            assert (data / 'app' / 'Base64.link').is_file()
            if i:
                assert (data / 'app' / 'local.txt').read_text() == 'preserved'
            else:
                (data / 'app' / 'local.txt').write_text('preserved')
        finally:
            ui.close()
        state = (data / 'lastState.lmx').read_text()
        assert str(data / 'app') in state and 'view("applications")' not in state
        assert not (window / 'data').exists() and not (cwd / 'data').exists()
        assert list(cwd.glob('.lmx*')) == [legacy] and list(legacy.iterdir()) == [old]
        assert old.read_bytes() == previous


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS portable SDL launch, Cyrillic path, isolated data and restart')
