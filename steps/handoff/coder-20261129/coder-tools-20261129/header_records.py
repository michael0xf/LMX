# Working tool of coder: print the text of the named records (struct ... end) as the build writes them into the P0
# header.   python -I header_records.py BUILD_LM2 RECORD [RECORD ...]
import io
import sys

path = sys.argv[1]
with io.open(path, encoding="utf-8", errors="replace") as handle:
    text = handle.read().replace("\\n", "\n")
for name in sys.argv[2:]:
    marker = "struct: " + name + "\n"
    at = text.find(marker)
    if at < 0:
        print("NOT FOUND: %s" % name)
        continue
    end = text.find("end: " + name + "\n", at)
    print("=" * 20, name)
    print(text[at:end + len(name) + 6].rstrip("\n"))
