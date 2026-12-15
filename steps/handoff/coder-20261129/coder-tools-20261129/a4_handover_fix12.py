# Working tool of coder: the hand-over states the result of the token check exactly (every token of the draft witness text
# is produced by its generator). The same replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md; found exactly once.
#   python -I a4_handover_fix12.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
OLD = u"  сверены `token_check.py`; ожидания строк — из форматов вывода сценариев; при отказе генератора читать расписку и\n"
NEW = (
    u"  сверены `token_check.py` (02:33 SP: все 39 токенов текста генератор даёт; `@@AGAIN@@` в тексте не используется — так же\n"
    u"  у генератора дополнения); ожидания строк — из форматов вывода сценариев; при отказе генератора читать расписку и\n"
)
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("A4-HANDOVER-FIX12-REFUSED: %s: the text is found %d times" % (path, text.count(OLD)))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("written %s" % path[-40:])
