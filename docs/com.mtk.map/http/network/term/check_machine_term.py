"""POSIX. A real PTY outlives one authenticated Commander client."""
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check_machine import network, panel, policy


def test(exe, base):
    program = which('cat')
    assert program
    with network(exe, base, str(Path(program).resolve())) as (_, doc, config):
        with panel(exe, config) as ask:
            spec = dict(name='editor', rows=24, cols=80)
            policy(doc, 'see read write')
            assert not ask('termOpen', **spec)['ok']
            policy(doc, 'launch')
            opened = ask('termOpen', **spec)
            assert opened['ok'] and opened['alive'] and not opened['input'], opened
            active = dict(name='editor', instance=opened['instance'])
            payload = b'still here\r'
            request = dict(active, rows=27, cols=93, offset=0, input=0, data=payload.hex())
            # Ignore the reply and end the client process.
            ask('termPoll', **request)

        with panel(exe, config) as ask:
            resumed = ask('termOpen', name='editor', offset=0)
            assert resumed['ok'] and resumed['instance'] == active['instance'], resumed
            assert resumed['input'] == len(payload)
            replay = ask('termPoll', **request)
            assert replay['input'] == len(payload)
            data = b''
            for _ in range(50):
                reply = ask('termPoll', offset=len(data), **active)
                assert reply['ok'] and not reply['gap'] and reply['offset'] == len(data), reply
                data += bytes.fromhex(reply['data'])
                assert len(data) == reply['next']
                if data.count(b'still here') >= 2:
                    break
                time.sleep(.01)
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
        test(Path(sys.argv[1]).resolve(), Path(path))
