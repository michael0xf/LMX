# Формы интерпретатора, найденные печатью места отказа (mac-haiku, 24 декабря 2026)

База: `dev/k3-work/texts/own/kernel-3/kernel` (e7326436d) поверх f9373e0f9. Переводчик для проверок: инструмент f9373e0f9 (`build/mac-haiku/tool-f9373e0f9/b`); ядро с правкой переводится им же, без пересборки инструмента.

## Сделано словами: sizeof выражения

`apply.py KERNELFOLDER` меняет только `interpreter.lm2`, в группе `state_slot_to_int` (два новых метода и одна строка в `sized`). Выражение, которое ничего не вызывает и не идёт по пути (числа, знаки, имена мест, группа из них), вычисляется для своего TYPE, и ответом становится размер этого TYPE (C99 6.5.3.4). Вызов или путь внутри — отказ словами: «a sizeof of an expression with a call or a path is not interpreted yet». Без изменений остаются `sizeof(T)` и `sizeof` массивов.

`forms_cases.lm2` — восемь текстов в харнессе `text_expected` из `interpreter_bare.lm2`: `sizeof(~5)` 4, `sizeof((8LL != 13LL) ^ 13LL)` 8, `sizeof(5)` 4, `sizeof(1 + 1LL)` 8, `sizeof(8 != 13)` 4, `sizeof(n)` 8 для `size_t: n := 5U`, `sizeof(longlong)` 8 и отказ словами для `sizeof(one\f())`. На пропатченном ядре 8 из 8; на базе первый текст падает.

Одна строка должна поменяться во всех копиях `interpreter_check.lm2` (lmx-dev, mac-numbers, mac-sonnet): case `sizeof(x)` для `x :int 5` теперь даёт 4, а не старый отказ. `apply_check.py TESTSFOLDER` меняет её в одной папке. С правкой ядра и без неё проверка даёт 1.

## Не сделано: отправлено как место

- Головы `@@:`, `@(2):`, `@(2)int:`, `@@int:`: переводчик их не принимает (`@:` и `@int:` работают). Отказ `a call of what is not one method` идёт из `interpreter.lm2`, где блок не стал объявлением; `a declaration of this form` для `@@int:` — из того же места, где голова даёт 0. Разбор головы типа — в `builder.lm2` (`coloned`, `arena_place_declared_to_ref_lmx\head`, `classify`), это не правится словами.
- Строка с фигурными скобками внутри литерала объявления (`list :@char "[]{}"`, `"{}"`): отказ `a declaration of this form` в `interpreter.lm2` (`declared_of`), форма ячейки объявления не та, которую он берёт. Пары `[]`, `[x`, `x]` проходят.
