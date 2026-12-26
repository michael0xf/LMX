"""Exercise the menus for accepted plans, commands and path insertion."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

ESC, DOWN, ENTER = '\033', '\033[B', '\r'
F5, F9, INS = '\033[15~', '\033[20~', '\033[2~'
COMMANDS = F9 + DOWN * 2 + ENTER * 2
SHARE = COMMANDS + DOWN * 5 + ENTER


def run(exe):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        left, right = root / 'Left', root / 'Right'
        left.mkdir()
        right.mkdir()
        name = "one's file.txt"
        (left / name).write_text('plain')
        tty = Terminal(exe, root)

        def send(keys, text):
            tty.send(keys)
            return tty.wait(text)

        try:
            tty.fit_path(Path('Left') / name, 96, 20)
            tty.wait(name)
            send(DOWN + F5, 'Y Confirm')
            send(ESC, 'Cancelled')
            send(F5, 'Y Confirm')
            send('y', 'Done')
            plan = send(COMMANDS + DOWN * 9 + ENTER, 'Подтверждённые планы')
            assert plan.count('COPY') == 1 and '/demo/Left/' in plan, plan
            send('\033[19~', 'Return to the directory')
            send(ESC, name)
            send("printf '> foo\\n'\r", '[exit 0]')
            send('\x0f', name)
            log = send(COMMANDS + DOWN * 7 + ENTER, 'История команд')
            assert 'printf' in log and log.count('foo') == 1, log
            send(ESC, name)
            send(INS + SHARE + DOWN + ENTER, '+/demo/Left/' + name)
            send(DOWN + ENTER, '0 selected')
            send(ESC, name)
            send(SHARE + ENTER, r"'/demo/Left/one'\''s file.txt'")
            assert (right / name).read_text() == 'plain'
        finally:
            tty.close()
    print('PASS: one accepted plan, history excludes output, collection and quoted path')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
