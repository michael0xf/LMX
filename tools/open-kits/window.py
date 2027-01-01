#!/usr/bin/python3
"""Exercise release windows on X11 and the booted FreeDOS graphics display."""
import os
import subprocess as sp
import sys
import time
from pathlib import Path

from PIL import Image, ImageChops, ImageGrab

out = Path(os.environ['GITHUB_WORKSPACE']) / 'evidence'


def exercise(frame, tab, seconds):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        image = frame()
        if image is not None:
            image.save(out / 'opening.png')
            # Wait through the OS splash and the initial parsing of the graph.
            pixels = list(image.resize((96, 72)).getdata())
            if sum(b > 80 and b > 2*r and b > 2*g for r, g, b in pixels) > 900:
                break
        time.sleep(2)
    else:
        raise RuntimeError("No blue Commander panels in the application window")
    time.sleep(3)
    before = frame()
    before.save(out / 'panels.png')
    tab()
    time.sleep(2)
    after = frame()
    after.save(out / 'tab.png')
    if before.size != after.size:
        raise RuntimeError('Unexpected display mode change on Tab')
    diff = ImageChops.difference(before, after).convert('L')
    changed = sum(diff.histogram()[15:])
    print(f"Tab changed {changed} pixels on {before.size}", flush=True)
    if changed < 128:
        raise RuntimeError("Tab did not change the selected panel")


def desktop():
    def xdo(*args):
        return sp.check_output(['xdotool', *args], text=True, timeout=10).strip()

    window = None

    def frame():
        nonlocal window
        if app.poll() is not None:
            raise RuntimeError(f"Application quit early ({app.returncode})")
        if not window:
            # SDL reports UTF-8 _NET_WM_NAME. Openbox reparents the client
            # below a frame, so searching by legacy WM_NAME can miss it.
            clients = sp.run(['wmctrl', '-lp'], text=True, capture_output=True, timeout=10)
            for line in clients.stdout.splitlines():
                fields = line.split(None, 4)
                if len(fields) == 5 and ('LMX Commander' in fields[4] or fields[2] == str(app.pid)):
                    print('Commander X11 window:', line, flush=True)
                    window = fields[0]
                    break
            if not window:
                return None
            xdo('windowactivate', '--sync', window)
            time.sleep(1)
        attrs = dict(line.split('=', 1) for line in xdo('getwindowgeometry', '--shell', window).splitlines())
        x, y, w, h = (int(attrs[k]) for k in ('X', 'Y', 'WIDTH', 'HEIGHT'))
        return ImageGrab.grab((x, y, x+w, y+h), xdisplay=os.environ['DISPLAY']).convert('RGB')

    wm = sp.Popen(['openbox'])
    time.sleep(1)
    cmd = ['wine', 'lmx.exe'] if os.environ['TARGET'] == 'windows-nt4-x86' else ['./lmx']
    app = sp.Popen(cmd, cwd='kit/LMX', stdin=sp.DEVNULL,
                   env=dict(os.environ, LMX_KIT_FOREGROUND='1'))
    try:
        exercise(frame, lambda: xdo('key', 'Tab'), 140)
    except Exception:
        sp.run(['wmctrl', '-lp'], timeout=10)
        sp.run(['xwininfo', '-root', '-tree'], timeout=10)
        ImageGrab.grab(xdisplay=os.environ['DISPLAY']).save(out / 'desktop.png')
        raise
    finally:
        app.terminate()
        wm.terminate()


def dos(args):
    args[args.index('-monitor') + 1] = 'stdio'
    guest = sp.Popen(['qemu-system-i386', *args], stdin=sp.PIPE, stdout=sp.DEVNULL, text=True)

    def command(text):
        print(text, file=guest.stdin, flush=True)

    def frame():
        ppm = Path('screen.ppm')
        ppm.unlink(missing_ok=True)
        command('screendump screen.ppm')
        for _ in range(100):
            try:
                with Image.open(ppm) as image:
                    return image.convert('RGB')
            except OSError:
                time.sleep(.04)
        raise RuntimeError('QEMU did not produce a complete VGA frame')

    try:
        exercise(frame, lambda: command('sendkey tab 100'), 660)
        command('sendkey f10 100')
        if guest.wait(timeout=45):
            raise RuntimeError("FreeDOS guest failed on exit")
    finally:
        if guest.poll() is None:
            guest.kill()
            guest.wait()


if __name__ == '__main__':
    if os.environ['TARGET'] == 'freedos-x86':
        dos(sys.argv[1:])
    else:
        desktop()
