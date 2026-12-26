"""T3. Interrupt a durable import and verify the published document after rotation."""
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory
from zlib import crc32

from check_collaboration import tree
from check_collaboration_link import Run, TOKENS
from check_restart import call


def check(exe, folder):
    with ExitStack() as owner:
        run = Run(exe, folder, owner, 117, 0, 0)
        run.env['LMX_TREE_COMPACT'] = '4'
        port = run.start()
        serial = 0

        def command(op, error=None, **params):
            nonlocal serial
            serial += 1
            result = call(port, TOKENS['root'], f'Wimport_{serial:012d}', op, **params)
            assert result.get('error') == error and result['ok'] == (error is None), (op, result)
            return result

        payload = ('Привет\r\n' * 50000).encode()
        upload = '2f'*16
        command('importBegin', upload=upload, title='Break', bytes=len(payload))
        for offset in range(0, len(payload), 12288):
            block = payload[offset:offset+12288]
            fields = dict(upload=upload, offset=offset, data=block.hex())
            saved = command('importChunk', **fields)
            if offset == 28*12288:
                owner.close()
                port = run.start()
                assert not command('documents')['documents']
                assert command('importChunk', **fields) == saved
                print('PASS interrupted upload hidden, matching block retry after restart')
        digest = f'{crc32(payload):08x}'
        command('importFinish', error='badChecksum', upload=upload, crc32='00000000')
        assert not command('documents')['documents']
        made = command('importFinish', upload=upload, crc32=digest)
        path = made['path']
        cursor = command('open', path=path)['cursor']
        for i in range(14):
            command('move', cursor=cursor, position=0, offset=len(payload))
        owner.close()
        pages = list((folder/'data').glob('*.?????????'))
        assert len(pages) == 1, pages
        port = run.start()
        assert command('exportBegin', path=path)['crc32'] == digest
        for offset in range(0, len(payload), 12288):
            reply = command('exportChunk', path=path, baseRevision=0, offset=offset)
            assert payload[offset:offset+12288] == bytes.fromhex(reply['data'])
        print('PASS checksum mismatch stays hidden, committed import survives multiple checkpoints, '
              'one active snapshot, exact export')


if __name__ == '__main__':
    with TemporaryDirectory() as scratch:
        check(tree(), Path(scratch))
