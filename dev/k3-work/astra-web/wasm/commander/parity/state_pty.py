"""Drive the release terminal in a private PTY with no test hooks."""
import fcntl
import os
from pathlib import Path
import pty
import select
import struct
import subprocess
from tempfile import TemporaryDirectory
import termios
import time


def play(exe, folder, events, **extra):
    from check import require

    env = dict(HOME=str(folder), LMX_APP_DIR=str(folder), LMX_APPLICATIONS='',
               LC_ALL='C.UTF-8', TERM='xterm-256color', PATH='/usr/bin:/bin', **extra)
    master, slave = pty.openpty()
    try:
        # Keep the XDG paths and timestamps visible without clipping.
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack('HHHH', 48, 320, 0, 0))
        original = termios.tcgetattr(slave)
        with subprocess.Popen([exe], cwd=folder, env=env, stdin=slave, stdout=slave,
                              stderr=slave, start_new_session=True) as child:
            try:
                for keys, expected in [*events, (b'\033[21~', ('\033[?1049l',))]:
                    if keys:
                        require(os.write(master, keys) == len(keys), 'short PTY write')
                    output = b''
                    stop = time.monotonic() + 35
                    while True:
                        missing = [text for text in expected if text.encode('utf8') not in output]
                        if not missing:
                            break
                        if time.monotonic() >= stop:
                            raise ValueError(f'{exe}: key {keys!r}, timed out waiting for {missing!r}')
                        if select.select([master], [], [], .25)[0]:
                            output = (output + os.read(master, 65536))[-2000000:]
                        elif child.poll() is not None:
                            raise ValueError(f'{exe}: exit {child.returncode}, missing {missing!r}')
                require(child.wait(timeout=15) == 0, f'{exe}: F10 did not exit cleanly')
                require(original == termios.tcgetattr(slave), f'{exe}: terminal settings changed')
            finally:
                if child.poll() is None:
                    child.kill()
    finally:
        os.close(master)
        os.close(slave)


def state(exe, folder, applications):
    from check import compare, require, workspace

    folder.mkdir(exist_ok=True)
    require(not any(folder.iterdir()), f'{folder}: use an empty session directory')
    startup = ('Base64.link', 'Local /')
    # Tab, Alt+Y and Escape leave the right panel at Roots with a forward
    # visit to Applications. Both the visit and its return point must persist.
    play(exe, folder, [(b'', startup), (b'\t\033y', ('Приложения', 'Base64.link')),
                       (b'\033', ('Local /',))])
    saved = workspace(folder, applications)
    for field in ('active: "1"', 'view("roots")', 'visit(key("ROOTS")', 'origin("1")'):
        require(field.encode('utf8') in saved['lastState.lmx'], f'{exe}: missing history {field!r}')
    play(exe, folder, [(b'', startup)])
    compare(saved, workspace(folder, applications), f'{exe}: restart')
    return saved


def extra(exe):
    # XDG is tested independently of the host's mount table. On many Linux
    # systems the root filesystem also holds /usr.
    with TemporaryDirectory() as tmp:
        home = Path(tmp).resolve()
        (home/'Folder for XDG').mkdir()
        config = home/'設定'
        config.mkdir()
        (config/'user-dirs.dirs').write_text('XDG_DOCUMENTS_DIR="$HOME/Folder for XDG"\n',
                                             encoding='utf8')
        play(exe, home, [(b'', ('Base64.link', 'Local /', 'Folder for XDG'))],
             XDG_CONFIG_HOME=str(config))

    with TemporaryDirectory() as tmp:
        home = Path(tmp).resolve()
        for name in ('Left', 'Right'):
            (home/name).mkdir()
        file = home/'Left/time.txt'
        file.write_bytes(b'file time\n')
        env = dict(LMX_LEFT='Left', LMX_RIGHT='Right', TZ='America/Sao_Paulo')
        files = (b'', ('time.txt',))
        disks = ('Диски', 'Всего', 'Занято', 'Доступно', '%')
        play(exe, home, [files, (b'\x0c', disks), (b'\033[15~', disks),
                         (b'\x0c', ('time.txt',))], **env)
        # UTC midnight at New Year before and after Brazil abolished DST.
        for stamp, local in ((1546300800, '31-12-18 22:00'), (1577836800, '31-12-19 21:00')):
            os.utime(file, (stamp, stamp))
            play(exe, home, [files, (b'\033[F', (local,))], **env)


def check_terminal(exe, folder, applications):
    """Check interactive commands and return the normalized files for comparison."""
    exe = Path(exe).resolve(strict=True)
    saved = state(exe, Path(folder).resolve(), applications)
    extra(exe)
    return saved
