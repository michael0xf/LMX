"""Live paired terminal. Usage: machine_terminal.py COMMANDER TREE [MACHINE_ECHO]

Windows needs a native Python and a C compiler (CC or tcc), or a prebuilt
copy of tests/machine_echo.c passed as the optional third path.
"""
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

sys.dont_write_bytecode = True
from machine_console import Terminal, PLACES, OWNER, ENTER
from check_machine import network, policy
from term.check_programs import share

OPEN, DETACH, CLOSE = '\033v', '\033d', '\033q'


def run(commander, tree, root, fixture=None):
    if os.name == 'nt' and fixture is None:
        fixture = root / 'machine_echo.exe'
        cc = os.environ.get('CC') or 'tcc'
        subprocess.run([cc, Path(__file__).with_name('machine_echo.c').resolve(),
                        '-o', fixture], check=True, timeout=60)
    program = fixture or which('cat')
    assert program, 'Supply a compiled machine_echo fixture or install cat'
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

        def echo(keys, marker, title='main'):
            # With cat, require both the POSIX line echo and its output.
            # The fixture marks its own response regardless of ConPTY echo.
            needle, count = ('reply:' + marker, 1) if fixture else (marker, 2)
            page = press(keys, needle, count)
            assert title + ' / Root' in page and page.count(needle) == count, page
            return page

        try:
            tty.fit_path('Left/local.txt', 160, 24)
            tty.wait('local.txt')
            press(PLACES, 'Places')
            directory(OWNER + ENTER)
            press(OPEN + ENTER, 'main / Root')
            first = 'paired-first'
            echo(first + ENTER, first)
            directory(DETACH)
            # Accept the default name again, without resending the first line.
            echo(OPEN + ENTER, first)
            second = 'paired-second'
            page = echo(second + ENTER, second)
            assert ('reply:' + first in page if fixture else page.count(first) == 2), page
            directory(CLOSE)
            # Closing the program must retire the transcript as well.
            press(OPEN + ENTER, 'main / Root')
            page = echo('fresh-line' + ENTER, 'fresh-line')
            assert first not in page and second not in page, page
            directory(CLOSE)

            # A listed program is chosen by alias, including on reconnect.
            executable = Path(program).resolve().as_posix()
            hidden = ('hidden', executable, 'slot3')
            share(doc, 'see launch', [('echo', executable, 'slot2'), hidden])
            tty.send(OPEN)
            page = tty.wait('Program/session', timeout=20)
            assert 'echo' in page and 'hidden' not in page and executable not in page, page
            directory('hidden/main' + ENTER)
            press(OPEN + 'echo/work' + ENTER, 'echo/work / Root')
            echo('paired-alias' + ENTER, 'paired-alias', 'echo/work')
            directory(DETACH)
            echo(OPEN + 'echo/work' + ENTER, 'paired-alias', 'echo/work')
            share(doc, 'see launch', [hidden])
            tty.wait('Program not allowed', timeout=20)
            directory('\033')
            press(OPEN, 'No programs available')
        finally:
            tty.close()
    print('PASS Commander paired terminal, live echo, detach, resume, fresh session, alias selection and revocation')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    with TemporaryDirectory() as tmp:
        run(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve(),
            Path(sys.argv[3]).resolve() if len(sys.argv) == 4 else None)
