"""coder, 4 December 2026: the resume point of the pause asked by the author («сделай паузу мне надо выйти на минуту --
сохрани все что нужно для восстановления работы»). The block pause_block.md is inserted after the title line of
from_coder.md, with the line ends of that file; a second run changes nothing.

    python -I -B dev/pointer_forms/coder/p2911/pause_save.py REPO
"""
import sys

repo = sys.argv[1]
path = repo + "/from_coder.md"
block_path = sys.argv[0].replace("pause_save.py", "pause_block.md")
MARK = "## Состояние на 13:50 SP 4 декабря 2026 — ПАУЗА по просьбе автора"
text = open(path, encoding="utf-8", newline="").read()
if MARK in text:
    raise SystemExit("PAUSE-SAVE: the block is already in the hand-over")
if not text.startswith("# Передача от coder"):
    raise SystemExit("PAUSE-SAVE-REFUSED: the hand-over does not start with its title")
eol = "\r\n" if "\r\n" in text[:400] else "\n"
block = open(block_path, encoding="utf-8", newline="").read().replace("\r\n", "\n").rstrip("\n")
first_end = text.index("\n") + 1
new_text = text[:first_end] + eol + block.replace("\n", eol) + eol + text[first_end:]
open(path, "w", encoding="utf-8", newline="").write(new_text)
print("written: the resume block after the title of from_coder.md (%d lines)" % (block.count("\n") + 1))
