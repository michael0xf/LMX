# Regex probe for convert_dotted.py on given strings (each argument is scanned as a literal's content).
#   python -I convert_regex.py "TEXT"...
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import convert_dotted as c  # noqa: E402

for text in sys.argv[1:]:
    masked = c.mask(text)
    print(repr(text[:70]), "->", [m.group(0) for m in c.TOKEN.finditer(masked)])
