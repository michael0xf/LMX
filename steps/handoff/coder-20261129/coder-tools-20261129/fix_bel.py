# coder: repair the comment lines of the S2 rows written through a shell heredoc: the escape \a of a non-raw Python
# string put the BEL character (0x07) where the text needs the two characters backslash + a (`Sum\add`).
#   python -I fix_bel.py TESTS_GRAPH_DIR FILE.lm3 [...]
import io
import sys

folder = sys.argv[1]
for name in sys.argv[2:]:
    path = folder + '/' + name
    text = io.open(path, 'r', encoding='utf-8', newline='').read()
    count = text.count('\a')
    text = text.replace('\a', '\\a')
    for number in range(0x20):
        if number not in (0x09, 0x0A, 0x0D) and chr(number) in text:
            raise SystemExit('a control character is left in ' + name)
    io.open(path, 'w', encoding='utf-8', newline='').write(text)
    print(name, 'repaired', count)
