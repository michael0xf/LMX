# Working tool of coder: put a new state section of the hand-off file before the previous newest one and redate the
# title.   python -I from_coder_update.py FROM_CODER_MD SECTION_MD HH:MM
import io
import sys

path, section_path, clock = sys.argv[1:4]
text = io.open(path, encoding="utf-8").read()
section = io.open(section_path, encoding="utf-8").read().rstrip("\n")
head = "# Передача от coder — 2026-11-28, "
first = text.index(head)
rest = text.index("\n", first)
title = text[first:rest]
if title.index(", ") + 6 > len(title):
    raise SystemExit("FROM-CODER-REFUSED: the title")
old_clock = title[title.index(", ") + 2:title.index(", ") + 7]
marker = "## Состояние на " + old_clock + " (самое свежее;"
if text.count(marker) != 1:
    raise SystemExit("FROM-CODER-REFUSED: the newest section is not at " + old_clock)
text = text.replace(title, title.replace(", " + old_clock, ", " + clock, 1), 1)
text = text.replace(marker, section + "\n\n## Состояние на " + old_clock + " (история;", 1)
io.open(path, "w", encoding="utf-8", newline="\n").write(text)
print("from_coder.md: the newest state is at %s; the section of %s is history" % (clock, old_clock))
