# Working tool of coder: the line of MEMORY.md about the order «until 03:00 SP 29 Nov» is marked as expired (the pause was
# taken at 02:51 SP by the author's clarification; all crons are deleted). The text must be found exactly once.
#   python -I memory_order.py MEMORY_DIR
import io
import sys

path = sys.argv[1].rstrip("/") + "/MEMORY.md"
text = io.open(path, encoding="utf-8", newline="").read()
OLD = u"- [ORDER IN FORCE until 03:00 SP 2026-11-29:"
NEW = (u"- [ORDER until the pause of 03:00 SP 2026-11-29 — EXPIRED: the pause was taken at 02:51 SP by the author's clarification typed in the "
       u"session («пауза ровно с 3 часов не обязательна -- в приоритете довести текущий шаг до конца»), all four crons deleted; the line as it stood:")
if text.count(OLD) != 1:
    raise SystemExit("MEMORY-ORDER-REFUSED: the text is found %d times" % text.count(OLD))
io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
print("written MEMORY.md (the order of the pause marked expired)")
