# coder: locate the first differing character between each anchor of a patch script and the file (debug helper).
#   python -I dbg_anchor2.py FILE SCRIPT MARKER [MARKER ...]
import io
import sys

text = io.open(sys.argv[1], encoding='utf-8', newline='').read()
script = io.open(sys.argv[2], encoding='utf-8').read()
for marker in sys.argv[3:]:
    i = script.index(marker)
    j = text.index(marker)
    a = script[i:]
    b = text[j:]
    k = 0
    while k < 400 and a[k] == b[k]:
        k += 1
    print(marker[:40], '| first difference at', k)
    print('   script:', repr(a[k - 20:k + 30]))
    print('   file:  ', repr(b[k - 20:k + 30]))
