"""Exercise MP3 playback through real Commander frames and SDL key events.

Run python3 -B background_mp3.py /path/to/lmx_commander. Build the test
binary with NC_SDL=1 NC_SDL_CHECK=1 LMX_TEST_AUDIO=1 and the GUI runtime.
The only audio data are silent MPEG-1 layer III frames from tests/tools.sh.
"""
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

sys.dont_write_bytecode = True
native = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(native / 'gui'))
from check_live import Sdl

STATUS = re.compile(r'([>=]) (\d+\.mp3) +\[[*-]+\] (\d+):(\d\d)/(\d+):(\d\d)', re.I)
MARKER = 'File viewer works during playback'


def require(condition, message, frame):
    if not condition:
        raise AssertionError(message + '\n' + '\n'.join(s for s in frame.splitlines() if s))


def controls(ui, *keys):
    for key in keys:
        ui.event(key)
    return ui.frame()


def open_player(ui):
    menu = controls(ui, 'Alt+Y')
    item = re.search(r'\b(\d+) +MP3-', menu, re.I)
    require(item, 'No MP3 command in Applications', menu)
    frame = controls(ui, 'Home', *(['Down'] * (int(item[1]) - 1)), 'Return')
    require('Приложения > MP3-' in frame, 'Did not open the MP3 pane', frame)
    return frame


def hide(ui):
    frame = controls(ui, 'Escape')
    require('Left.txt' in frame and not STATUS.search(frame),
            'Esc did not restore the file pane', frame)


def read_clock(frame, track, state='>'):
    match = STATUS.search(frame)
    require(match and match[1] == state and match[2] == track,
            f'Expected {state} {track} and its playback clock', frame)
    require('>' + track in frame, 'Missing active track marker', frame)
    return 60 * int(match[3]) + int(match[4]), 60 * int(match[5]) + int(match[6])


def standby(frame):
    require('Enter Play' in frame and not STATUS.search(frame),
            'Expected idle player', frame)


def exercise(ui):
    ui.wait('Left.txt', timeout=30)
    standby(open_player(ui))
    controls(ui, 'Down', 'Return')
    # Leave a nonzero position on the second track, then exercise a different
    # application. Merely remembering the track name or pausing will fail.
    deadline = monotonic() + 8
    while True:
        frame = ui.frame()
        before, total = read_clock(frame, '10.mp3')
        if before >= 1:
            break
        require(monotonic() < deadline, 'Clock did not advance', frame)
    hide(ui)
    hidden = monotonic()
    viewer = controls(ui, 'Tab', 'End', 'F3')
    require(MARKER in viewer, 'Could not view Right.txt', viewer)
    sleep(max(0, 2.4 - (monotonic() - hidden)))
    controls(ui, 'Escape', 'Tab')
    restored = open_player(ui)
    after, length = read_clock(restored, '10.mp3')
    require(length == total and after >= before + 2,
            f'Clock stalled or reset while hidden ({before}s -> {after}s)', restored)
    print(f'PASS Esc, Tab, F3, reopen: 10.mp3 advanced from {before}s to {after}s', flush=True)

    # Enter on the restored selection must pause, not restart another track.
    paused = controls(ui, 'Return')
    position, _ = read_clock(paused, '10.mp3', '=')
    require(position >= after, 'Pause reset the position', paused)
    # The right-hand directory has no MP3 files. It must still be possible
    # to retrieve the same paused playlist there and move it back to the left.
    hide(ui)
    ui.event('Tab')
    sleep(1.3)
    right = open_player(ui)
    pos2, _ = read_clock(right, '10.mp3', '=')
    require(pos2 == position and 'Left.txt' in right and 'Right.txt' not in right,
            'Paused playlist did not move intact to the right', right)
    read_clock(controls(ui, 'Return'), '10.mp3')
    ui.event('Tab')
    left = open_player(ui)
    pos3, _ = read_clock(left, '10.mp3')
    require(pos3 >= pos2 and 'Right.txt' in left and len(STATUS.findall(left)) == 1,
            'Expected only one active player after moving it back', left)
    print('PASS paused player on the opposite pane, resume, move back', flush=True)
    standby(controls(ui, 'Ctrl+X'))
    hide(ui)
    standby(open_player(ui))
    print('PASS explicit stop survives reopening', flush=True)

    # The second track must already have progressed on the FIRST frame after
    # reopening. A player which only ticks once it becomes visible fails here.
    first = controls(ui, 'Home', 'Return')
    seconds, duration = read_clock(first, '2.mp3')
    require(duration == 4, 'Unexpected first track duration', first)
    hide(ui)
    sleep(duration - seconds + 2.2)
    restored = open_player(ui)
    elapsed, _ = read_clock(restored, '10.mp3')
    require(elapsed >= 1, 'Automatic advance waited for the player pane', restored)
    print(f'PASS automatic advance while hidden: 2.mp3 -> 10.mp3 at {elapsed}s', flush=True)

    # Let the final track finish while the panel is closed.
    last = controls(ui, 'End', 'Return')
    seconds, duration = read_clock(last, '20.mp3')
    require(duration == 2, 'Unexpected last track duration', last)
    hide(ui)
    sleep(duration - seconds + 1.0)
    standby(open_player(ui))
    print('PASS the last track ends in the background without looping', flush=True)

    # Sdl.close sends F10 and requires a zero exit within ten seconds.
    read_clock(controls(ui, 'Home', 'Down', 'Return'), '10.mp3')
    hide(ui)


def main(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / (side + '.txt')).write_text(MARKER if side == 'Right' else 'files')
        # 1152 samples per frame at 44.1 kHz. No MP3 encoders or music files.
        silence = bytes.fromhex('fffb10c4') + bytes(100)
        for number, seconds in ((2, 4), (10, 45), (20, 2)):
            (root / 'Left' / f'{number}.mp3').write_bytes(silence * round(44100 * seconds / 1152))
        ui = Sdl(str(exe), root)
        try:
            exercise(ui)
        finally:
            ui.close()
    print('PASS F10 exits cleanly with background playback')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: background_mp3.py TEST_GUI_EXECUTABLE')
    main(Path(sys.argv[1]).resolve(strict=True))
