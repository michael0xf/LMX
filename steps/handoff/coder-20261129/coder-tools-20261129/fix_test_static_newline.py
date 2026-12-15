"""Repair the one line of test_static.py whose escape a shell heredoc halved (a real newline for \\n)."""
import io
import sys

path = sys.argv[1]
text = io.open(path, "r", encoding="utf-8", newline="").read()
broken = 'inside.write_text("int: inside_value 1\n", encoding="utf-8")'
fixed = 'inside.write_text("int: inside_value 1\\n", encoding="utf-8")'
if text.count(broken) != 1:
    raise SystemExit("broken line found %d times" % text.count(broken))
text = text.replace(broken, fixed)
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("repaired; CR in file: %d" % text.count("\r"))
