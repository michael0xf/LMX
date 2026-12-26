"""Black-box POSIX kit check. All profiles, files and PTYs are temporary."""
import fcntl
import json
import struct
import termios
import os
from pathlib import Path
import select
import subprocess as sp
import sys
import time
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'pair'))
from check import run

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


def verify(folder, work):
    app = folder / 'mix'
    a, b, public = work/'owner profile', work/'guest profile', work/'Shared files'
    with run('/usr/bin/env', 'LMX_KIT_HOME='+str(a), app, 'offer', IP, '0') as owner:
        port = owner.expect(rb'Listening \S+ (\d+)').group(1)
        with run('/usr/bin/env', 'LMX_KIT_HOME='+str(b), app, 'join', IP, port) as guest:
            code = owner.expect(rb'Pair code ([0-9a-f]{12})').group(1)
            guest.expect(b'Enter the code')
            guest.answer(code)
            guest.expect(b'Code matches')
            guest.answer(b'YES')
            owner.expect(b'Type YES')
            owner.answer(b'YES')
            owner.exited(0)
            guest.exited(0)
    print('PASS two isolated profiles paired by kit launchers')
    settings = dict(LMX_KIT_HOME=str(a), LMX_WWM_LOCAL='1', LMX_TREE_ROLES='owwww')
    with sp.Popen([app, 'node', IP, public, '0'], stdout=sp.PIPE, env=settings, cwd=work) as node:
        try:
            assert select.select([node.stdout], [], [], 20)[0], 'owner startup'
            port = int(node.stdout.readline())
            assert public.is_dir() and not list(public.iterdir())
            config = dict(LMX_TREE_CHANNEL=str(b/'guest'), LMX_TREE_MODE='panel',
                          LMX_TREE_IP=IP, LMX_TREE_PORT=str(port))
            with sp.Popen([folder/'tree/lmx'], stdin=sp.PIPE, stdout=sp.PIPE, env=config) as client:
                try:
                    count = 0

                    def request(op):
                        nonlocal count
                        count += 1
                        client.stdin.write(json.dumps(dict(op=op, id=f'kit{count}', path='', machine='')).encode()+b'\n')
                        client.stdin.flush()
                        assert select.select([client.stdout], [], [], 12)[0], op
                        return json.loads(client.stdout.readline())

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
                    with run('/usr/bin/env', '-i', 'HOME='+str(work), 'PATH=/usr/bin:/bin',
                             'TERM=xterm-256color', 'LMX_KIT_HOME='+str(b), 'LMX_LEFT='+str(work),
                             'LMX_RIGHT='+str(work), app, 'panel', IP, str(port)) as screen:
                        fcntl.ioctl(screen.fd, termios.TIOCSWINSZ, struct.pack('HHHH',24,100,0,0))
                        screen.expect(b'Tools')
                        os.write(screen.fd, b'\033[1;3Q')
                        screen.expect(b'Places')
                        os.write(screen.fd, b'\033[B\r')
                        screen.expect(b'Example.txt')
                        os.write(screen.fd, b'\033[B\033OR')
                        screen.expect(b'kit test')
                        os.write(screen.fd, b'\033[21~')
                        screen.expect(rb'\?1049l')
                        screen.exited(0)
                    print('PASS launcher, Alt+F2 paired owner, F3 contents and F10')
                    smoke_window(folder, work, b, port)
                    policy.write_text(closed)
                    assert not request('fsList')['ok']
                    print('PASS real Mix root, no local fallback, default denial, live grant and revocation')
                finally:
                    client.terminate()
        finally:
            node.terminate()
    assert (a/'exports.path').read_text() == str(public)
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
        with sp.Popen([app,'node',IP,root,'0'], env=dict(settings, **extra), cwd=work,
                      stdout=sp.PIPE, stderr=sp.PIPE) as restarted:
            try:
                assert select.select([restarted.stdout], [], [], 20)[0], 'owner restart'
                assert int(restarted.stdout.readline()) > 0
            finally:
                restarted.terminate()
    assert 'see read' in policy.read_text() and alternate.read_text() == closed
    print('PASS overlap refusal, same-folder restart, new folder requires its own policy')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('usage: python3 -B kit/check.py FOLDER')
    with TemporaryDirectory() as scratch:
        verify(Path(sys.argv[1]).resolve(), Path(scratch).resolve())
