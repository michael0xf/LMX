# Working tool of coder: the hand-over names the second confirmation of the A4 design by Sol (SOL-CODER-A4-HANDOVER-ACK-20261129)
# in the A4 section (from_coder.md and its twin p0mix-a4/HANDOVER-A4.md) and the owner of the foreign directory
# tools/lmx_dev/native/ in the state block (from_coder.md only). Every text must be found exactly once.
#   python -I a4_handover_fix14.py REPO HH:MM
import io
import sys

repo, clock = sys.argv[1:3]
TWO = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
ACK = (
    u"  исполнителя через `run`; докладываются только наблюдённые пути.\n"
    u"- **Закреплённая база патча:** дерево с опубликованным дополнением A2 — коммит\n",
    u"  исполнителя через `run`; докладываются только наблюдённые пути.\n"
    u"  **Подтверждено повторно Sol (" + clock + u" SP 29 Nov, `SOL-CODER-A4-HANDOVER-ACK-20261129`):** согласованный дизайн A4 и первый\n"
    u"  кандидат в его собственной стадии остаются в силе; команды этой передачи — отправной рецепт после снятия паузы.\n"
    u"- **Закреплённая база патча:** дерево с опубликованным дополнением A2 — коммит\n",
)
ONE = (
    repo + "/from_coder.md",
    u"`tools/lmx_dev/native/` (появился к 02:31 SP; не мой).",
    u"`tools/lmx_dev/native/` (появился к 02:31 SP; принадлежит отдельному приложению L2 по заказу автора, его ведёт Sol —\n"
    u"   `SOL-CODER-A4-HANDOVER-ACK-20261129`; не трогать).",
)
for path in TWO:
    text = io.open(path, encoding="utf-8", newline="").read()
    old, new = ACK
    if text.count(old) != 1:
        raise SystemExit("A4-HANDOVER-FIX14-REFUSED: %s: the text is found %d times" % (path, text.count(old)))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))
    print("written %s" % path[-40:])
path, old, new = ONE
text = io.open(path, encoding="utf-8", newline="").read()
if text.count(old) != 1:
    raise SystemExit("A4-HANDOVER-FIX14-REFUSED: %s: the text is found %d times" % (path, text.count(old)))
io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))
print("written %s (the owner of the foreign directory)" % path[-40:])
