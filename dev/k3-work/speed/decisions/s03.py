ITEMS = [
("lexical-name-visibility", "Имя вводит объявление, а не употребление; объявления DATA становятся видны по порядку на своём уровне", "", []),
("q-coder-self-answers-20261204-3", "Точное имя в обратных кавычках может содержать любые байты, кроме нулевого, и в исполняемом коде тоже", "", []),
("square-meaning-at-compile-7", "Точка внутри слова — часть имени", "Запрет пути через точку в коде проверяет компиляция, а не парсер.", ["square-meaning-at-compile-6"]),
("square-operation-first-3", "У операторов, методов и значений одно пространство имён; оператором может быть и слово", "", []),
("forms-in-the-clean-graph-2", "Имена полей хранятся не в узлах графа, а в таблице «адрес значения — имя»", "", ["data-and-assignment-2"]),
("grammar-graph-methods-4", "Повторённое имя выбирают номером вхождения, с нуля: `S\\(number)field`", "", []),
("kernel-redesign", "Незаполненное собственное место кадр берёт из активного кадра того же лексического объявления; граф при этом не меняется", "", []),
]
ITEMS += [
("data-and-assignment", "DATA метода — его непосредственный parent: там описаны входы, значения по умолчанию и результат", "", ["grammar-graph-methods-2"]),
("grammar-graph-methods-3", "Объявление, сохранённое в графе, отдельно от своего вычисленного значения, и его физический parent не меняется", "", []),
("grammar-graph-methods-5", "`moveField` переносит существующую Structure в выбранный элемент нового parent", "", []),
("kernel-redesign-2", "`c.*` и `py.*` — двери в другие языки; точка внутри имени не делает его путём: `c.sqrt` — один атом", "", []),
]
MOVED = ["structures-are-data-4"]
GONE = [
("structures-are-data", "не правило, а пример одной переменной"),
("required-explicit-actual-2", "не правило, а поручение исправить спецификацию"),
("q-coder-self-answers-20261204", "заменено 14 декабря: «Повторные объявления разрешены. Выбор вхождения записывается (number)name» (01-LMX-rules §5)"),
("q-coder-self-answers-20261204-5", "заменено 14 декабря тем же §5: повторное объявление переменной не отказ"),
("step-by-name-by-the-address-of-the-name-2", "уже в пунктах fable_pc за 26 декабря"),
("step-by-name-by-the-address-of-the-name-5", "уже в пунктах fable_pc за 26 декабря"),
]
RENAME = {'lexical-name-visibility': 'declaration-introduces-a-name', 'q-coder-self-answers-20261204-3': 'exact-name-in-backticks', 'square-meaning-at-compile-7': 'dot-is-part-of-a-word', 'square-operation-first-3': 'one-namespace', 'forms-in-the-clean-graph-2': 'names-in-the-address-table', 'grammar-graph-methods-4': 'repeated-name-by-number', 'kernel-redesign': 'frame-fills-its-own-place', 'data-and-assignment': 'data-is-the-parent-of-code', 'grammar-graph-methods-3': 'retained-declaration-keeps-its-parent', 'grammar-graph-methods-5': 'movefield-moves-a-structure', 'kernel-redesign-2': 'doors-and-dotted-atoms'}
