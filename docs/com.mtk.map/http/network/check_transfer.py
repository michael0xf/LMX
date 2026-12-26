"""A dropped connection does not require restarting a large file."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
from check_machine import network, panel, policy


def check(exe, base):
    with network(exe, base) as (files, doc, config):
        path = 'box/large.bin'
        payload = bytes(range(256)) * 331
        policy(doc, 'see read write')
        with panel(exe, config) as ask:
            assert ask('fsMkdir', path='box')['ok']
            first = dict(path=path, transfer='part1', hex=payload[:16384].hex(), offset=0, final=False)
            r = ask('fsWrite', **first)
            assert r.get('next') == 16384, r
            assert not (files / path).exists()
        with panel(exe, config) as ask:
            assert ask('fsWrite', **first)['next'] == 16384
            policy(doc, 'see read')
            assert not ask('fsWrite', **first)['ok']
            assert not (files / path).exists()
            policy(doc, 'see read write')
            for off in range(16384, len(payload), 16384):
                block = payload[off:off+16384]
                chunk = dict(path=path, transfer='part1', offset=off, hex=block.hex(),
                             final=off+len(block) == len(payload))
                r = ask('fsWrite', **chunk)
                assert r['ok'] and r['next'] == off+len(block) and r['done'] == chunk['final'], r
            assert (files / path).read_bytes() == payload
            assert ask('fsWrite', **chunk) == r
            version = ask('fsList', path='box')['entries'][0]['version']
            data = bytearray()
            while len(data) < len(payload):
                r = ask('fsRead', path=path, offset=len(data), version=version)
                assert r['ok'] and r['hex'], r
                data.extend(bytes.fromhex(r['hex']))
                assert r['next'] == len(data)
            assert data == payload
            assert ask('fsRename', path=path, to='moved', version=version)['ok']
            rev = ask('fsRead', path='moved', offset=0)['version']
            (files / 'moved').write_bytes(b'newer')
            assert not ask('fsDelete', path='moved', version=rev)['ok']
            assert not ask('fsRead', path='../rights.lmx', offset=0)['ok']
            rev = ask('fsRead', path='moved', offset=0)['version']
            assert ask('fsDelete', path='moved', version=rev)['ok']
            print('PASS resumed 84736 bytes, revocation, atomic publication, retry, moves, stale delete')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: check_transfer.py TREE')
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp).resolve())
