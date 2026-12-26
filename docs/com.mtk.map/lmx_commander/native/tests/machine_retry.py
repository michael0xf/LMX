"""Change permissions and interrupt a live upload, using only a test user's files."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time

sys.dont_write_bytecode = True
from machine import Terminal, network, policy, ALT_F2, FIRST, F2, F3, F4, F5, F8, ESC, ENTER


def verify(commander, tree, base):
    left, right = base/'Left', base/'Right'
    left.mkdir()
    right.mkdir()
    upload = left/'payload.bin'
    upload.write_bytes(bytes(range(256))*960)
    with network(tree, base) as (files, doc, config):
        remote = files/'before.txt'
        remote.write_bytes(b'complete\n')
        term = Terminal(commander, base, TMPDIR=str(base), **config)

        def press(keys, label):
            term.send(keys)
            return term.wait(label, timeout=30)

        try:
            term.wait('payload.bin')
            press(ALT_F2, 'desk')
            press('\033[B'+ENTER, 'Directory listing not allowed')
            policy(doc, 'see')
            press(ENTER, 'before.txt')
            press(FIRST+F3, 'Reading files not allowed')
            press(F8, 'Writing files not allowed')
            press('\033v', 'Starting programs not allowed')
            policy(doc, 'see read')
            press(F3, 'complete')
            press(F4, 'Writing files not allowed')
            press(ESC, 'before.txt')
            assert remote.read_bytes() == b'complete\n'
            print('PASS view, edit, delete and launch refusals on the active panel')

            policy(doc, 'see read write')
            press(FIRST+F4, 'Edit  ')
            press('X', 'Edit *')
            press(F2, 'SAVE')
            remote.write_bytes(b'other writer\n')
            page = press('y', 'File changed')
            assert 'R Retry' in page
            press(ESC, 'Edit *')
            press(ESC, 'Y Confirm')
            press('y', 'before.txt')
            assert remote.read_bytes() == b'other writer\n'
            assert not list(base.glob('.lmx-part-*'))
            print('PASS concurrent edit kept, unsaved changes require explicit discard')

            press('\t'+FIRST+F5, 'Y Confirm')
            term.raw = b''
            term.send('y')
            end = time.monotonic()+30
            while b'16384 bytes' not in term.raw:
                assert time.monotonic() < end, term.frame()
                term.read_output(.01)
            policy(doc, 'see read')
            page = term.wait('R Retry', timeout=30)
            assert 'Writing files not allowed' in page, page
            destination = files/upload.name
            parts = list(files.glob('.lmx-part-*'))
            assert not destination.exists() and len(parts) == 1
            offset = parts[0].stat().st_size
            assert 0 < offset < upload.stat().st_size
            policy(doc, 'see read write')
            press('r', 'Done')
            assert destination.read_bytes() == upload.read_bytes()
            assert not list(files.glob('.lmx-part-*'))
            print('PASS unpublished partial upload, R continued from', offset, 'bytes')
        finally:
            term.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: machine_retry.py COMMANDER TREE_OWNER')
    with TemporaryDirectory() as tmp:
        verify(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
