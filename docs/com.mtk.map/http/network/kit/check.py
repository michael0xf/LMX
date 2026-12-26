"""Black-box kit check. All profiles, files and consoles are temporary."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import time
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'pair'))
from check import run, WindowsScreen
from test_keys import WINDOWS, client_exe, line, system_env

if WINDOWS:
    from win_console import Console
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lmx_commander/native/tests'))
    from machine_console import events, win_env
else:
    import fcntl
    import struct
    import termios

IP = '127.0.0.1'


def smoke_window(folder, work, guest, port):
    if not sys.platform.startswith('linux') or not (folder/'window').is_dir():
        return
    env = dict(HOME=str(work), PATH='/usr/bin:/bin', LMX_KIT_HOME=str(guest),
               SDL_VIDEO_DRIVER='dummy', LMX_LEFT=str(work), LMX_RIGHT=str(work))
    with sp.Popen([folder/'mix', 'window', IP, str(port)], cwd=work, env=env) as process:
        try:
            runtime = ('libncfont.so', 'libnc_image.so', 'libSDL3.so.0')
            for _ in range(100):
                assert process.poll() is None, 'window stopped at startup'
                maps = Path(f'/proc/{process.pid}/maps').read_text()
                if all(str(folder/'window'/name) in maps for name in runtime):
                    break
                time.sleep(0.05)
            else:
                raise AssertionError('missing packaged window runtime')
            time.sleep(0.4)
            assert process.poll() is None, 'window stopped with dummy video'
            print('PASS window launcher, local SDL, fonts and image decoder')
        finally:
            process.terminate()
            try:
                process.wait(timeout=3)
            except sp.TimeoutExpired:
                process.kill()


@contextmanager
def invite(app, home, *args):
    if WINDOWS:
        with Console([app, *args], env=dict(system_env(), LMX_KIT_HOME=str(home)),
                     cwd=home.parent, launcher=True) as console:
            yield WindowsScreen(console)
    else:
        with run('/usr/bin/env', 'LMX_KIT_HOME='+str(home), app, *args) as screen:
            yield screen


@contextmanager
def serve(app, work, root, env, port=0):
    args = [app, 'documents', IP, str(port)] if root is None else [app, 'node', IP, root, '0']
    if WINDOWS:
        # mix.exe starts the owner with its console, not our Python pipe.
        with Console(args, cwd=work, env=env, launcher=True) as console:
            yield int(WindowsScreen(console).expect(rb'(?m)^(\d{1,5})$').group(1))
    else:
        with sp.Popen(args, stdout=sp.PIPE, env=env, cwd=work) as node:
            try:
                yield int(line(node))
            finally:
                node.terminate()


def panel(app, work, guest, port):
    args = [app, 'panel', IP, str(port)]
    steps = [('\033[1;3Q', b'Places'), ('\033[F\r', b'Example.txt'),
             ('\033[H\033[B\033OR', b'kit test')]
    if WINDOWS:
        env = win_env(work, {'LMX_KIT_HOME': str(guest)})
        for side in ('Left', 'Right'):
            (work/side).mkdir()
        with Console(args, cwd=work, env=env, launcher=True) as console:
            screen = WindowsScreen(console)
            screen.expect(b'Tools')
            for keys, expected in steps:
                console.keys(events(keys))
                screen.expect(expected)
            console.keys(events('\033[21~'))
            screen.exited(0)
    else:
        with run('/usr/bin/env', '-i', 'HOME='+str(work), 'PATH=/usr/bin:/bin',
                 'TERM=xterm-256color', 'LMX_KIT_HOME='+str(guest),
                 'LMX_LEFT='+str(work), 'LMX_RIGHT='+str(work), *args) as screen:
            fcntl.ioctl(screen.fd, termios.TIOCSWINSZ, struct.pack('HHHH',24,100,0,0))
            screen.expect(b'Tools')
            for keys, expected in steps:
                os.write(screen.fd, keys.encode())
                screen.expect(expected)
            os.write(screen.fd, b'\033[21~')
            screen.expect(rb'\?1049l')
            screen.exited(0)
    print('PASS launcher, Alt+F2 paired owner, F3 contents and F10')


def pair_profiles(app, a, b, suffix=''):
    with invite(app, a, 'offer'+suffix, IP, '0') as owner:
        port = owner.expect(rb'Listening \S+ (\d+)').group(1)
        with invite(app, b, 'join'+suffix, IP, port.decode('ascii')) as guest:
            code = owner.expect(rb'Pair code ([0-9a-f]{12})').group(1)
            guest.expect(b'Enter the code')
            guest.answer(code)
            guest.expect(b'Code matches')
            guest.answer(b'YES')
            owner.expect(b'Type YES')
            owner.answer(b'YES')
            owner.exited(0)
            guest.exited(0)


def verify(folder, work):
    app = folder / ('mix.exe' if WINDOWS else 'mix')
    tree = folder / 'tree' / ('lmx.exe' if WINDOWS else 'lmx')
    a, b, public = work/'owner profile', work/'guest profile', work/'Shared files'
    pair_profiles(app, a, b)
    print('PASS two isolated profiles paired by kit launchers')
    settings = dict(system_env(), LMX_KIT_HOME=str(a), LMX_WWM_LOCAL='1', LMX_TREE_ROLES='owwww')
    with serve(app, work, public, settings) as port:
        assert public.is_dir() and not list(public.iterdir())
        config = dict(system_env(), LMX_TREE_CHANNEL=str(b/'guest'), LMX_TREE_MODE='panel',
                      LMX_TREE_IP=IP, LMX_TREE_PORT=str(port))
        with sp.Popen([client_exe(tree)], stdin=sp.PIPE, stdout=sp.PIPE, env=config) as client:
            try:
                count = 0

                def request(op):
                    nonlocal count
                    count += 1
                    client.stdin.write(json.dumps(dict(op=op, id=f'kit{count}', path='', machine='')).encode()+b'\n')
                    client.stdin.flush()
                    return json.loads(line(client))

                places = request('fsPlaces')
                assert places.get('mask') == 0, places
                assert not request('fsList')['ok']
                assert not request('snapshot')['ok']
                policy = a/'exports.lmx'
                closed = policy.read_text()
                (public/'Example.txt').write_text('kit test')
                policy.write_text(closed.replace('""', '"see read"'))
                assert request('fsPlaces')['mask'] == 3
                listing = request('fsList')
                assert listing['ok'] and 'Example.txt' in str(listing), listing
                assert not request('fsDelete')['ok'] and not request('termOpen')['ok']
                panel(app, work, b, port)
                smoke_window(folder, work, b, port)
                policy.write_text(closed)
                assert not request('fsList')['ok']
                print('PASS real Mix root, no local fallback, default denial, live grant and revocation')
            finally:
                client.terminate()
    assert Path((a/'exports.path').read_text(encoding='utf-8')) == public
    (a/'exports.lmx').write_text(closed.replace('""', '"see read"'))
    for root, extra in [(work, {}), (a/'private', {}), (work/'other', {}),
                        (public, dict(LMX_SHARE_POLICY=str(public/'Example.txt'))),
                        (public, dict(LMX_SHARE_PROGRAM=str(public/'Example.txt')))]:
        attempt = sp.run([app,'node',IP,root,'0'], env=dict(settings, **extra),
                         capture_output=True,timeout=12)
        assert attempt.returncode == 2 and not attempt.stdout, attempt
    assert not (a/'private').exists()
    alternate = a/'second.lmx'
    alternate.write_text(closed)
    for root, extra in [(public, {}), (work/'other', dict(LMX_SHARE_POLICY=str(alternate)))]:
        with serve(app, work, root, dict(settings, **extra)) as port:
            assert port > 0
    assert 'see read' in policy.read_text() and alternate.read_text() == closed
    print('PASS overlap refusal, same-folder restart, new folder requires its own policy')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('usage: python3 -B kit/check.py FOLDER')
    with TemporaryDirectory() as scratch:
        verify(Path(sys.argv[1]).resolve(), Path(scratch).resolve())
