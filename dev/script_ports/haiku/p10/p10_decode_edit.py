"""Adds the exception name to the read-failure text of the port (UnicodeDecodeError for decode failures, the read
error text otherwise). Exact match, one occurrence, plain Python."""
from pathlib import Path

PART = Path(__file__).resolve().parent / "parts" / "22_main.lm2"

OLD = (
    "            else:\n"
    "                c.fprintf(c.stderr, \"%s\\n\", umsg)\n"
    "            ---\n"
)
NEW = (
    "            else:\n"
    "                if: umsg != 0\n"
    "                    c.fprintf(c.stderr, \"UnicodeDecodeError: %s\\n\", umsg)\n"
    "                else:\n"
    "                    c.fprintf(c.stderr, \"%s\\n\", p4_readerror(rcode))\n"
    "                ---\n"
    "            ---\n"
)

text = PART.read_text(encoding="utf-8")
count = text.count(OLD)
if count != 1:
    raise SystemExit(f"expected 1 match, found {count}")
PART.write_text(text.replace(OLD, NEW), encoding="utf-8", newline="\n")
print("read-failure text updated")
