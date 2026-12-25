"""Test the on-screen choices on a real file conflict, FIFO and second volume."""
from pathlib import Path
import os
import sys
import tempfile

sys.dont_write_bytecode = True
from actions import Terminal, F5, F6, F8, DOWN, ESC


def check(exe, root, cross=None):
    left = root / 'Left'
    right = root / 'Right'
    source = left / 'folder'
    source.mkdir(parents=True)
    if cross is None:
        right.mkdir()
    else:
        right.symlink_to(cross)
    dest = right / 'folder'
    (source / 'file').write_bytes(b'a')
    (source / 'next').write_bytes(b'b')
    if cross is None:
        (source / 'loop').symlink_to('.')
        os.mkfifo(source / 'pipe')
        dest.mkdir()
        (dest / 'file').write_bytes(b'hold')
    term = Terminal(exe, root)

    def do(key, expect):
        term.send(key)
        return term.wait(expect)

    try:
        term.resize(160, 22)
        term.wait('folder')
        if cross is None:
            do(DOWN + F5, 'COPY')
            do('Y', 'S Skip')
            screen = do('s', 'Skipped 2')
            screen += do(DOWN, 'Skipped 2')
            assert 'folder/pipe' in screen and 'folder/file' in screen, screen
            do(ESC, 'folder')
            assert os.readlink(dest / 'loop') == '.'
            assert (dest / 'file').read_bytes() == b'hold' and not (dest / 'pipe').exists()
        else:
            do(DOWN + F6, 'MOVE')
            do('Y', 'Review copy only')
            do('C', 'COPY')
            assert not dest.exists() and source.exists()
            do('y', 'Inspect both trees')
            assert (source / 'file').read_bytes() == (dest / 'file').read_bytes()
            do(F8, 'DELETE')
            do(ESC, 'Cancelled')
            assert source.exists()
            do(F8, 'DELETE')
            do('y', 'Done')
            assert not source.exists() and (dest / 'file').read_bytes() == b'a'
        assert (dest / 'next').read_bytes() == b'b'
    finally:
        term.close()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    exe = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        check(exe, Path(tmp))
    print('PASS: skip conflict, list skipped names, preserve link and special file policy')
    with tempfile.TemporaryDirectory() as tmp:
        if os.access('/dev/shm', os.W_OK) and os.stat(tmp).st_dev != os.stat('/dev/shm').st_dev:
            with tempfile.TemporaryDirectory(dir='/dev/shm') as volume:
                check(exe, Path(tmp), Path(volume))
            print('PASS: EXDEV, confirm copy only, cancel then explicitly confirm deletion')
        else:
            print('SKIP: no separate writable /dev/shm')
