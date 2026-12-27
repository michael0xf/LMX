"""Frame helpers still imported by the Python scenarios. See tests/live/check_editor.jsonl."""
from time import monotonic

TREE, ESC, DOWN = '\033n', '\033', '\033[B'
F2, F4, F5, END = '\033OQ', '\033OS', '\033[15~', '\033[F'
F10 = '\033[21~'


def wait_frame(term, expected, absent, timeout, *, sent=False):
    """Check one frame, even if the title is painted before the document."""
    deadline = monotonic() + timeout
    frame = '' if sent else term.frame()
    if sent or expected[0] not in frame:
        frame = term.wait(expected[0], timeout=timeout)
    while not all(text in frame for text in expected) or any(text in frame for text in absent):
        if monotonic() >= deadline:
            raise AssertionError(('expected together', expected, 'absent', absent, frame))
        term.read_output(.04)
        frame = term.frame()
    return frame


def visible(term, text, *also, absent=()):
    return wait_frame(term, (text, *also), absent, 30)


def press(term, keys, expected, *also, absent=()):
    term.send(keys)
    return wait_frame(term, (expected, *also), absent, 60, sent=True)
