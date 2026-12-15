# Working tool of coder: the hand-over (from_coder.md) and its twin (p0mix-a4/HANDOVER-A4.md) name the copies put into git
# by the order of the author. The number of the design documents is read from the package. Every text must be found
# exactly once; a refusal writes nothing.
#   python -I handoff_git_note.py REPO
import io
import os
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
PACK = repo + "/steps/handoff/coder-20261129/"
HAND = repo + "/from_coder.md"
designs = len([name for name in os.listdir(PACK + "designs") if name.endswith(".md")])
HAND_PAIRS = [
    (
        u"Это файл-передача на случай остановки сеанса; он обновляется по ходу работы. Файл не закоммичен и в репозиторий не входит.\n",
        u"Это файл-передача на случай остановки сеанса; он обновляется по ходу работы. По указанию автора (в этом сеансе после\n"
        u"паузы, дословно: «положи все в git пожалуйста») файл закоммичен в корне репозитория вместе с пакетом передачи\n"
        u"`steps/handoff/coder-20261129/`: дизайн-документы линии, подготовка A4 и копия инструментов (опись — `README.md` и\n"
        u"`files.sha256` в пакете). Рабочие копии остаются под `build2/` и в живом каталоге инструментов.\n",
    ),
    (
        u"   Мой последний коммит — `907c9760dc19432995ec8f72b51797037f891dda` (01:55 SP): запись широких проверок\n"
        u"   дополнения A2. Код дополнения A2 —",
        u"   Мой последний коммит кода — `907c9760dc19432995ec8f72b51797037f891dda` (01:55 SP): запись широких проверок\n"
        u"   дополнения A2; затем по указанию автора закоммичены пакет передачи `steps/handoff/coder-20261129/` и этот файл\n"
        u"   (коммит следует за `dde74faa5`, его хеш — в `git log`). Код дополнения A2 —",
    ),
    (
        u"`from_coder.md` — файл передачи, в репозиторий не входит.",
        u"`from_coder.md` — файл передачи в корне репозитория.",
    ),
    (
        u"   `build2/coder-grammar-20261127/coder-tools-20261129/` (624 файлов). Цепочка —",
        u"   `build2/coder-grammar-20261127/coder-tools-20261129/`; та же копия в git —\n"
        u"   `steps/handoff/coder-20261129/coder-tools-20261129/` (число файлов — в `files.sha256` пакета). Цепочка —",
    ),
]
SECTION_PAIRS = [
    (
        u"## A4 — подготовлено в сухой копии, НЕ СОБРАНО (Sol, `SOL-CODER-P0MIX-A4-HANDOVER-ORDER-20261129`)\n\n",
        u"## A4 — подготовлено в сухой копии, НЕ СОБРАНО (Sol, `SOL-CODER-P0MIX-A4-HANDOVER-ORDER-20261129`)\n\n"
        u"- **Копии в git (по указанию автора, после паузы):** подготовка A4 — `steps/handoff/coder-20261129/p0mix-a4/` (всё, кроме\n"
        u"  объектных файлов и черновых экспортов файлов репозитория), дизайн-документы — `steps/handoff/coder-20261129/designs/`,\n"
        u"  инструменты — `steps/handoff/coder-20261129/coder-tools-20261129/`; опись и хеши — `README.md`, `files.sha256` в пакете.\n"
        u"  Рабочие копии команд ниже — по-прежнему под `build2/`; при утере `build2` пакет восстанавливается из git байт в байт\n"
        u"  (файлы пакета хранятся без преобразования концов строк).\n",
    ),
    (
        u"- **Дизайн согласован:** `build2/coder-grammar-20261127/DESIGN-P0MIX-A4.md` — разделы 1–4",
        u"- **Дизайн согласован:** `build2/coder-grammar-20261127/DESIGN-P0MIX-A4.md` (копия в git:\n"
        u"  `steps/handoff/coder-20261129/designs/DESIGN-P0MIX-A4.md`, там же все %d дизайн-документов линии) — разделы 1–4" % designs,
    ),
]
texts = {}
for path in (HAND, A + "HANDOVER-A4.md"):
    texts[path] = io.open(path, encoding="utf-8", newline="").read()
for old, new in HAND_PAIRS + SECTION_PAIRS:
    if texts[HAND].count(old) != 1:
        raise SystemExit("HANDOFF-NOTE-REFUSED: from_coder.md: the text is found %d times: %r" % (texts[HAND].count(old), old[:60]))
    texts[HAND] = texts[HAND].replace(old, new)
for old, new in SECTION_PAIRS:
    if texts[A + "HANDOVER-A4.md"].count(old) != 1:
        raise SystemExit("HANDOFF-NOTE-REFUSED: the twin: the text is found %d times: %r" % (texts[A + "HANDOVER-A4.md"].count(old), old[:60]))
    texts[A + "HANDOVER-A4.md"] = texts[A + "HANDOVER-A4.md"].replace(old, new)
for path, text in texts.items():
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
print("design documents in the package: %d" % designs)
