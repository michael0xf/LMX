#!/usr/bin/env python3
# letter_front.py ROWS OUT (helper, 28 December 2026; opus: the LETTER post of the books refuses a book method with throws: when the post has no catch for its
# names; the way is a method Front with a catch in the book's own text, and the letter goes to Front\run instead of Probe\run; 54 rows, one place of the room).
# It uses check.py's own run_one (the Tool, TinyCC and LMX steps of the books' LETTER road) with two changes only: the book text gets the group Front at its end,
# and the BookDriver text of check.py asks me\Front\run() instead of me\Probe\run(). ROWS: `name<TAB>expected`; OUT: `name<TAB>expected<TAB>answer`.
# Run inside WSL from the checkout, with TOOL set (the candidate tool), through the room:
#   ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh env TOOL=... python3 -B <this file> ROWS OUT
import os
import sys

BOOKS = '/mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-web/books'
sys.path.insert(0, BOOKS)
import check  # noqa: E402  (its module level reads TOOL from the environment)

ROWS, OUT = sys.argv[1], sys.argv[2]

FRONT = """Front:
    return: int
    run:
        return: Probe\\run()
        catch:
            interpreter:
                return: 990
"""

LETTER_FRONT = check.LETTER.replace('me\\Probe\\run()', 'me\\Front\\run()')
assert LETTER_FRONT != check.LETTER, 'the letter is not found in check.py'

rows = [l.rstrip('\n').split('\t') for l in open(ROWS, encoding='utf-8') if l.strip()]
with open(OUT, 'w', encoding='utf-8', newline='\n') as out:
    for name, expected in rows:
        source = open(os.path.join(BOOKS, name), encoding='utf-8').read()
        if not source.endswith('\n'):
            source += '\n'
        answer = check.run_one(source + FRONT, LETTER_FRONT, False, check.PACKAGES.get(name, ''))
        out.write('%s\t%s\t%s\n' % (name, expected, answer.replace('\t', ' ').replace('\n', ' ')))
        out.flush()
        print(name, expected, '|', answer[:160], flush=True)
