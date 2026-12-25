"""Use only the real terminal and a private document tree."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

F2, F3, F4, ESC = '\033OQ', '\033OR', '\033OS', '\033'


def same_size_conflict(exe):
    # ctime changes even though the name, identity and byte count stay put.
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        path = root / 'Left' / 'one.txt'
        path.write_bytes(b'first')
        before = path.stat()
        term = Terminal(exe, root)
        try:
            term.wait('one.txt')
            term.send('\033[B' + F4)
            term.wait('Edit  ')
            term.send('mine')
            term.wait('Edit *')
            with path.open('r+b') as f:
                f.write(b'other')
            after = path.stat()
            assert (before.st_ino, before.st_size) == (after.st_ino, after.st_size)
            assert before.st_ctime_ns != after.st_ctime_ns, 'ctime unchanged on this filesystem'
            term.send(F2)
            term.wait('SAVE')
            term.send('Y')
            term.wait('Conflict')
            assert path.read_bytes() == b'other'
            term.send(ESC)
            term.wait('Edit *')
            term.send(ESC)
            term.wait('DISCARD CHANGES')
            term.send('y')
            term.wait('/demo/Right')
        finally:
            term.close()
    print('PASS: detected external write to the same inode without a size change')


def run(exe, output=None):
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        path = root / 'Left' / 'order.lmx'
        old = 'order:\r\n    id: "A17"\r\n    city: "Киев"\r\n'.encode()
        path.write_bytes(old)
        term = Terminal(exe, root)

        def do(keys, expected, snapshot=None):
            term.send(keys)
            frame = term.wait(expected)
            if snapshot and output:
                Path(output, snapshot + '.txt').write_bytes((frame.rstrip() + '\n').encode())
            return frame

        try:
            term.wait('order.lmx')
            view = do('\033[B' + F3, 'Киев', 'view')
            assert view.index('View  /demo/Left') > view.index('/demo/Left')
            assert '3  city' not in view and 'order:' in view
            do('\x07', 'Find text')
            do('Киев\r', '3:12')
            assert '/demo/Right' not in do(F3, 'Киев')
            do(F3, 'Киев')
            do(ESC, '/demo/Right')
            do(F4, 'Edit  ')
            do('# Тест\r', '2:1', 'edit')
            do(F2, 'SAVE')
            assert path.read_bytes() == old
            do(ESC, 'Cancelled')
            do(F2, 'SAVE')
            do('Y', 'Saved')
            saved = path.read_bytes()
            assert saved == '# Тест\r\n'.encode() + old, saved
            do('x', 'Edit *')
            do(ESC, 'DISCARD CHANGES')
            do('y', '/demo/Right')
            assert saved == path.read_bytes()
            do(F4, 'Edit  ')
            do('NEW', 'Edit *')
            path.rename(root / 'Left' / 'snapshot')
            path.write_bytes(b'changed externally\n')
            do(F2, 'SAVE')
            do('Y', 'Conflict')
            do('r', 'Conflict')
            do('a', 'Destination')
            do('alternative.lmx\r', 'alternative.lmx')
            assert not (root / 'Left' / 'alternative.lmx').exists()
            do('Y', 'Saved')
            assert path.read_bytes() == b'changed externally\n'
            assert (root / 'Left' / 'alternative.lmx').read_bytes() == b'NEW' + saved
            do(ESC, '/demo/Right')
        finally:
            term.close()
    same_size_conflict(exe)
    print('PASS: opposite viewer, expand, find, edit, save, cancel, discard, conflict, Save As')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
