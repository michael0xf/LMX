# Working tool of coder: the paragraph of the two READMEs of the parser corpus gets the two words of the follow-up of
# the slice P0/MIX A2 (`waits`, `deep`), in Russian and in English alike. The end of the paragraph must be found once
# in each file; otherwise nothing is written.
#   python -I fu_readme.py REPO
import io
import sys

repo = sys.argv[1]
RU = repo + "/tests/parser/README.ru.md"
EN = repo + "/tests/parser/README.en.md"
RU_OLD = "Код выхода 0, когда каждое чтение равно чтению целиком, и 2 при различии или незнакомых словах."
RU_ADD = (" После способа разрезов могут стоять два слова, каждое — отдельный аргумент. `waits` печатает сразу после каждого "
          "ответа `need more` чтения строку `WAIT offset O line L phase P nodes N` (начало события раскладки, которого ждёт "
          "читатель; фаза его шага; число узлов дерева, построенного к этому моменту), печать этого дерева и `WAIT-END`. "
          "`deep` велит контролю повторного `continue` сравнивать отпечаток дерева, строк наблюдения и диагностики до него "
          "и после (а не только считать узлы); это слово — для малых фикстур.")
EN_OLD = "The exit code is 0 when every reading equals the reading whole, and 2 on a difference or on words not understood."
EN_ADD = (" After the way of cutting two words may stand, each one argument. `waits` prints, right after every answer "
          "`need more` of the reading, the line `WAIT offset O line L phase P nodes N` (the start of the layout event the "
          "reader waits for, the phase of its step, the count of the nodes of the tree built so far), the dump of that "
          "tree and `WAIT-END`. `deep` makes the control of a repeated `continue` compare a fingerprint of the tree, of "
          "the rows of the observation and of the diagnostic before and after it (and not only count the nodes); the word "
          "is for small fixtures.")
NEW_WORD = "`waits` печатает сразу"


def extend(path, old, add, marker):
    raw = io.open(path, encoding="utf-8", newline="").read()
    if marker in raw:
        print("%s: the words are there already" % path[-20:])
        return
    if raw.count(old) != 1:
        raise SystemExit("FU-README-REFUSED: %s: the end of the paragraph is found %d times" % (path, raw.count(old)))
    io.open(path, "w", encoding="utf-8", newline="").write(raw.replace(old, old + add))
    print("%s: written" % path[-20:])


extend(RU, RU_OLD, RU_ADD, NEW_WORD)
extend(EN, EN_OLD, EN_ADD, "After the way of cutting two words may stand")
