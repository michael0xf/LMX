"""Insert from one local panel and open on another machine without the source file."""
from pathlib import Path
import sys

from machine_console import ENTER, Terminal
from check_collaboration_images import bitmap
from live import DOWN, ESC, KEYS, press, session, view, visible

F2, F3 = '\033OQ', '\033OR'


def check(exe, tree, terminal=Terminal):
    body = bitmap()
    marker = f'# image 1 {len(body)} photo.bmp'
    text = 'a :int 1\nb :int 2'
    with session(tree, LMX_WWM_ROLES='alice=edit,bob=read') as s:
        s.request('root', 'create', profile='lmx', pageBytes=1024, text=text)
        with view(exe, tree, s.port, KEYS['alice'], terminal) as a:
            source = a.tmp / 'Left' / 'photo.bmp'
            source.write_bytes(body)
            visible(a, 'Role edit')
            press(a, F3, 'Insert image')
            press(a, 'photo.bmp', 'photo.bmp')
            frame = press(a, ENTER, 'Image inserted')
            assert marker in frame, frame
            assert s.request('root', 'snapshot', path='0')['revision'] == 0
            press(a, F2, 'Saved')
            source.unlink()
            press(a, ESC, 'F4 Edit document')
            print('PASS F3 inserted a short image link in the draft, F2 published it')
        with view(exe, tree, s.port, KEYS['bob'], terminal) as b:
            visible(b, 'Role read')
            press(b, DOWN, '2:1')
            title = f'Image photo.bmp   {len(body)} bytes'
            frame = press(b, F3, title)
            assert 'a :int 1' in frame and 'b :int 2' in frame, frame
            if hasattr(b, 'check_image'):
                visible(b, '1024 x 342')
                b.check_image()
                print('PASS SDL3 surface has the two image colors at the link position')
            else:
                print('PASS terminal shows the image name and size between the document lines')
            s.request('root', 'setRole', path='0', subject='bob', role='none')
            hidden = visible(b, 'Access revoked')
            assert 'photo.bmp' not in hidden and 'a :int' not in hidden, hidden
            s.request('root', 'setRole', path='0', subject='bob', role='read')
            visible(b, 'Role read')
            press(b, ESC, 'F4 Edit document')
            print('PASS revocation during image preview')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (3, 4) or (len(sys.argv) == 4 and sys.argv[3] != '--sdl'):
        raise SystemExit('usage: python3 -B live_images.py COMMANDER TREE [--sdl]')
    if len(sys.argv) == 4:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gui'))
        from check_live import Sdl
        Terminal = Sdl
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Terminal)
