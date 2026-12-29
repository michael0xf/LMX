"""Run with python3 zip_limits.py /path/to/lmx_commander on a PTY host."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_BZIP2, ZIP_DEFLATED

from terminal import Terminal


def exercise(exe, root):
    archive = root / 'Left' / 'all.zip'
    peer = root / 'Right'
    archive.parent.mkdir()
    peer.mkdir()
    # Reach the production budget exactly, without a 1 GiB fixture on disk.
    chunk = bytes(1024 * 1024)
    with ZipFile(archive, 'w', compression=ZIP_DEFLATED, compresslevel=1) as z:
        for i in range(4):
            with z.open(f'part{i}', 'w') as member:
                for _ in range(256):
                    member.write(chunk)
        z.writestr('extra', 'a')
        z.writestr('folder/', '')
        z.writestr('other.dat', 'abc', compress_type=ZIP_BZIP2)
        z.writestr('tail.txt', 'tail')
    original = archive.read_bytes()
    stamp = archive.stat().st_mtime_ns
    t = Terminal(exe, root)
    try:
        t.resize(170, 37)
        t.wait('all.zip', timeout=40)
        t.send('\033[B\033y\033[F' + '\033[A' * 18 + '\r')
        frame = t.wait('Проверено 4 · проблем 3', timeout=120)
        for label in ('Лимит 1 ГиБ  extra', 'Каталог  folder/',
                      'Не поддерживается  other.dat', 'Лимит 1 ГиБ  tail.txt',
                      'Прочитано данных 1073741824 байт'):
            assert label in frame, frame
        t.send('\033[18~' * 2)
        t.wait('7 / 8  other.dat')
        t.send('\033[17~')
        t.wait('5 / 8  extra')
        assert archive.read_bytes() == original and archive.stat().st_mtime_ns == stamp
        assert list(archive.parent.iterdir()) == [archive] and not list(peer.iterdir())
        archive.write_bytes(b'changed')
        assert 'Проверено 4' not in t.wait('Архив изменён', timeout=5)
        t.send('\033[15~')
        t.wait('Не удалось открыть ZIP')
        t.send('\033')
        t.wait('all.zip')
    finally:
        t.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as tmp:
        exercise(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS ZIP 1 GiB, skip reasons, F6/F7, source and idle refresh')
