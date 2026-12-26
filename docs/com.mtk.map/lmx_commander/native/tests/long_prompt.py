"""Narrow confirmations must work even if a single component fills the window."""
import sys
import tempfile
from pathlib import Path
from terminal import Terminal

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    for side in ('Left', 'Right'):
        (root / side).mkdir()
    name = 'prefix-' + '界' * 48 + '-tail.txt'
    source = root / 'Left' / name
    target = root / 'Right' / name
    source.write_text('original\n')
    t = Terminal(Path(sys.argv[1]).resolve(), root)
    try:
        t.wait('prefix')
        t.resize(45, 11)
        t.send('\033[B\033OS')
        t.wait('Edit  ')
        t.send('changed')
        t.wait('Edit *')
        t.send('\033')
        frame = t.wait('DISCARD CHANGES')
        assert 'Y Confirm' in frame and '-tail.txt' in frame, frame
        t.send('\033[H')
        t.wait('prefix')
        t.send('\033[F')
        t.wait('-tail.txt')
        t.send('y')
        t.wait('prefix')
        assert source.read_text() == 'original\n'
        t.send('\033[15~')
        t.wait('Y Confirm')
        t.send('Y')
        t.wait('Done')
        assert target.read_bytes() == source.read_bytes()
        t.send('\033[2~\033[19~')
        t.wait('Group  DELETE')
        t.send('\033')
        t.wait('Cancelled')
        assert source.exists()
        t.send('\033[19~')
        t.wait('Group  DELETE')
        t.send('y')
        t.wait('Done')
        assert not source.exists() and target.exists()
        print('PASS narrow discard, inspect, copy and group cancel/delete with wide names')
    finally:
        t.close()
