"""Editor setup for remaining Python clients. The scenario is now in live/live.jsonl."""
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from machine_console import Terminal
from check_editor import TREE, ESC, F4, press
from test_keys import commander_client

UNDO = '\032'
F7, F8 = '\033[18~', '\033[19~'
F9 = '\033[20~'


@contextmanager
def view(exe, tree, port, token, terminal=Terminal):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/start.txt').touch()
        term = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                        LMX_TREE_TOKEN=token, LMX_TREE_PORT=str(port), LMX_TREE_IP='127.0.0.1')
        try:
            term.wait('start.txt', timeout=45)
            press(term, TREE, '0   [document]')
            press(term, F4, 'Edit Mix 0')
            yield term
        finally:
            try:
                if 'Edit Mix ' in term.frame() or 'Access revoked' in term.frame():
                    term.send(ESC)
                    term.read_output(.2)
                    if 'Discard draft?' in term.frame():
                        term.send('y')
                        term.read_output(.2)
            finally:
                term.close()
