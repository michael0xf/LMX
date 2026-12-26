ITEMS = [
("required-explicit-actual", "`required` требует, чтобы аргумент был передан явно", "Значения по умолчанию — это данные и явной передачей не считаются.", []),
("actuals-separated-by-spaces", "Фактические аргументы разделяются пробелом", "`;` делит на сегменты: `f(1; 2)` передаёт две безымянные Structure.", []),
("depth-modifier-named-argument", "`.(E)` передаёт следующей операции или вызову именованный аргумент `depth`", "", []),
("c-sizeof-is-a-door-2", "В `call` вход `code` выбирает исполняемую цель, `args` даёт её аргументы", "", []),
]
GONE = [("one-prefix-argument-in-square-brackets", "уже в пункте fable_pc за 26 декабря (раздел 1)")]
RENAME = {"required-explicit-actual": "required-means-passed-explicitly", "actuals-separated-by-spaces": "actuals-are-separated-by-spaces", "depth-modifier-named-argument": "depth-modifier-passes-depth", "c-sizeof-is-a-door-2": "call-code-selects-the-target"}
