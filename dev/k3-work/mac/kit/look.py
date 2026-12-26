# one look at the kit's window with a document on screen (mac, 26 December 2026; opus): look.py <kit folder with the TEST window> <work folder, not there yet>
# the terminal panel of the owner makes a document and types into it; then `host-window` opens it, driven by the events file of the test build (editor_test.h),
# and the picture of that window (its own surface) goes to <work>/window.png, its cells to <work>/frame.txt
from contextlib import ExitStack
from pathlib import Path
import os, subprocess, sys, time
folder, base = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
network = Path('docs/com.mtk.map/http/network').resolve()
sys.path[:0] = [str(network), str(network / 'kit'), str(network.parents[1] / 'lmx_commander/native/tests'), str(network.parents[1] / 'lmx_commander/native/gui')]
from check_documents import IP, kit
from test_keys import system_env
from machine_console import Terminal, ENTER
from check_editor import TREE, ESC, F2, F4, press
from live import F7
base.mkdir()
app = folder / 'mix'
owner = base / 'owner'
env = dict(system_env(), LMX_KIT_HOME=str(owner))
subprocess.run([app, 'init'], env=env, check=True, timeout=45)
lines = ['a :int 1', '# Привет, мир: кириллица и «кавычки»', '# Latin ffi fl — αβγ — 汉字 — é ü ß', 'wide :int 1234567890 + a']
with ExitStack() as stack:
    service = stack.enter_context(ExitStack())
    port = service.enter_context(kit['serve'](app, base, None, env))
    work = base / 'host-panel'
    for side in ('Left', 'Right'):
        (work / side).mkdir(parents=True)
    (work / 'Left/start.txt').touch()
    t = Terminal(app, work, arguments=('host-panel', IP, str(port)), LMX_KIT_HOME=str(owner))
    stack.callback(t.close)
    t.wait('start.txt', timeout=45)
    press(t, TREE, 'F7 New')
    press(t, F7, 'New document')
    press(t, 'Work' + ENTER, 'Work')
    press(t, F4, 'Edit Mix 0')
    for n, line in enumerate(lines):
        t.send((ENTER if n else '') + line)
        time.sleep(.5)
    press(t, F2, 'Saved')
    press(t, ESC, 'F4 Edit document')
    print('the document is saved by the terminal panel')

    win = base / 'window'
    for side in ('Left', 'Right'):
        (win / side).mkdir(parents=True)
    (win / 'Left/start.txt').touch()
    wenv = dict(env, LMX_SDL_EDITOR='1', LMX_LEFT='Left', LMX_RIGHT='Right', LC_ALL='en_US.UTF-8')
    p = subprocess.Popen([app, 'host-window', IP, str(port)], cwd=win, env=wenv, stdin=subprocess.DEVNULL)
    stack.callback(p.kill)
    def event(command, pause=1.5):
        (win / 'sdl.pending').write_bytes(command.encode())
        (win / 'sdl.pending').replace(win / 'sdl.event')
        end = time.monotonic() + 60
        while (win / 'sdl.event').exists():
            assert p.poll() is None and time.monotonic() < end, ('event not consumed', command, p.poll())
            time.sleep(.05)
        time.sleep(pause)
    def frame():
        event('frame')
        return (win / 'sdl.frame').read_text(errors='replace')
    time.sleep(5)
    first = frame()
    (base / 'frame-start.txt').write_text(first)
    for key in ('Alt+N', 'F4'):
        event(key, 3)
    text = frame()
    (base / 'frame.txt').write_text(text)
    print('--- cells of the window'); print(text)
    # the picture of the window's own surface, saved by the test driver (a copy of editor_test.h with `shot`): no screen is read
    event('shot', 2)
    subprocess.run(['sips', '-s', 'format', 'png', str(win / 'sdl.bmp'), '--out', str(base / 'window.png')], check=True, capture_output=True)
    print('picture', (base / 'window.png').exists())
    for key in ('Escape', 'F10'):
        try:
            event(key, 1)
        except (AssertionError, OSError):
            break
