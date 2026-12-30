"""Windows kit test. Use kit/check.sh TOOL KIT keyboard on Linux and macOS."""
from contextlib import ExitStack
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_documents import EXE, IP, client, kit, mcp_adapter
from test_keys import system_env

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lmx_commander/native/tests'))
from live_documents import issue, redeem
from machine_console import Terminal, ENTER
from check_editor import TREE, ESC, END, F2, F4, DOWN, visible, press
from live import F7, F9


def check(folder, base, stack):
    app = folder / ('lmx' + EXE)
    adapter = mcp_adapter(folder)
    owner, peer, bot = (base/name for name in ('owner', 'peer', 'bot'))
    env = dict(system_env(), LMX_KIT_HOME=str(owner))
    subprocess.run([app, 'init'], env=env, check=True, timeout=45)
    for home, suffix in ((peer, ''), (bot, '-agent'), (bot, '-agent2')):
        kit['pair_profiles'](app, owner, home, suffix)
    service = stack.enter_context(ExitStack())
    port = service.enter_context(kit['serve'](app, base, None, env))

    def panel(home, mode):
        work = base/mode
        for side in ('Left', 'Right'):
            (work/side).mkdir(parents=True)
        (work/'Left/start.txt').touch()
        t = Terminal(app, work, arguments=(mode, IP, str(port)), LMX_KIT_HOME=str(home))
        stack.callback(t.close)
        t.wait('start.txt', timeout=45)
        press(t, TREE, 'F7 New')
        return t

    first = panel(owner, 'host-panel')
    press(first, F7, 'New document')
    label = '0   [document]   Work'
    press(first, 'Work'+ENTER, label)
    press(first, F4, 'Edit Mix 0')
    press(first, 'a :int 1', 'a :int 1')
    press(first, F2, 'Saved')
    press(first, ESC, 'F4 Edit document')
    press(first, '\x7f', label)
    code = issue(first, '3')
    guest = panel(peer, 'panel')
    redeem(guest, code, label)
    press(guest, F4, 'Edit Mix 0', 'a :int 1')
    print('PASS two terminal launchers, creation, code, guest edit access')
    for index, role in [(2, '2'), (3, '3')]:
        press(first, F9, 'Document participants', 'agent2', 'guest')
        press(first, DOWN*index+ENTER, 'Change role')
        press(first, role, 'Role updated')
        visible(first, 'Document participants', 'agent2', absent=('Waiting for owner',))
        press(first, ESC, 'F7 New')
    press(first, F4, 'Edit Mix 0', 'a :int 1')
    suggest, write = (stack.enter_context(client(folder, port, bot/name, adapter=adapter))
                      for name in ('agent', 'agent2'))
    change = dict(requestId='x', path='0', baseRevision=1, beginByte=7, endByte=8, text='5')
    suggest('propose', **change)
    visible(first, 'Proposal', '"1"', '"5"')
    press(first, F7, 'Accepted', 'a :int 5')
    visible(guest, 'a :int 5')
    change.update(baseRevision=2, text='6')
    saved = write('patch', **change)
    visible(guest, 'a :int 6')
    visible(first, 'a :int 6')
    print('PASS F9 grants to separate MCP agents, proposal, F7 acceptance and direct edit')
    service.close()
    visible(guest, 'Offline')
    visible(first, 'Offline')
    press(guest, END+'8', 'a :int 68')
    assert service.enter_context(kit['serve'](app, base, None, env, port)) == port
    visible(guest, 'Rev 4', 'a :int 68')
    visible(first, 'Rev 4', 'a :int 68')
    assert write('patch', **change) == saved
    for read in suggest, write:
        result = read('fragment', path='0', beginByte=0, endByte=9)
        assert result['revision'] == 4 and result['text'] == 'a :int 68', result
    print('PASS offline typing, automatic recovery, retry, four identical views')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: py -3 -B kit/check_keyboard.py FOLDER')
    with TemporaryDirectory() as scratch, ExitStack() as cleanup:
        check(Path(sys.argv[1]).resolve(), Path(scratch).resolve(), cleanup)
