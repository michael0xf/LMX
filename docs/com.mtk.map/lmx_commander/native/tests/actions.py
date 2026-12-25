"""Exercise real jobs, confirmation and both terminal paths through the keyboard."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

DOWN = '\033[B'
UP = '\033[A'
F5, F6, F7, F8 = ('\033[' + n + '~' for n in ('15', '17', '18', '19'))
ESC = '\033'
PANELS = '\x0f'


def run(exe, output=None):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        left, right = root / 'Left', root / 'Right'
        left.mkdir()
        right.mkdir()
        source = left / 'заказ.lmx'
        source.write_bytes(b'order:\n    id: "A17"\n')
        copy = right / source.name
        term = Terminal(exe, root)

        def do(keys, expected, snapshot=None, *, occurrences=1):
            term.send(keys)
            frame = term.wait(expected, occurrences=occurrences)
            if snapshot and output:
                Path(output, snapshot + '.txt').write_bytes((frame.rstrip() + '\n').encode())
            return frame

        try:
            term.wait(source.name)
            do(DOWN + F5, 'Y Confirm', 'copy')
            assert not copy.exists()
            do(ESC, 'Cancelled')
            assert not copy.exists()
            do(F5, 'Y Confirm')
            do('y', 'Done')
            assert copy.read_bytes() == source.read_bytes()
            do(F5, 'Y Confirm')
            do('y', 'Retry')
            assert copy.read_bytes() == source.read_bytes()
            copy.rename(right / 'old.lmx')
            do('r', 'Done')
            assert copy.read_bytes() == source.read_bytes()
            copy.unlink()
            do(F6, 'Y Confirm')
            do('Y', 'Done')
            assert not source.exists() and copy.exists()
            do(F7, 'Destination')
            do('Новая\r', 'Y Confirm')
            assert not (left / 'Новая').exists()
            do('y', 'Done')
            assert (left / 'Новая').is_dir()
            do('\033[H' + DOWN + F8, 'DELETE')
            do(ESC, 'Cancelled')
            assert (left / 'Новая').is_dir()
            do(F8, 'Y Confirm')
            do('y', 'Done')
            assert not (left / 'Новая').exists()
            do('printf "LMX\\n"\r', '[exit 0]', 'console')
            do('pty cat -n\r', 'cat -n')
            # The first A17 is the PTY echo. Wait for cat -n as well.
            frame = do('A17\r', 'A17', 'pty', occurrences=2)
            assert frame.count('A17') == 2, frame
            do(PANELS, 'заказ.lmx')
            do('\033t', 'PTY #', 'sessions')
            do(DOWN + DOWN + '\r', 'A17')
            do('\x04', 'заказ.lmx')
            do(PANELS, '[pty #1 exit 0]')
            do(PANELS, 'заказ.lmx')
        finally:
            term.close()
    print('PASS: keyboard, confirmations, cancel, conflict and retry, files, pipe, PTY and switch')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
