"""Test the common system panel on the real SDL input and drawing paths."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from keyboard_sdl import Sdl, tap, press
from processes_sdl import choose


def check(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/selected.txt').touch()
        ui = Sdl(str(exe), root, LMX_SDL_HIDPI='1', LMX_APPLICATIONS='')
        try:
            ui.wait('selected.txt', 8)
            ui.event('Ctrl+L')
            frame = ui.wait('[-] Диски', 6)
            for label in ('Всего', 'Занято', 'Доступно', '%'):
                assert label in frame, frame
            ui.event('End')
            ui.wait('[+] Устройство', 4)
            ui.event('Return')
            ui.wait('Экран ', 4)
            ui.event('F5')
            ui.wait('[-] Устройство', 4)
            ui.event('Home')
            ui.event('Left')
            ui.wait('[+] Диски', 4)
            tap(ui, 'Память')
            ui.wait('[+] Память', 4)
            for name in ('Процессор', 'Система', 'Процесс LMX'):
                tap(ui, '[+] ' + name)
                ui.wait('[-] ' + name, 4)
            ui.wait('PID ', 5)
            ui.event('Ctrl+L')
            ui.wait('selected.txt', 4)
            ui.event('resize 360 780')
            ui.event('Alt+K')
            press(ui, 'US', 'Ctrl', 'l')
            ui.wait('Диски', 4)
            ui.event('Alt+K')
            ui.event('Ctrl+L')
            ui.wait('selected.txt', 4)
            ui.event('resize 1152 720')
            tap(ui, 'Applications')
            # The tap is acknowledged before the first visit has finished
            # creating the shortcuts. Wait for the listing before counting them.
            ui.wait('Приложения', 5)
            name = 'Информация по системе'
            shortcut = root / 'data/app' / (name + '.link')
            assert shortcut.read_text(encoding='utf-8') == 'application: "SYSINFO"\n'
            choose(ui, name)
            ui.wait('[-] Диски', 4)
            tap(ui, 'Esc Назад')
            ui.wait('selected.txt', 4)
        except BaseException:
            if ui.app.poll() is None:
                print(ui.frame(), file=sys.stderr)
            raise
        finally:
            ui.close()


if __name__ == '__main__':
    check(Path(sys.argv[1]).resolve())
    print('PASS system information: Ctrl+L, sections, paging, refresh, Klava, launcher, return')
