"""Black-box checks of terminal details through the distributed Commander."""
from pathlib import Path
import os
import sys
import tempfile
import time

sys.dont_write_bytecode = True
from terminal import Terminal


def workspace(root):
    for side in ('Left', 'Right'):
        folder = root / side
        folder.mkdir()
        (folder / (side + '.txt')).write_text('include: "example"\n', encoding='utf8')


def until(path, tty):
    end = time.monotonic() + 7
    while not path.exists() and time.monotonic() < end and tty.app.poll() is None:
        tty.read_output(.01)
    assert path.exists(), (path.name, tty.app.poll(), tty.frame())


def vt_screen(exe):
    # One byte from the real keyboard separates the three pieces of child
    # output. The DSR reply returns on the same PTY as the ordinary keys.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workspace(root)
        folder = root / 'Left'
        (folder / 'vt.sh').write_text(r"""
set -eu
stty raw -echo
stty size > size
next() {
    dd bs=1 count=1 of=/dev/null 2>/dev/null
}
printf 'base\033[?1049h\033[2J\033[3;'
: > first
next
printf '5H\320'
: > second
next
printf '\257'
next
printf '\033[6n'
dd bs=1 count=6 of=dsr 2>/dev/null
printf '\033[?1049l'
next
""")
        tty = Terminal(exe, root)
        try:
            tty.wait('Left.txt')
            tty.resize(28, 10)
            tty.wait()
            tty.send('pty sh vt.sh\r')
            until(folder / 'first', tty)
            assert (folder / 'size').read_text().strip() == '9 28'
            assert 'base' not in tty.wait('sh vt.sh')
            tty.send('1')
            until(folder / 'second', tty)
            assert 'Я' not in tty.wait('sh vt.sh')
            tty.send('2')
            frame = tty.wait('Я')
            # The outer screen reserves row 1 for the command name.
            assert frame.splitlines()[3] == '    Я', frame
            assert tty.raw.endswith(b'\x1b[4;6H\x1b[?25h'), tty.raw[-60:]
            tty.send('3')
            frame = tty.wait('base')
            assert (folder / 'dsr').read_bytes() == b'\x1b[3;6R'
            assert frame.splitlines()[1] == 'base' and 'Я' not in frame
            tty.send('4')
            tty.wait()
        finally:
            tty.close()
    print('PASS: 9x28 PTY, split CSI and UTF-8, cursor report, primary screen restored')


def switcher(exe):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workspace(root)
        tty = Terminal(exe, root)
        alt_b, alt_t, ctrl_o = '\033b', '\033t', '\x0f'
        down, f9, end = '\033[B', '\033[20~', '\033[F'

        def press(keys, text):
            tty.send(keys)
            return tty.wait(text)

        try:
            tty.fit_path('Right', 160, 24)
            page = tty.wait('Left.txt')
            assert page.splitlines()[0].split()[2:5] == ['Commands', 'Terminals', 'Tools'], page
            menu = press(f9, 'Меню')
            assert 'BOOKMARK' not in menu and 'Закладка' not in menu, menu
            press('\033', 'Left.txt')
            press('\t' + alt_b + alt_b, 'Bookmark saved')
            press('\t' + alt_b, 'Bookmark saved')
            page = press('\t' + alt_t, '★')
            right, left = '★ /demo/Right', '★ /demo/Left'
            assert page.count('★') == 2 and page.index(right) < page.index(left), page
            for original in (False, True):
                press(f9 + end + '\r', 'Сортировка')
                press(down * 3 + '\r', 'Исходный порядок')
                page = press((down if original else '') + '\r', left)
                assert (page.index(right) < page.index(left)) == original, page
                assert '  1  Left' in page and '  2  Right' in page, page
            press('\033', 'Right.txt')
            press(ctrl_o, '>')
            page = press('uname suffix' + '\033[D' * 7 + '\r', '[exit 0]')
            assert os.uname().sysname + '\n[exit 0]' in page and page.splitlines()[-1] == '>  suffix'
            assert tty.raw.endswith(b'\033[24;3H\033[?25h'), tty.raw[-60:]
            # Editing before the suffix also proves that the caret returned
            # to the beginning of the remaining input.
            page = press('echo' + end + '\r', 'suffix\n[exit 0]')
            assert '> echo suffix\nsuffix\n[exit 0]' in page, page
        finally:
            tty.close()
    print('PASS: top menu order, right-panel sorting, duplicate paths, caret before suffix')


def changing_sessions(exe):
    # A background process exits while a different session is selected.
    # The list must keep the selection on the live ID after rows move.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workspace(root)
        folder = root / 'Left'
        (folder / 'watch.sh').write_text(
            "printf 'waiting\\n'\nwhile ! test -f done; do sleep .03; done\n")
        tty = Terminal(exe, root)
        down, show = '\033[B', '\033t'

        def press(keys, text):
            tty.send(keys)
            return tty.wait(text)

        try:
            tty.resize(160, 24)
            tty.wait('Left.txt')
            press('\033b', 'Bookmark saved')
            press('pty sh watch.sh\r', 'waiting')
            press('\x0f', 'Left.txt')
            press('pty cat -n\r', 'cat -n')
            press('retained\r', 'retained')
            page = press(show + down * 3, 'PTY #2')
            assert page.index('PTY #1') < page.index('PTY #2') < page.index('★'), page
            (folder / 'done').touch()
            page = tty.wait('PTY #2')
            assert 'PTY #1' not in page and '★' in page, page
            page = press('\r', 'retained')
            assert 'cat -n' in page and 'PTY #1' not in page, page
            press('\x04', 'Left.txt')
            press('pty cat -n\r', 'cat -n')
            page = press(show, 'PTY #3')
            assert 'PTY #1' not in page and 'PTY #2' not in page, page
            press(down * 2 + '\r', 'cat -n')
            press('\x04', 'Left.txt')
        finally:
            tty.close()
    print('PASS: live PTY selection follows ID across a background exit, stale IDs not reused')


def mix_environment(exe):
    # Only check for the presence of test variables. Do not print values.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workspace(root)
        folder = root / 'Left'
        (folder / 'probe.sh').write_text(
            'test "$KEEP_ME" = yes || exit 1\n'
            'test -z "$LMX_WWM_TOKEN$LMX_WWM_LOCAL$LMX_TREE_TOKEN$LMX_WWM_LINKS$LMX_MIX_KEYS$LMX_COMMANDER_PIPE" || exit 2\n'
            'touch "$1"\n')
        tty = Terminal(exe, root, LMX_WWM_TOKEN='probe', LMX_WWM_LOCAL='1', LMX_TREE_TOKEN='probe',
                       LMX_WWM_LINKS='probe', LMX_MIX_KEYS='probe',
                       LMX_COMMANDER_PIPE=str(root / 'local'), KEEP_ME='yes')
        try:
            tty.wait('Left.txt')
            tty.send('sh probe.sh plain\r')
            tty.wait()
            until(folder / 'plain', tty)
            tty.send('pty sh probe.sh interactive\r')
            tty.wait()
            until(folder / 'interactive', tty)
        finally:
            tty.close()
    print('PASS: Mix connection settings withheld from pipe and PTY children')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    program = Path(sys.argv[1]).resolve()
    vt_screen(program)
    switcher(program)
    changing_sessions(program)
    mix_environment(program)
