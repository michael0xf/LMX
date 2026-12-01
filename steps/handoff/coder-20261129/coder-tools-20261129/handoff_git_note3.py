# Working tool of coder: the hand-over and its twin describe the WHOLE package again (the author: «раз уж написал --
# не убирай»): the sentences reduced by handoff_git_note2.py return to the wording of handoff_git_note.py. Every text
# must be found exactly once; a refusal writes nothing.
#   python -I handoff_git_note3.py REPO
import io
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
HAND = repo + "/from_coder.md"
HAND_PAIRS = [
    (
        u"`steps/handoff/coder-20261129/`: дизайн-документы линии и исходники — подготовки A4 и инструментов. Рабочие копии\n"
        u"остаются под `build2/` и в живом каталоге инструментов.\n",
        u"`steps/handoff/coder-20261129/`: дизайн-документы линии, подготовка A4 и копия инструментов (опись — `README.md` и\n"
        u"`files.sha256` в пакете). Рабочие копии остаются под `build2/` и в живом каталоге инструментов.\n",
    ),
    (
        u"   `build2/coder-grammar-20261127/coder-tools-20261129/`; исходники инструментов в git —\n"
        u"   `steps/handoff/coder-20261129/coder-tools-20261129/`. Цепочка —",
        u"   `build2/coder-grammar-20261127/coder-tools-20261129/`; та же копия в git —\n"
        u"   `steps/handoff/coder-20261129/coder-tools-20261129/` (число файлов — в `files.sha256` пакета). Цепочка —",
    ),
]
SECTION = (
    u"- **Копии в git (по указанию автора, после паузы):** дизайн-документы — `steps/handoff/coder-20261129/designs/`, исходники\n"
    u"  подготовки A4 (сухая копия, патч и его база, подготовленные случаи) — `steps/handoff/coder-20261129/p0mix-a4/`, исходники\n"
    u"  инструментов — `steps/handoff/coder-20261129/coder-tools-20261129/`. Рабочие копии команд ниже — по-прежнему под `build2/`;\n"
    u"  расписки, стадии и устаревший патч остаются вне git.\n",
    u"- **Копии в git (по указанию автора, после паузы):** подготовка A4 — `steps/handoff/coder-20261129/p0mix-a4/` (всё, кроме\n"
    u"  объектных файлов и черновых экспортов файлов репозитория), дизайн-документы — `steps/handoff/coder-20261129/designs/`,\n"
    u"  инструменты — `steps/handoff/coder-20261129/coder-tools-20261129/`; опись и хеши — `README.md`, `files.sha256` в пакете.\n"
    u"  Рабочие копии команд ниже — по-прежнему под `build2/`; при утере `build2` пакет восстанавливается из git байт в байт\n"
    u"  (файлы пакета хранятся без преобразования концов строк).\n",
)
texts = {path: io.open(path, encoding="utf-8", newline="").read() for path in (HAND, A + "HANDOVER-A4.md")}
for old, new in HAND_PAIRS:
    if texts[HAND].count(old) != 1:
        raise SystemExit("HANDOFF-NOTE3-REFUSED: from_coder.md: the text is found %d times: %r" % (texts[HAND].count(old), old[:50]))
    texts[HAND] = texts[HAND].replace(old, new)
old, new = SECTION
for path in (HAND, A + "HANDOVER-A4.md"):
    if texts[path].count(old) != 1:
        raise SystemExit("HANDOFF-NOTE3-REFUSED: %s: the text is found %d times" % (path[-20:], texts[path].count(old)))
    texts[path] = texts[path].replace(old, new)
for path, text in texts.items():
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
