"""POSIX Commander and a live paired machine. Pass Commander, then the tree executable."""
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
import sys

sys.dont_write_bytecode = True
from terminal import Terminal

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'http' / 'network'))
from check_machine import network, policy
from term.check_programs import share

PLACES, DOWN, ENTER = '\033[1;3Q', '\033[B', '\r'
OPEN, DETACH, CLOSE = '\033v', '\033d', '\033q'


def run(commander, tree, root):
    program = which('cat')
    assert program, 'This test needs cat'
    for side in ('Left', 'Right'):
        (root / side).mkdir()
    (root / 'Left' / 'local.txt').touch()
    with network(tree, root, str(Path(program).resolve())) as (files, doc, config):
        policy(doc, 'see launch')
        (files / 'remote.txt').touch()
        tty = Terminal(commander, root, **config)

        def press(keys, expected, count=1):
            tty.send(keys)
            page = tty.wait(expected, timeout=20, occurrences=count)
            assert 'local.txt' in page, page
            return page

        def directory(keys):
            page = press(keys, 'remote.txt')
            assert 'desk:/' in page and 'Alt+D Detach' not in page, page

        def echo(keys, marker):
            # The terminal driver echoes the line once and cat prints it again.
            page = press(keys, marker, 2)
            assert 'main / Root' in page and page.count(marker) == 2, page
            return page

        try:
            tty.fit_path('Left/local.txt', 160, 24)
            tty.wait('local.txt')
            press(PLACES, 'desk')
            directory(DOWN + ENTER)
            press(OPEN + ENTER, 'main / Root')
            first = 'paired-first'
            echo(first + ENTER, first)
            directory(DETACH)
            # Accept the default name again, without resending the first line.
            echo(OPEN + ENTER, first)
            second = 'paired-second'
            assert echo(second + ENTER, second).count(first) == 2
            directory(CLOSE)
            # Closing the program must retire the transcript as well.
            press(OPEN + ENTER, 'main / Root')
            page = echo('fresh-line' + ENTER, 'fresh-line')
            assert first not in page and second not in page, page
            directory(CLOSE)

            # A listed program is chosen by alias, including on reconnect.
            executable = str(Path(program).resolve())
            hidden = ('hidden', executable, 'slot3')
            share(doc, 'see launch', [('echo', executable, 'slot2'), hidden])
            tty.send(OPEN)
            page = tty.wait('Program/session', timeout=20)
            assert 'echo' in page and 'hidden' not in page and executable not in page, page
            directory('hidden/main' + ENTER)
            press(OPEN + 'echo/work' + ENTER, 'echo/work / Root')
            press('paired-alias' + ENTER, 'paired-alias', 2)
            directory(DETACH)
            page = press(OPEN + 'echo/work' + ENTER, 'paired-alias', 2)
            assert 'echo/work / Root' in page, page
            share(doc, 'see launch', [hidden])
            tty.wait('Program not allowed', timeout=20)
            directory('\033')
            press(OPEN, 'No programs available')
        finally:
            tty.close()
    print('PASS Commander paired terminal, live echo, detach, resume, fresh session, alias selection and revocation')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('Run with assertions enabled: machine_terminal.py COMMANDER TREE')
    with TemporaryDirectory() as tmp:
        run(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
