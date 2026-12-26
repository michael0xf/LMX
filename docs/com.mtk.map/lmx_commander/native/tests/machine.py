"""Real Commander PTY and a separate owner on loopback; keyboard only.

python3 -B tests/machine.py /path/to/lmx_commander /path/to/tree/product/lmx
"""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from terminal import Terminal

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'http' / 'network'))
from check_machine import network, policy

ALT_F2, TAB, ENTER, ESC = '\033[1;3Q', '\t', '\r', '\033'
FIRST = '\033[H\033[B'  # Home selects "..", then Down selects the only child.
F2, F3, F4 = '\033OQ', '\033OR', '\033OS'
F5, F6, F7, F8 = ('\033[' + n + '~' for n in ('15', '17', '18', '19'))


def check(commander, owner, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir()
    right.mkdir()
    with network(owner, root) as (share, doc, config):
        policy(doc, 'see read write')
        local, remote = left / 'order.lmx', share / 'order.lmx'
        # Cross a 16 KiB transfer boundary even during the ordinary F4 save.
        old = b'order:\r\n    id: "PTY-718"\r\n' + b'# line of text for a transfer\r\n' * 560
        remote.write_bytes(old)
        term = Terminal(commander, root, **config)

        def press(keys, text):
            term.send(keys)
            return term.wait(text, timeout=30)

        def confirm(keys, before, after):
            press(keys, 'Y Confirm')
            assert (local.exists(), remote.exists()) == before
            press('y', 'Done')
            assert (local.exists(), remote.exists()) == after
            for file in (local, remote):
                if file.exists():
                    assert file.read_bytes() == saved, file

        try:
            term.wait('/demo/Left')
            press(ALT_F2, 'desk')
            opened = press('\033[B' + ENTER, 'desk:/')
            assert 'order.lmx' in opened and '/demo/Left' in opened, opened
            view = press(FIRST + F3, 'PTY-718')
            assert 'PTY-718' in '\n'.join(line[:term.w // 2] for line in view.splitlines()), view
            press(ESC, '/demo/Left')
            press(FIRST + F4, 'Edit  ')
            press('# запись' + ENTER, 'Edit *')
            press(F2, 'SAVE')
            assert remote.read_bytes() == old
            press('y', 'Saved')
            saved = '# запись\r\n'.encode() + old
            assert remote.read_bytes() == saved
            press(ESC, '/demo/Left')
            print('PASS remote F3 in opposite panel and F4/F2 UTF-8 save')

            # Both panes contain at most one entry besides their parent.
            # Confirm each action against both filesystems, including F6 source removal.
            here, there, both = (True, False), (False, True), (True, True)
            confirm(FIRST + F5, there, both)
            confirm(FIRST + F8, both, here)
            confirm(TAB + FIRST + F5, here, both)
            confirm(FIRST + F8, both, there)
            confirm(TAB + FIRST + F6, there, here)
            confirm(TAB + FIRST + F6, here, there)
            confirm(TAB + FIRST + F8, there, (False, False))
            print('PASS F5 and F6 in both directions, F8 follows the active side')

            press(F7, 'Destination')
            press('box' + ENTER, 'Y Confirm')
            assert not (share / 'box').exists()
            press('Y', 'Done')
            assert (share / 'box').is_dir() and not (left / 'box').exists()
            press(FIRST + ENTER, 'desk:/box')
            press('\033[H' + ENTER, 'box')
            press(FIRST + F8, 'Y Confirm')
            press('Y', 'Done')
            assert not list(share.iterdir()) and not list(right.iterdir()) and not list(left.iterdir())
            print('PASS remote F7, Enter, parent and F8 on an empty directory')
        finally:
            term.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
