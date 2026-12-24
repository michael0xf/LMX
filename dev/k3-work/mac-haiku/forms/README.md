# Формы интерпретатора, найденные печатью места отказа (mac-haiku, 24 декабря 2026)

База: `BASE` (f9373e0f9 и файлы texts/own из e7326436d поверх него). Переводчик для проверок: инструмент f9373e0f9. Правка ядра переводится им же, без пересборки инструмента.

## sizeof выражения (`apply.py KERNELFOLDER`)

Меняет только `interpreter.lm2`, группу `state_slot_to_int`. Работает и на базе, и на первой версии (уже применённой в texts/own): ответ «тот же» в обоих случаях.

Выражение вычисляется для своего TYPE, и ответом становится размер TYPE (C99 6.5.3.4), только если оно:
- ничего не вызывает и не идёт по пути (числа, знаки, имена мест, группа из них);
- не присваивает и не меняет место: `:=`, `.:`, составные `op=` (кроме `!=`, `<=`, `>=`), `var++`, `++var`, `var--`, `--var`;
- делит или берёт остаток только на записанное число, не равное нулю (`8 / 2`, `8 % 3`).

Иначе отказ словами, до вычисления: «a sizeof of an expression with a call or a path is not interpreted yet», «a sizeof of an assignment or an increment is not interpreted yet», «a sizeof of a division or a remainder by what is not a written number other than zero is not interpreted yet».

Проверено (interpreter_sizeof.lm2, 20 случаев на пропатченном ядре): 20 из 20. Печать дыр на первой версии: `x++` и `--x` меняли `x`; `1 / 0` и `8 / x` при `x = 0` давали ошибку операции вместо значения.

## Тест и строка

- `kernel-3/tests/interpreter_sizeof.lm2`, строка в `ACCEPTANCE-ROWS.tsv` (вход `InterpreterSizeof\run`, ожидание 0).
- `apply_check.py TESTSFOLDER` меняет одну строку в `interpreter_check.lm2` (случай `sizeof(x)` для `x :int 5` даёт 4, а не старый отказ); нужен в трёх копиях (lmx-dev, mac-numbers, mac-sonnet).

## Не сделано: отправлено как место

- Головы `@@:`, `@(2):`, `@(2)int:`, `@@int:`: переводчик их не принимает (`@:` и `@int:` работают). Разбор головы в `builder.lm2`, не в словах.
- Строка с фигурными скобками внутри литерала объявления (`list :@char "{}"`): отказ `a declaration of this form` в `declared_of`, ячейка объявления не той формы. Пары `[]`, `[x`, `x]` проходят.

## Печать

`probe/gen_probe.py` и два сгенерированных probe: `forms_probe_heads_braces.lm2` (головы и скобки), `forms_probe_holes.lm2` (присваивания, инкременты, деление).
