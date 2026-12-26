"""Store a one-MiB BMP separately from its text and restart the owner."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import json
import os
from pathlib import Path
from struct import pack
from subprocess import run
from tempfile import TemporaryDirectory
from threading import Event
from zlib import crc32

from check_collaboration import Session, session
from test_keys import system_env


def bitmap():
    # An uncompressed 1024 x 342 BMP, just over one MiB, with visible red and green halves.
    w, h = 1024, 342
    pixels = (b'\x05\x00\xff' * (w // 2) + b'\x32\xe6\x0c' * (w // 2)) * h
    return (pack('<2sIHHI', b'BM', 54 + len(pixels), 0, 0, 54)
            + pack('<IiiHHIIiiII', 40, w, h, 1, 24, 0, len(pixels), 0, 0, 0, 0) + pixels)


@contextmanager
def reading(port, path, count, phase):
    """Read the member list without recording edits or advancing editor IDs."""
    if not count:
        yield
        return
    stop = Event()
    ready = [Event() for _ in range(count)]

    def reader(index):
        client = Session(port)
        requests = 0
        try:
            while not stop.is_set():
                key = f'watch{phase}_{index}_{requests}'
                answer = client.request('root', 'members', path=path, request_id=key)
                assert any(p['name'] == 'root' for p in answer['people'])
                requests += 1
                ready[index].set()
                stop.wait(0.02)
        finally:
            ready[index].set()
        return requests

    with ThreadPoolExecutor(max_workers=count) as pool:
        workers = [pool.submit(reader, i) for i in range(count)]
        try:
            for signal, worker in zip(ready, workers):
                assert signal.wait(20), 'background reader did not start'
                if worker.done():
                    worker.result()
            yield
        finally:
            stop.set()
        total = sum(worker.result() for worker in workers)
        print(f'PASS {phase} alongside {count} readers, {total} member lists')


def check(exe, scratch, readers=0):
    keys, data = scratch / 'keys', scratch / 'data'
    if os.name != 'nt':
        for folder in (keys, data):
            folder.mkdir(mode=0o700)
    journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data), LMX_TREE_COMPACT='7')
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal), check=True, timeout=30)
    body = bitmap()
    checksum = f'{crc32(body):08x}'
    name = 'рисунок.bmp'
    text = 'a :int 1'
    parts = [body[i:i+8192].hex() for i in range(0, len(body), 8192)]
    with session(exe, trace_owner='upload', **journal) as s:
        s.create(text)
        common = dict(name=name, bytes=len(body), part=0, imageId=0, hex=parts[0])
        for change in [dict(name='../hidden.bmp'), dict(name='bad}'), dict(hex='0f'),
                       dict(bytes=4194305), dict(hex='x' * 16384)]:
            s.editor('alice', 'imagePut', **dict(common, **change), error='badImage')
        first = s.editor('alice', 'imagePut', **common, request_id='picture1')
        assert s.editor('alice', 'imagePut', **common, request_id='picture1') == first
        assert 'hex' not in first and first['revision'] == 0
        image = first['imageId']
        s.editor('bob', 'imageGet', imageId=image, part=0, error='badImage')
        next_block = dict(common, part=1, hex=parts[1], imageId=image)
        s.editor('bob', 'imagePut', **next_block, error='denied')
        with reading(s.port, s.path, readers, 'upload'):
            for i, block in enumerate(parts[1:], 1):
                request = dict(common, imageId=image, part=i, hex=block)
                if i == len(parts)-1:
                    s.editor('alice', 'imagePut', **request, crc32='00000000', error='badChecksum')
                    s.editor('bob', 'imageGet', imageId=image, part=0, error='badImage')
                    request['crc32'] = checksum
                reply = s.editor('alice', 'imagePut', **request)
                assert reply['part'] == i and len(json.dumps(reply)) < 256, reply
        assert reply['crc32'] == checksum
        s.editor('alice', 'imagePut', **next_block, error='badImage')
        s.verify(text, 0)
        print('PASS image upload, exact retry and immutable blocks; no text revision')
        marker = f'\n# image {image} {len(body)} {name}'
        s.editor('alice', 'edit', baseRevision=0, beginByte=len(text), endByte=len(text), text=marker)
        for i in range(1, 6):
            a = s.editor('alice', 'edit', baseRevision=i, beginByte=7, endByte=8, text=str(i + 1))
            b = s.editor('bob', 'presence', baseRevision=i, caret=0)
            for result in (a, b):
                assert len(json.dumps(result)) < 4096 and 'hex' not in result
        s.request('root', 'setRole', path=s.path, subject='bob', role='read')
        s.editor('bob', 'imagePut', **common, error='denied')
        assert s.editor('bob', 'imageGet', imageId=image, part=0)['hex'] == parts[0]
        s.request('root', 'setRole', path=s.path, subject='bob', role='none')
        denied = s.editor('bob', 'imageGet', imageId=image, part=0, error='denied')
        assert 'hex' not in denied and 'name' not in denied
        print('PASS short edits and presence with a large image, read-only access and revocation')
    with session(exe, trace_owner='restart', **journal) as again:
        again.cursors, again.serial = s.cursors, s.serial
        again.editor('bob', 'imageGet', imageId=image, part=0, error='denied')
        again.request('root', 'setRole', path=s.path, subject='bob', role='read')
        again.verify('a :int 6' + marker, 6)
        with reading(again.port, s.path, readers, 'download'):
            for i, expected in enumerate(parts):
                got = again.editor('bob', 'imageGet', imageId=image, part=i)
                assert got['name'] == name and got['bytes'] == len(body) and got['hex'] == expected
        assert got['crc32'] == checksum
        print('PASS byte-identical image after journal restart:', len(body), 'bytes')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tree', type=Path)
    parser.add_argument('--readers', type=int, choices=range(5), default=0)
    args = parser.parse_args()
    if not __debug__:
        parser.error('assertions must be enabled')
    with TemporaryDirectory() as folder:
        check(args.tree.resolve(), Path(folder), args.readers)
