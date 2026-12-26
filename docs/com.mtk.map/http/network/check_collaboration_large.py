"""T3 + T5. Real HTTP owner, byte-for-byte transfer and two editing cursors."""
import argparse
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic
from zlib import crc32

from check_collaboration_link import Run, TOKENS, rss_kib
from check_restart import call


CHUNK = 12288
MIB = 1024**2
TOKEN = 'волна'
SUBSTITUTE = 'река'
HEAD = 'первая строка\r\n'.encode()
TAIL = 'last\n'.encode()


def checksum(data):
    return f'{crc32(data):08x}'


class Owner:
    def __init__(self, exe, folder, stack, journal):
        self.run = Run(exe, folder, stack, 117, 0, 0)
        if journal:
            self.run.env['LMX_TREE_COMPACT'] = '8'
        else:
            del self.run.env['LMX_TREE_JOURNAL_KEYS'], self.run.env['LMX_TREE_JOURNAL_DATA']
        self.serial = 0
        self.port = self.run.start()

    def ask(self, who, op, error=None, **args):
        self.serial += 1
        key = f'Wlarge_{self.serial:012d}'
        try:
            answer = call(self.port, TOKENS[who], key, op, **args)
        except Exception:
            self.run.health(op)
            raise
        assert answer.get('error') == error and answer['ok'] == (error is None), (who, op, answer)
        return answer

    def upload(self, data, restart):
        def send(op, **args):
            return self.ask('root', op, upload='0123'*8, **args)

        size = len(data)
        self.ask('alice', 'importBegin', upload='fedc'*8, title='x', bytes=1, error='denied')
        send('importBegin', title='Заметки.txt', bytes=size)
        send('importChunk', offset=1, data='41', error='badChunk')
        send('importChunk', offset=0, data='00', error='badText')
        for pos in range(0, size, CHUNK):
            piece = data[pos:pos+CHUNK]
            answer = send('importChunk', offset=pos, data=piece.hex())
            assert answer['received'] == pos+len(piece)
            if pos == 0:
                assert send('importChunk', offset=pos, data=piece.hex()) == answer
                send('importChunk', offset=0, data='41', error='badChunk')
                send('importFinish', crc32=checksum(piece), error='badChunk')
                if restart:
                    self.port = self.run.start()
                assert not self.ask('root', 'documents')['documents']
        send('importFinish', crc32='ffffffff', error='badChecksum')
        assert not self.ask('root', 'documents')['documents']
        done = send('importFinish', crc32=checksum(data))
        assert done['bytes'] == size and done['revision'] == 0 and 'cells' not in done
        self.path = done['path']
        assert len(self.ask('root', 'documents')['documents']) == 1

    def export(self, expected, rev):
        out = self.ask('alice', 'exportBegin', path=self.path)
        assert out['revision'] == rev and out['bytes'] == len(expected)
        crc = 0
        for offset in range(0, len(expected), CHUNK):
            part = self.ask('alice', 'exportChunk', path=self.path, offset=offset,
                            baseRevision=rev, limit=CHUNK)
            raw = bytes.fromhex(part['data'])
            assert raw == expected[offset:offset+CHUNK] and part['offset'] == offset
            crc = crc32(raw, crc)
        assert f'{crc:08x}' == out['crc32'] == checksum(expected)


def check(exe, folder, mib, journal):
    # Deliberately split a Cyrillic character across the first two chunks.
    size = mib*MIB
    offset = CHUNK-1
    occurrences = 1000 if mib == 10 else 3
    step = (size-offset-32)//occurrences
    data = bytearray(b'x'*size)
    pos = [offset+i*step for i in range(occurrences)]
    for start in pos:
        data[start:start+len(TOKEN.encode())] = TOKEN.encode()
    data[-4:] = b'\r\n!\n'
    source = bytes(data)
    del data
    with ExitStack() as stack:
        client = Owner(exe, folder, stack, journal)
        ask = client.ask
        initial = rss_kib(client.run.child.pid)
        t0 = monotonic()
        client.upload(source, journal)
        t1 = monotonic()
        path = client.path
        for who in ('alice', 'bob', 'agent'):
            ask('root', 'setRole', path=path, subject=who, role='edit')
        rss = rss_kib(client.run.child.pid)
        t2 = monotonic()
        opened = ask('alice', 'open', path=path)
        a = opened['cursor']
        assert opened['large'] and opened['bytes'] == size and opened['beginByte'] == 0
        assert len(opened['cells'][0].encode()) <= 4099
        t3 = monotonic()
        b = ask('bob', 'open', path=path, offset=size)['cursor']
        snap = ask('bob', 'snapshot', cursor=b, atByte=size)
        assert snap['endByte'] == size and snap['cells'][0].encode() == source[snap['beginByte']:]
        assert ask('bob', 'presence', cursor=b, baseRevision=0, caret=size)['caret'] == size
        t4 = monotonic()
        answer = ask('agent', 'find', path=path, query=TOKEN, fromByte=0)
        assert answer['beginByte'] == offset and answer['count'] == occurrences, answer
        assert ask('alice', 'find', cursor=a, query=TOKEN,
                   fromByte=offset, backward=True)['beginByte'] == pos[-1]
        assert ask('alice', 'find', cursor=a, query=TOKEN,
                   fromByte=answer['endByte'])['beginByte'] == pos[1]
        t5 = monotonic()
        window = ask('agent', 'fragment', path=path, atByte=offset, radius=13)
        assert window['text'].encode() == source[window['beginByte']:window['endByte']]
        assert TOKEN in window['text']
        ask('agent', 'fragment', path=path, beginByte=offset+1, endByte=offset+6,
            error='badPosition')
        ask('agent', 'fragment', path=path, beginByte=size-3, endByte=size,
            error='badPosition')
        t6 = monotonic()
        edited = ask('alice', 'edit', cursor=a, baseRevision=0, beginByte=0,
                     endByte=0, text=HEAD.decode())
        assert edited['revision'] == 1 and edited['cells'][0].startswith(HEAD.decode())
        last = ask('bob', 'edit', cursor=b, baseRevision=0, beginByte=size,
                   endByte=size, text=TAIL.decode())
        assert last['revision'] == 2 and last['cells'][0].endswith(TAIL.decode())
        assert last['caret'] == size+len(HEAD)+len(TAIL)
        t7 = monotonic()
        ask('alice', 'exportChunk', path=path, offset=0, baseRevision=0, error='staleRevision')
        client.export(HEAD+source+TAIL, 2)
        t8 = monotonic()
        print(f'PASS T3 {mib} MiB, import_s={t1-t0:.2f}, export_s={t8-t7:.2f}, '
              f'open_ms={1000*(t3-t2):.1f}, end_ms={1000*(t4-t3):.1f}, '
              f'three_finds_ms={1000*(t5-t4):.1f}, two_edits_ms={1000*(t7-t6):.1f}, '
              f'initial_KiB={initial}, loaded_KiB={rss}, final_KiB={rss_kib(client.run.child.pid)}',
              flush=True)

        # Bob writes after the find returned, both inside a match and
        # outside all other matches. Newly added occurrences must survive.
        hit = len(HEAD)+pos[1]
        token = TOKEN.encode()
        ask('bob', 'edit', cursor=b, baseRevision=2, beginByte=hit,
            endByte=hit+len(token), text='Bob')
        ask('bob', 'edit', cursor=b, baseRevision=3, beginByte=0,
            endByte=0, text=TOKEN+' ')
        body = source[:pos[1]] + b'Bob' + source[pos[1]+len(token):]
        lead = token+b' '+HEAD
        concurrent = lead+body+TAIL
        expected = lead+body.replace(token, SUBSTITUTE.encode())+TAIL
        t9 = monotonic()
        result = ask('alice', 'replace', cursor=a, query=TOKEN, text=SUBSTITUTE,
                     all=True, baseRevision=2)
        assert result['revision'] == 5 and result['changed'] == occurrences-1, result
        assert result['skipped'] == [hit] and result['skippedAt'] == [expected.index(b'Bob')], result
        assert ask('agent', 'exportBegin', path=path)['crc32'] == checksum(expected)
        assert ask('agent', 'find', path=path, query=TOKEN)['count'] == 1
        # Another insertion between changed sites must survive a single undo.
        place = len(lead)+offset+100
        ask('bob', 'edit', cursor=b, baseRevision=5, beginByte=place, endByte=place, text='!')
        original_place = place+len(token)-len(SUBSTITUTE.encode())
        undone = concurrent[:original_place] + b'!' + concurrent[original_place:]
        other = expected[:place] + b'!' + expected[place:]
        undo = ask('alice', 'undo', cursor=a, baseRevision=6)
        assert undo['revision'] == 7
        assert ask('bob', 'exportBegin', path=path)['crc32'] == checksum(undone)
        assert ask('alice', 'redo', cursor=a, baseRevision=7)['revision'] == 8
        assert ask('agent', 'exportBegin', path=path)['crc32'] == checksum(other)
        old = ask('alice', 'version', path=path, revision=0, atByte=offset)
        assert old['text'].encode() == source[old['beginByte']:old['endByte']]
        if journal:
            client.port = client.run.start()
            assert ask('alice', 'exportBegin', path=path)['crc32'] == checksum(other)
            assert ask('bob', 'snapshot', cursor=b)['revision'] == 8
        print(f'PASS T5 {mib} MiB, matches={occurrences}, skipped=1, '
              f'other writer, one undo/redo, history, journal={journal}, elapsed_s={monotonic()-t9:.2f}',
              flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tree', type=Path)
    cli.add_argument('--sizes', nargs='+', type=int, default=[1,10,50])
    cli.add_argument('--journal', action='store_true', help='Restart during and after upload')
    args = cli.parse_args()
    if not __debug__ or min(args.sizes) < 1 or max(args.sizes) > 63:
        cli.error('enable assertions and choose 1..63 MiB')
    for size in args.sizes:
        with TemporaryDirectory() as folder:
            check(args.tree.resolve(), Path(folder), size, args.journal)


if __name__ == '__main__':
    main()
