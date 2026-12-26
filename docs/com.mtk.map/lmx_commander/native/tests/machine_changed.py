"""Two F6 regressions against a real owner with private test files.

python3 -B tests/machine_changed.py /path/to/lmx_commander /path/to/tree/product/lmx
"""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from machine import Terminal, network, policy, F6, ENTER, ESC
from machine_group import controls, snapshot, HOME, INS, CLEAR


def check(commander, tree, base):
    left = base / 'Left'
    left.mkdir()
    (base / 'Right').mkdir()
    with network(tree, base) as (remote, doc, config):
        policy(doc, 'see read write')
        branch = remote / 'A' / 'B'
        branch.mkdir(parents=True)
        (branch / 'x').write_bytes(b'child')
        (remote / 'A' / 'sibling').write_bytes(b'also selected')
        source, copy = remote / 'note.bin', left / 'note.bin'
        source.write_bytes(b'original')
        terminal = Terminal(commander, base, TMPDIR=str(base), **config)
        try:
            press, entry = controls(terminal)
            # +A -A/B +A/B/x. A path needed to reach x becomes a file.
            press(entry('A', True) + INS, '1 selected')
            press(ENTER, 'sibling')
            press(entry('B', True, marked=True) + INS, '1 selected')
            press(ENTER, 'desk:/A/B')
            press(entry('x', True) + INS, '2 selected')
            press(HOME + ENTER, 'sibling')
            press(HOME + ENTER, 'note.bin')
            branch.rename(base / 'aside')
            branch.write_bytes(b'replacement')
            before = snapshot(remote)
            page = press(F6, 'Cannot prepare group')
            assert 'Y Confirm' not in page and not snapshot(left)
            assert snapshot(remote) == before and (base / 'aside' / 'x').read_bytes() == b'child'
            print('PASS F6 refuses a file substituted for a mixed directory', flush=True)

            # Let F6 publish the local copy but refuse the remote deletion.
            press(CLEAR, 'Ins Mark')
            press(entry(source.name, True) + F6, 'Y Confirm')
            policy(doc, 'see read')
            page = press('y', 'R Retry')
            assert 'Writing files not allowed' in page, page
            assert copy.read_bytes() == source.read_bytes() == b'original'
            copy.rename(base / 'old-copy')
            copy.write_bytes(b'changed!')  # A different file of the same length.
            policy(doc, 'see read write')
            page = press('r', 'Cannot verify destination')
            assert 'R Retry' in page, page
            press(ESC, 'desk:/')
            assert source.read_bytes() == b'original' and copy.read_bytes() == b'changed!'
            print('PASS F6 retry keeps the source when the published copy has changed')
        finally:
            terminal.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
