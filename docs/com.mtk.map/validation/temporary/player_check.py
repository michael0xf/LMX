# TEMPORARY — browser and audio device integration check.
"""Two test tones, no playlist fixtures or user files."""
from pathlib import Path
import os
import signal
import subprocess
import sys
import tempfile
import time

from playwright.sync_api import sync_playwright


def wait(page, condition):
    end = time.monotonic() + 9
    while not page.evaluate(condition):
        if time.monotonic() > end:
            raise AssertionError(condition)
        page.wait_for_timeout(50)


def check(page, folder):
    page.get_by_role('button', name='Tools', exact=True).click()
    page.locator('.line').get_by_text('MP3-плеер', exact=True).click()
    page.evaluate('async () => {await queue;await queue}')
    page.keyboard.press('Enter')
    page.locator('.player').wait_for()
    page.evaluate("async () => {await queue;await queue}")
    with page.expect_file_chooser() as picker:
        page.keyboard.press('Enter')
    picker.value.set_files(folder)
    wait(page, "document.querySelector('audio').currentTime > 0")
    assert page.locator('.track').inner_text() == '2.mp3'
    assert page.locator('.line').get_by_text('10.MP3', exact=True).count() == 1
    assert page.locator('.line').get_by_text('other.mp3', exact=True).count() == 0
    toggle = page.locator('.play-toggle')
    toggle.click()
    audio = page.locator('.player audio')
    assert audio.evaluate('a => a.paused && a.duration > 5.9 && a.duration < 6.2')
    seek = page.locator('.seek')
    seek.click()
    wait(page, 'Math.abs(document.querySelector("audio").currentTime-3) < .25')
    assert page.locator('.duration').inner_text().endswith(' / 0:06')
    seek.press('ArrowRight')
    wait(page, 'Math.abs(document.querySelector("audio").currentTime-4) < .25')
    seek.press('ArrowLeft')
    wait(page, 'Math.abs(document.querySelector("audio").currentTime-3) < .25')
    assert seek.evaluate('s => Math.abs(+s.value-document.querySelector("audio").currentTime)<.02')
    seek.press('Space')
    wait(page, "document.querySelector('.track').textContent === '10.MP3'")
    wait(page, "document.querySelector('audio').ended")
    assert page.locator('.track').inner_text() == '10.MP3'
    print('directory, order, timer, pause, pointer and keyboard seek, advance, end OK')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        folder = Path(tmp) / 'Tones'
        (folder / 'nested').mkdir(parents=True)
        for name, seconds in [('10.MP3', 1), ('2.mp3', 6), ('nested/other.mp3', 1)]:
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'lavfi', '-i',
                            f'sine=frequency=440:duration={seconds}', folder / name], check=True)
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_EXECUTABLE'))
        server = subprocess.Popen([sys.executable, '-B', Path(__file__).with_name('web.py'), sys.argv[1]],
                                  stdout=subprocess.PIPE, text=True)
        try:
            url = server.stdout.readline().strip()
            assert url.startswith('http://127.0.0.1:')
            page = browser.new_page()
            page.set_default_timeout(9000)
            page.goto(url)
            check(page, folder)
        finally:
            browser.close()
            if server.poll() is None:
                server.send_signal(signal.SIGINT)
                server.wait(timeout=10)
