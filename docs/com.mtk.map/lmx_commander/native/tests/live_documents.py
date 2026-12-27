"""Invitation helpers for the keyboard kit. See live/documents.jsonl."""
import re

from machine_console import ENTER
from live import F8
from check_editor import ESC, press


def issue(owner, level):
    press(owner, F8, 'Create code')
    press(owner, '1', '1 Read')
    frame = press(owner, level, 'Esc Hide code')
    found = re.search(r'^(\d+(?:\.\d+)*-[0-9a-f]{24})$', frame, re.M)
    assert found, 'Invitation must include a complete document path and 24 hex digits'
    code = found[1]
    assert code not in press(owner, ESC, 'F7 New')
    return code


def redeem(window, code, expected):
    press(window, F8, 'Enter code')
    press(window, '2', 'path-code')
    return press(window, code + ENTER, expected)
