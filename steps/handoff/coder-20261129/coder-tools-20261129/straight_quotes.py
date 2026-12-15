"""Replace the guillemets I added (quotations of document text, not the author's words) by straight quotes.

    python straight_quotes.py

Only the lines listed here are touched; each replacement must find its text exactly once.
"""
import io
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
EDITS = {
    "steps/docs-edits-log.md": [
        ("удалён абзац «DATA-контракт не запрещает потребление списка…», которого", 'удалён абзац "DATA-контракт не запрещает потребление списка…", которого'),
        ("строка origin примера «Текущая проекция структурного результата»", 'строка origin примера "Текущая проекция структурного результата"'),
        ("оставлена английской («derived from `Lingvamyxa_spec.txt`, 9051–9109, …»), хотя", 'оставлена английской ("derived from `Lingvamyxa_spec.txt`, 9051–9109, …"), хотя'),
    ],
    "next_core_tasks_v3.md": [
        ("исчезли. Все 162 текста класса «не проверен» (76 этой редакции) разобраны принятым P0 через lmx-dev: 157 прошли,",
         "исчезли. Все 162 текста класса `не проверен` (76 этой редакции) разобраны принятым P0 через lmx-dev: 157 прошли,"),
    ],
}


def main():
    for rel, pairs in EDITS.items():
        path = REPO / rel
        text = path.read_bytes().decode("utf-8")
        for old, new in pairs:
            assert text.count(old) == 1, (rel, old[:40], text.count(old))
            text = text.replace(old, new)
        path.write_bytes(text.encode("utf-8"))
        print(rel, "ok", len(pairs))


if __name__ == "__main__":
    main()
