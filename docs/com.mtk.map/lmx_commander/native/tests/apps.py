"""End-to-end PTY test. Build with LMX_TEST_AUDIO=1 for silent playback."""
from pathlib import Path
import sys
import tempfile
sys.dont_write_bytecode = True
from terminal import Terminal


def exercise(exe, output=None):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        apps = tmp / 'Applications'
        apps.mkdir()
        entry = '[Desktop Entry]\nType=Application\nName=Example\nName[ru]=Пример\nIcon=orange\nExec=touch ran\n'
        (apps / 'viewer.desktop').write_text(entry, encoding='utf8')
        (apps / 'hidden.desktop').write_text(entry + 'Hidden=true\n', encoding='utf8')
        (apps / 'blocked.desktop').symlink_to('viewer.desktop')
        for side in ('Left', 'Right'):
            folder = tmp / side
            folder.mkdir()
            (folder / (side + '.txt')).touch()
            silence = (bytes.fromhex('ff fb 10 c4') + bytes(100)) * 230
            for name in ('2.mp3', '10.MP3'):
                (folder / name).write_bytes(silence)
        term = Terminal(exe, tmp, LMX_APPLICATIONS=str(apps))
        def save(name, frame):
            if output and side == 'Left':
                Path(output, name + '.txt').write_bytes((frame.rstrip() + '\n').encode())

        def press(seq, text):
            term.send(seq)
            return term.wait(text)
        try:
            term.wait('Left.txt')
            for side, other in [('Left', 'Right'), ('Right', 'Left')]:
                if side == 'Right':
                    press('\t', 'Right.txt')
                press('\033y', 'Калькулятор')
                panel = press('\r', 'Пример  [orange]')
                save('applications', panel)
                assert panel.count('Пример') == 1 and other + '.txt' in panel
                detail = press('\033[F\r', 'viewer.desktop')
                assert 'touch ran' not in detail and not (tmp / 'ran').exists()
                press('\033', side + '.txt')
                press('\033y', 'Калькулятор')
                press('\033[B\r', 'Enter Calculate')
                answer = press('0.1+0.2\r', 'Результат  0.3')
                save('calculator', answer)
                assert other + '.txt' in answer
                press('\r', '? 0.3')
                press('+2\r', 'Результат  2.3')
                press('\033[B\r', '? 0.3+2')
                press('\033', 'Результат  2.3')
                press('\033', side + '.txt')
                press('\033y', 'Калькулятор')
                press('\033[B\033[B\r', 'Enter Play')
                playing = press('\r', '0:00/0:06')
                assert other + '.txt' in playing
                paused = press(' ', '= 2.mp3')
                save('player', paused)
                row = next(line for line in paused.splitlines() if '= 2.mp3' in line)
                assert '[' in row and '*' in row and '/0:06' in row
                press('\033[C', '0:01/0:06')
                press('\033[B\r', '> 10.MP3')
                press('\030', 'Enter Play')
                press('\033', side + '.txt')
            assert not (tmp / 'ran').exists()
        finally:
            term.close()
    print('PASS: both Tools panels, desktop metadata, calculator continuation, MP3 line and controls')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    exercise(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
