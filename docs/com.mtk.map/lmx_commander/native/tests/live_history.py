"""F6 history on the two open shared editors from live.py."""
import re

from machine_console import ENTER
from check_editor import DOWN, ESC, F2, press

F6 = '\033[17~'


def history(a, b):
    def visible(term, text):
        frame = term.frame()
        return frame if text in frame else term.wait(text, timeout=30)

    def select_previous(term, revision):
        page = press(term, F6, 'Enter View')
        assert 'Mix history' in page and f'Rev {revision}' in page, page
        assert re.search(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d  @\d+ -\d+ \+\d+   \w+', page), page
        press(term, DOWN, f'> {revision - 1} ')
        return press(term, ENTER, f'Preview revision {revision - 1} ')

    # Alice sees an old revision and cancels. Staying in the preview must
    # neither change the text nor stop notifications from Bob's editor.
    revision = int(re.search(r'\bRev (\d+)', a.frame())[1])
    assert revision >= 6
    visible(b, f'Rev {revision}')
    old = select_previous(a, revision)
    assert 'ляt' in old, old
    prompt = f'Restore revision {revision - 1} as revision {revision + 1}?'
    press(a, F2, prompt)
    press(a, 'n', 'F2 Restore')
    press(a, F2, prompt)

    select_previous(b, revision)
    press(b, F2, prompt)
    accepted = press(b, 'y', 'Restored')
    assert f'Rev {revision + 1}' in accepted and 'ляt' in accepted, accepted
    stale = visible(a, 'Revision changed')
    assert 'Y Restore' not in stale, stale
    a.send('y')
    # Move through at least two pages to the initial text. A confirmation
    # for the previous revision cannot overwrite the intervening change.
    revision += 1
    listing = press(a, F6, 'Enter View')
    assert f'Rev {revision}' in listing, listing
    for next_row in range(revision - 1, -1, -1):
        listing = press(a, DOWN, f'> {next_row} ')
    assert 'Original' in listing and f'Page {revision // 5 + 1}' in listing, listing
    origin = press(a, ENTER, 'Preview revision 0 ')
    assert 'a :int 1\n' in origin and 'b :[]char "ля"' in origin, origin
    press(a, F2, f'Restore revision 0 as revision {revision + 1}?')
    restored = press(a, 'y', 'Restored')
    assert f'Rev {revision + 1}' in restored and 'b :[]char "ля"' in restored, restored
    assert 'b :[]char "ля"' in visible(b, f'Rev {revision + 1}')
    assert 'ляt' in select_previous(a, revision + 1)
    press(a, ESC, 'Enter View')
    assert 'b :[]char "ля"' in press(a, ESC, 'Edit Mix')
    print('PASS history pages, preview, cancel, heartbeat during confirmation, restore and old text')
