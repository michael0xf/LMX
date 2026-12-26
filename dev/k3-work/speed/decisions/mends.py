# fable_pc's mends of 26 December, applied by assemble.py over the items: links that the book got later, items that were missing, moves, contract places
G = "[Грамматика](../html/LMX_grammar.ru.md#%s)"; S = "[Семантика](../html/LMX_semantics.ru.md#%s)"
def book(a, line):
    items[a], n = re.subn(r"(?m)^\*\*В книге\.\*\*.*$", lambda m: "**В книге.** " + line, items[a]); assert n == 1, a
def new(a, title, rule, day, line, after=None, section=None, key=None):
    items[a] = '<a id="%s"></a>\n### %s\n\n**Правило.** %s\n**С какого дня.** %s.\n**В книге.** %s\n' % (a, title, rule, day, line)
def move(a, to):
    for n in order: order[n] = [x for x in order[n] if x != a]
    for k in added: added[k] = [x for x in added[k] if x != a]
    added[to].append(a)
new("native-code-does-not-call-the-interpreter", "Скомпилированный код интерпретатор не вызывает", "Интерпретатор вызывает нативные методы, а нативный код интерпретатор не вызывает: тот — отдельный актор, и скомпилированная часть о нём не знает. Поэтому нативный вызов метода без машинного кода отвергается словами: нужны `sys.compile` и `endturn`, или Thread исполняется интерпретатором.", "18 декабря 2026 года", "Нет.\n**В договоре.** docs/spec/LMX_semantics.en.md:103.")
added["native"].insert(added["native"].index("mode-is-chosen-at-endturn") + 1, "native-code-does-not-call-the-interpreter")
new("grouper-unwraps-only-single-atoms", "Группировщик разворачивает только одиночные атомы", "Группа — не выражение и никогда не растворяется: обёртки из одного элемента снимаются, пока не появится атом, пустая группа или группа из нескольких полей.", "24 декабря 2026 года", S % "primitive-graph-values" + ".")
added["expressions"].append("grouper-unwraps-only-single-atoms")
new("unsuffixed-number-is-exact", "Число без суффикса получает по одной таблице тип, хранящий его значение точно, и операции над такими числами точны", "`0.1 + 0.2` — это 0.3, а не сумма `double` из C.", "17 и 20 декабря 2026 года", S % "primitive-graph-values" + ".")
added["numbers"].append("unsuffixed-number-is-exact")
x = items["builder-computes-static-addresses"]
items["builder-computes-static-addresses"] = x.replace("при статических шагах и одном разрешении имён", "при четырёх условиях").replace("Цели, объявленные позже, доделываются в конце постройки.", "Только статические шаги; одно разрешение имён; цели, объявленные позже, доделываются в конце постройки; результат — обычная запись указателя.")
for a in ("overflow-keeps-low-bits", "number-keeps-its-typed-spelling", "pointer-and-number-go-by-the-conversion-table"):
    move(a, "numbers")
move("waiting-wakes-where-it-pays", "actors")
book("c-expressions-are-a-subset", "Нет.")
items["until-else-neighbours"] = items["until-else-neighbours"].replace(" — для `until`; для `else` — нет.", ".")
items["file-name-is-the-structure-name"] = items["file-name-is-the-structure-name"].replace("; о файлах пакета отдельной фразы нет.", ".")
for a, anchor in (("return-in-a-supplied-body", "branches"), ("writing-into-the-graph", "frame-and-graph-assignment"), ("frame-structures-are-temporary", "frame-and-graph-assignment"),
                  ("unused-initial-value-is-not-called", "computed-field-address"), ("default-is-computed-in-the-callee-frame", "computed-field-address"),
                  ("graph-mutations-are-not-forbidden", "frame-and-graph-assignment"), ("common-type-comes-from-a-table", "operand-receiver"), ("test-takes-any-code", "test-receiver-contract"),
                  ("free-name-requirements-only-when-provable", "binding-chain"), ("case-reaches-direct-children-only", "choose-type-branch")):
    book(a, S % anchor + ".")
for a in ("dot-is-the-first-step-into-a-package", "file-name-is-the-structure-name", "import-star-follows-a-package", "package-names-are-lower-case"):
    book(a, G % "field-paths-and-updates" + ".")
# the items of the kernel's construction: their place is the contract
for a, where in (("graph-tool-repeats-a-graph-whole", "нет"), ("graph-tool-serves-the-kernel-start", "нет"), ("kernel-imprint-is-the-minimal-part", "нет"), ("imprint-is-the-same-generated-c", "нет"),
                 ("l1-grammar-is-lmx", "нет"), ("mail-is-the-only-synchronisation", "docs/spec/CORE.md:731"), ("kernel-is-split-into-actors", "docs/spec/CORE.md:152"),
                 ("r0-is-an-actor-like-any", "docs/spec/CORE.md:66"), ("review-principles", "нет")):
    items[a] = items[a].rstrip() + "\n**В договоре.** %s.\n" % where.rstrip(".")
# the second letter: one item is cancelled by the redesign of 14 December, and more sentences stand in the books
for n in order: order[n] = [x for x in order[n] if x != "type-with-expressions-is-a-template"]
for k in added: added[k] = [x for x in added[k] if x != "type-with-expressions-is-a-template"]
del items["type-with-expressions-is-a-template"]
for a, anchor in (("choose-takes-the-sequence-of-full-types", "choose-type-branch"), ("user-operators-are-registered-first", "operand-receiver"),
                  ("operator-implementation-by-expression-type", "mathematics"), ("body-reads-its-own-graph", "retained-data-frame")):
    book(a, S % anchor + ".")
book("names-are-restricted-only-where-compiled", G % "identifiers" + ".")
items["choose-takes-the-sequence-of-full-types"] = items["choose-takes-the-sequence-of-full-types"].rstrip() + "\n**В договоре.** docs/spec/CORE.md:19.\n"
foot["gone"].append(("type-with-expressions-is-a-template", "решение от 12 декабря отменено редизайном 14 декабря (01-LMX-rules.ru.md:134: замена выражений в голове на `e0`, `e1`, `n0` отменена; грамматика :951); запись `2026-12-12-type-counts-template-structure.md` — пункт `pointer-depth-is-always-known`"))
# the third letter: the contract places of the two graph items
items["graph-tool-serves-the-kernel-start"] = items["graph-tool-serves-the-kernel-start"].replace("**В договоре.** нет.", "**В договоре.** docs/spec/CORE.md:821; docs/spec/kernel-implementation.en.md:153.")
items["builder-computes-static-addresses"] = items["builder-computes-static-addresses"].rstrip() + "\n**В договоре.** нет.\n"
# every item the books do not hold says its place in the contract, or that there is none: mac-opus writes the missing sentences from these lines
items["graph-tool-repeats-a-graph-whole"] = items["graph-tool-repeats-a-graph-whole"].replace("**В договоре.** нет.", "**В договоре.** docs/spec/kernel-implementation.en.md:153.")
PLACE = {"reading-is-one-pass": "docs/spec/CORE.md:831", "one-pass-parser-sees-back-and-up": "docs/spec/CORE.md:831", "graph-is-data-not-code": "docs/spec/CORE.md:849",
         "one-graph-no-start-or-shadow-parts": "docs/spec/CORE.md:58", "program-restores-its-graph-at-start": "docs/spec/kernel-implementation.en.md:157 (близко)", "another-thread-is-reached-by-post": "docs/spec/CORE.md:740"}
def places():
    for a in items:
        if "**В книге.** Нет" in items[a] and "**В договоре.**" not in items[a]:
            items[a] = items[a].rstrip() + "\n**В договоре.** %s.\n" % PLACE.get(a, "нет")
places()
# mac-opus put the missing sentences into the contract (main c1ee166a5c); fable_pc gave the places
C, K = "docs/spec/CORE.md", "docs/spec/kernel-implementation.en.md"
for a, where in (("imprint-is-the-same-generated-c", C + ":236"), ("no-limit-of-c-functions-per-method", K + ":143"),
                 ("waiting-wakes-where-it-pays", C + ", абзац «A Thread that waits for a letter waits with an upper limit»"),
                 ("kernel-is-split-into-actors", C + ":330"), ("r0-is-an-actor-like-any", C + ":66"), ("builder-computes-static-addresses", K + ":147"),
                 ("a-table-is-ordinary-lmx", K + ":145"), ("program-restores-its-graph-at-start", K + ":162"), ("no-value-nesting-beyond-primitives", "docs/spec/L2_spec_en.md:306"),
                 ("l1-grammar-is-lmx", "docs/spec/L1_spec_en.md:319–323"), ("arrays-are-shared-for-reading", C + ", абзац «Mail is the only synchronization»")):
    items[a], n = re.subn(r"(?m)^\*\*В договоре\.\*\*.*$", lambda m: "**В договоре.** " + where + ".", items[a]); assert n == 1, (a, n)
x = items["builder-computes-static-addresses"]
items["builder-computes-static-addresses"] = x.replace("цели, объявленные позже, доделываются в конце постройки;", "цели, объявленные позже, доделываются в конце постройки, и если цель не нашлась, это отказ словами;")
assert "отказ словами" in items["builder-computes-static-addresses"]
# fable_pc's three additions from finder's «nowhere» remarks in the entries due for removal
new("ambiguity-is-refused", "Неоднозначность отвергается", "Запись, которую общие правила читают двояко, получает отказ; частного правила для неё не вводят. Слова автора: «Все неоднозначности отвергаются».", "1 декабря 2026 года; повторено 23 декабря", "Нет.\n**В договоре.** нет.")
order[1].append("ambiguity-is-refused")
new("record-where-it-would-compile", "Объявление становится готовой записью там, где компилятор принял бы его как написано", "Если компилятор дал бы ошибку, в графе остаётся дерево, как написано. `[2]char: t \"ab\"` — запись, `[3]char: t \"ab\"` — дерево; `@char: s \"abc\"` — запись: типа достаточно, значение — массив неизменяемой длины 3.", "8 декабря 2026 года", "Нет.\n**В договоре.** нет.")
order[2].append("record-where-it-would-compile")
items["assignment-changes-length"] = items["assignment-changes-length"].rstrip() + "\nО неоднозначности — [отдельный пункт](#ambiguity-is-refused).\n"
x = items["control-words-read-the-graph"]
rule = "**Правило.** Подпарсера для ресиверов нет: любая голова, слово ядра или Structure программы, получает одни и те же поля чистого графа (9 декабря). Что с ними делать, решает сам ресивер: управляющие слова читают поля прямо, без поиска именованных аргументов (24 декабря)."
x = re.sub(r"(?m)^\*\*Правило\.\*\*.*\n", "", x)
x = re.sub(r"(?m)^\*\*С какого дня\.\*\*.*$", lambda m: rule + "\n**С какого дня.** 9 и 24 декабря 2026 года.", x)
assert rule in x
items["control-words-read-the-graph"] = x
