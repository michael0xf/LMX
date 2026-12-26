ITEMS = [
("data-and-assignment-3", "Явный путь пишет в выбранную цель: присваивание указателя меняет сам указатель, присваивание Array копирует элементы в имеющееся хранилище", "", []),
("data-and-assignment-4", "Присваивание в CODE вычисляет правую часть, проверяет допуск и только потом записывает", "", []),
("expression-grouping", "Любая группа — LMX Array, названная или безымянная; круглые скобки отмечают её границу", "", []),
("expression-grouping-2", "Значение, идущее сразу за другим, начинает новое выражение; запятая заканчивает только текущее", "", []),
("expression-grouping-3", "Двусторонняя операция отделяется от обоих операндов", "Разделитель — пробел или перевод строки, продолжающий выражение; унарная операция примыкает к операнду.", ["structural-close-and-expression-7"]),
("expression-grouping-4", "Приоритет решает, какая операция связывает операнды первой", "Приоритеты операций, имеющих аналог в C, те же, что в C.", []),
("expression-grouping-7", "Выражения C — подмножество выражений LMX с поправкой на `:=`, `=`, `@` и `\\`", "Запятая C в это подмножество не входит.", []),
("structural-close-and-expression-6", "При вычислении выражения круглые скобки, короткая и блочная формы группируют одинаково", "", []),
]
GONE = [("expression-grouping-5", "правило о корне без исключений, кроме пустой строки: в книге отдельной фразы нет, а правило пустой строки уже стоит в разделе 1")]
RENAME = {"data-and-assignment-3": "path-assignment-writes-the-target", "data-and-assignment-4": "assignment-evaluates-checks-then-stores", "expression-grouping": "every-group-is-an-array", "expression-grouping-2": "adjacent-value-starts-an-expression", "expression-grouping-3": "binary-operation-is-separated", "expression-grouping-4": "precedence-as-in-c", "expression-grouping-7": "c-expressions-are-a-subset", "structural-close-and-expression-6": "grouping-forms-are-equivalent"}
