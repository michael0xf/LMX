"""T3/T5. Use real panel pipes, bounded owner windows and two independent editors."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from machine_console import ENTER, Terminal
from check_collaboration import KEYS, session
from check_editor import ESC, F2, F4, F5, TREE, press, visible, wait_frame
from live import F7, F9, UNDO, view
from live_files import CLEAR, F3
from live_documents import F6
from test_keys import commander_client

FIND, HOME, END, DELETE = '\x06', '\033[1;5H', '\033[1;5F', '\033[3~'
MIB = 1024 * 1024


def source(size):
    # Place a UTF-8 scalar across the first 12 KiB boundary and a search
    # token across the third. Neither boundaries nor windows imply lines.
    line = b'.' * 63 + b'\n'
    data = bytearray(line * (size * MIB // len(line)))
    data[:6] = b'BEGIN\n'
    data[12287:12291] = '🫖'.encode()
    data[-8:] = b'\r\nLAST!!'
    first = 3 * 12288 - 2
    stride = ((len(data) - first - 128) // 1000) // 64 * 64
    for i in range(1000):
        at = first + i * stride
        data[at:at+6] = b'needle'
    assert data.count(b'needle') == 1000
    return bytes(data), first, stride


def memory(term):
    if sys.platform == 'linux':
        try:
            status = Path(f'/proc/{term.app.pid}/status').read_text().splitlines()
        except OSError:
            return None
        return next((int(line.split()[1]) for line in status if line.startswith('VmRSS:')), None)
    return None


def interrupted(exe, tree, terminal):
    # Disconnect after the owner accepted a block. R must retry the same
    # frame, while only a fully verified document or file may become visible.
    from check_collaboration_relay import relay

    with session(tree) as s, relay(s.port) as wire, TemporaryDirectory() as directory:
        root = Path(directory)
        left = root / 'Left'
        left.mkdir()
        (root / 'Right').mkdir()
        data = ('начало\r\n' * 3200).encode()
        (left / 'probe.txt').write_bytes(data)
        a = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                     LMX_TREE_TOKEN=KEYS['root'], LMX_TREE_PORT=str(wire.port), LMX_TREE_IP='127.0.0.1')
        try:
            a.wait('probe.txt', timeout=45)
            press(a, TREE, 'F3 Open file')
            press(a, F3, 'Open local file')
            wire.fail_next('drop_and_pause', op='importChunk')
            wire.fail_next('duplicate', op='importFinish')
            press(a, 'probe.txt' + ENTER, 'No reply', 'R Retry')
            assert wire.offline and not s.request('root', 'snapshot')['cells']
            wire.offline = False
            press(a, 'r', 'Edit Mix 0', 'начало')
            assert len(s.request('root', 'documents')['documents']) == 1
            press(a, ESC, 'F4 Edit document')
            press(a, F5, 'Save Mix document')
            wire.fail_next('drop_and_pause', op='exportChunk')
            press(a, CLEAR + 'copy.txt' + ENTER, 'No reply', 'R Retry')
            assert wire.offline and not (left / 'copy.txt').exists()
            wire.offline = False
            press(a, 'r', 'Saved to file')
            assert (left / 'copy.txt').read_bytes() == data
            assert not list(left.glob('.lmx-part-*'))
            for op in ('importChunk', 'exportChunk'):
                frames = [key for kind, name, key in wire.events if name == op and kind != 'offline']
                assert frames[0] == frames[1], list(wire.events)
            assert not wire.forced
            print('PASS resumed both transfers with original IDs, duplicate finish, no partial publication')
        finally:
            a.close()


def multiple(exe, tree, terminal):
    # Two skipped matches at offsets of the old revision. Their current
    # offsets differ because replacement text has a different byte count.
    with session(tree) as s:
        old = 'A мир\nB мир\nC мир\nD мир'
        s.request('root', 'create', profile='text', text=old)
        cursor = s.request('bob', 'open', path='0')['cursor']
        with view(exe, tree, s.port, KEYS['alice'], terminal) as a:
            visible(a, 'Role edit')
            press(a, FIND + 'мир' + ENTER, 'Matches 4', 'Enter Next')
            press(a, '\tМ', '>With М')
            for revision, byte in enumerate((11, 29)):
                s.request('bob', 'edit', cursor=cursor, baseRevision=revision,
                          beginByte=byte, endByte=byte+2, text='М')
            visible(a, 'Rev 2', 'Matches 4')
            press(a, F7, 'Replaced 2   Skipped 2', 'Byte 11   Rev 0', '2:3', 'Enter Next')
            press(a, '\033[6~', 'Byte 29   Rev 0', '4:3', 'Enter Next')
            press(a, '\033[5~', 'Byte 11   Rev 0', '2:3', 'Enter Next')
            press(a, ESC, 'Ctrl+F Find')
            press(a, UNDO, 'Undone', 'Rev 4')
            saved = s.request('root', 'snapshot', path='0')
            assert saved['cells'] == ['A мир\nB Мир\nC мир\nD Мир'], saved
            press(a, FIND + ENTER, 'Matches 2', 'Enter Next')
            s.request('root', 'setRole', path='0', subject='alice', role='read')
            visible(a, 'Role read')
            press(a, F7, 'Edit permission required')
            assert s.request('root', 'snapshot', path='0')['revision'] == 4
            press(a, ESC, 'Read only')
            print('PASS UTF-8 search, previous-revision offsets, both skipped sites and live read-only role')


def search(a, b, first, stride):
    press(a, FIND, '>Find')
    press(a, 'needle' + ENTER, 'Matches 1000', f'Byte {first} ', 'Enter Next')
    press(a, ENTER, f'Byte {first + stride} ', 'Enter Next')
    press(a, F3, f'Byte {first} ', 'Enter Next')
    press(a, '\tfruit', '>With fruit')
    press(a, F4, 'Replaced 1   Skipped 0', 'Enter Next', 'fruit')
    press(a, ESC, 'Ctrl+F Find')
    press(a, UNDO, 'Undone', 'Rev 4')
    visible(b, 'Rev 4')
    press(a, HOME, 'Byte 0/', 'BEGIN')
    press(a, FIND + ENTER, 'Matches 1000', f'Byte {first} ', 'Enter Next')
    # A's visible match set is pinned at revision 4. B changes its first
    # occurrence and publishes before A presses Replace all.
    press(b, HOME, 'Byte 0/', 'BEGIN')
    press(b, FIND + 'needle' + ENTER, 'Matches 1000', f'Byte {first} ', 'Enter Next')
    press(b, ESC, 'Ctrl+F Find')
    press(b, DELETE + 'N', 'Needle')
    press(b, F2, 'Saved', 'Rev 5')
    visible(a, 'Rev 5', 'Matches 1000')
    press(a, F7, 'Replaced 999   Skipped 1', f'Byte {first} ', 'PgUp/PgDn', 'Enter Next')
    press(a, ESC, 'Ctrl+F Find')
    press(a, UNDO, 'Undone', 'Rev 7')
    press(a, HOME, 'Byte 0/', 'BEGIN')
    press(a, FIND + ENTER, 'Matches 999', f'Byte {first + stride} ', 'Enter Next')
    press(a, ESC, 'Ctrl+F Find')
    visible(b, 'Rev 7')
    print('PASS next/previous, one replacement, skip display and one undo of 999 replacements')


def check(exe, tree, terminal=Terminal, sizes=(1, 10, 50)):
    if 1 in sizes:
        interrupted(exe, tree, terminal)
    if 10 in sizes:
        multiple(exe, tree, terminal)
    for size in sizes:
        with session(tree) as s, TemporaryDirectory() as directory:
            root = Path(directory)
            left = root / 'Left'
            left.mkdir()
            (root / 'Right').mkdir()
            data, first, stride = source(size)
            (left / 'input.txt').write_bytes(data)
            a = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                         LMX_TREE_TOKEN=KEYS['root'], LMX_TREE_PORT=str(s.port), LMX_TREE_IP='127.0.0.1')
            try:
                a.wait('input.txt', timeout=45)
                press(a, TREE, 'F3 Open file')
                press(a, F3, 'Open local file')
                if size == 1:
                    press(a, 'input.txt' + ENTER, 'Transfer ')
                    press(a, ESC, 'F3 Open file', absent=('0   [document]',))
                    assert not s.request('root', 'snapshot')['cells']
                    press(a, F3, 'Open local file')
                before = memory(a)
                started = monotonic()
                a.send('input.txt' + ENTER)
                wait_frame(a, ('Edit Mix 0', f'Byte 0/{len(data)}', 'BEGIN'), (), 600, sent=True)
                loaded = monotonic()
                after = memory(a)
                visible(a, "Role owner")
                press(a, F9, "Document roles")
                press(a, "bob" + ENTER, "2 Suggest")
                press(a, "3", "Role updated")
                with view(exe, tree, s.port, KEYS['bob'], terminal) as b:
                    press(a, END, f'Byte {len(data)}/{len(data)}', 'LAST!!')
                    press(a, '+', 'LAST!!+')
                    press(b, 'HEAD' + ENTER, 'HEAD\nBEGIN')
                    press(b, F2, 'Saved', 'Rev 1')
                    visible(a, 'Rev 1', 'LAST!!+')
                    press(a, F2, 'Saved', 'Rev 2', 'LAST!!+')
                    visible(b, 'HEAD', 'Rev 2')
                    press(a, HOME, 'Byte 0/', 'HEAD\nBEGIN')
                    first += 5
                    if size == 10:
                        search(a, b, first, stride)
                        data = data.replace(b'needle', b'Needle', 1)
                    else:
                        press(a, FIND + 'needle' + ENTER, 'Matches 1000', f'Byte {first} ', 'Enter Next')
                        press(a, ESC, 'Ctrl+F Find')
                if size == 1:
                    press(a, F6, 'Mix history', 'Enter View')
                    press(a, ENTER, 'Preview revision 2', 'Bytes ')
                    press(a, HOME, 'HEAD\nBEGIN')
                    press(a, END, 'LAST!!+')
                    press(a, ESC, 'Mix history')
                    press(a, ESC, 'Edit Mix 0')
                press(a, ESC, 'F4 Edit document')
                press(a, F5, 'Save Mix document')
                if size == 1:
                    press(a, CLEAR + 'abort.txt' + ENTER, 'Transfer ')
                    press(a, ESC, 'F4 Edit document')
                    assert not (left / 'abort.txt').exists()
                    assert not list(left.glob('.lmx-part-*'))
                    press(a, F5, 'Save Mix document')
                saving = monotonic()
                a.send(CLEAR + 'result.txt' + ENTER)
                wait_frame(a, ('Saved to file',), (), 600, sent=True)
                elapsed = monotonic() - saving
                assert (left / 'result.txt').read_bytes() == b'HEAD\n' + data + b'+'
                assert not list(left.glob('.lmx-part-*'))
                saved = memory(a)
                if before and after and saved:
                    print(f'Commander {size} MiB RSS (KiB): before={before}, open={after}, saved={saved}')
                    # Allow ample headroom for a second view, glyphs and UI caches.
                    # Re-allocating work buffers per packet cost > 180 MiB on 10 MiB.
                    if size >= 10:
                        assert max(after, saved) - before < 32 * 1024, 'Commander RSS grew by >= 32 MiB'
                print(f'PASS {size} MiB, import {loaded-started:.2f}s, export {elapsed:.2f}s, '
                      'two disjoint edits, first and last bytes, full search, byte comparison')
            finally:
                a.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) < 3:
        raise SystemExit('usage: python3 -B tests/live_large.py COMMANDER TREE [MiB ...]')
    check(*[Path(p).resolve() for p in sys.argv[1:3]], sizes=list(map(int, sys.argv[3:])) or (1, 10, 50))
