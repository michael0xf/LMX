"""A real PTY or ConPTY outlives one authenticated Commander client."""
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
import os
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check_machine import network, panel, policy


def test(exe, base, fixture=None):
    if os.name == 'nt' and not fixture:
        fixture = base / 'machine_echo.exe'
        source = Path(__file__).resolve().parents[3] / 'lmx_commander/native/tests/machine_echo.c'
        subprocess.run([os.environ.get('CC') or 'tcc', source, '-o', fixture],
                       check=True, timeout=60)
    program = fixture or which('cat')
    assert program
    with network(exe, base, str(Path(program).resolve())) as (_, doc, config):
        with panel(exe, config) as ask:
            spec = dict(name='editor', rows=24, cols=80)
            policy(doc, 'see read write')
            assert not ask('termOpen', **spec)['ok']
            policy(doc, 'launch')
            opened = ask('termOpen', **spec)
            if os.name == 'nt':
                print('ConPTY start', {k: opened[k] for k in ('initialCode', 'initialQueryError',
                      'win32', 'processCode', 'endReason', 'alive') if k in opened}, flush=True)
            assert opened['ok'] and opened['alive'] and not opened['input'], opened
            active = dict(name='editor', instance=opened['instance'])
            payload = b'still here\r'
            request = dict(active, rows=27, cols=93, offset=0, input=0, data=payload.hex())
            # End this client. Retry from the original position even
            # though the owner has already acknowledged the first line.
            sent = ask('termPoll', **request)
            assert sent['ok'] and sent['input'] == len(payload), sent

        with panel(exe, config) as ask:
            resumed = ask('termOpen', name='editor', offset=0)
            assert resumed['ok'] and resumed['instance'] == active['instance'], resumed
            assert resumed['input'] == len(payload), resumed
            replay = ask('termPoll', **request)
            assert replay['ok'] and replay['input'] == len(payload), replay
            data = b''
            for _ in range(50):
                reply = ask('termPoll', offset=len(data), **active)
                assert reply['ok'] and not reply['gap'] and reply['offset'] == len(data), reply
                data += bytes.fromhex(reply['data'])
                assert len(data) == reply['next']
                if (b'reply:still here' in data if fixture else data.count(b'still here') >= 2):
                    break
                assert reply['alive'], reply
                time.sleep(.01)
            if fixture:
                assert data.count(b'reply:still here') == 1, (reply, data)
            else:
                # One echo from the terminal driver and one from cat.
                assert data.count(b'still here') == 2, data
            policy(doc, 'see')
            assert not ask('termPoll', offset=len(data), **active)['ok']
            policy(doc, 'launch')
            assert not ask('termOpen', **active)['ok']
            new = ask('termOpen', **spec)
            assert new['ok'] and new['instance'] != active['instance'], new
            assert not ask('termClose', **active)['ok']
            assert ask('termClose', name='editor', instance=new['instance'])['ok']
    print('PASS paired PTY, new client, exact input retry, revocation and stale close')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    with TemporaryDirectory() as path:
        test(Path(sys.argv[1]).resolve(), Path(path).resolve(),
             Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None)
