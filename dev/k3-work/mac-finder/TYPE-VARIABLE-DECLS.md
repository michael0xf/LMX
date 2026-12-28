# Объявления, берущие TYPE из переменной (не Array), docs/spec/patterns/LMX_Fn_Receivers/src

Эвристика: `имя :T`, где T — имя, объявленное в библиотеке (значение или группа), T не системный тип и не ключевое слово (return, if, throws, while, …). Array (`[]…`) сюда не попадает, потому что перед типом стоит `[`. Комментарии срезаны. Не проверено вручную: T может быть группой, а не переменной; имя-ключевое слово исключено.

Всего: 6 в 5 файлах.

## По файлам

| файл | число |
|---|---|
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 2 |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 1 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 1 |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 1 |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 1 |

## Строки

| файл | строка | имя | T | текст |
|---|---|---|---|---|
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 56 | independent | `RxSlotPatch` | `independent: RxSlotPatch:` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 397 | independent | `AndData` | `independent: AndData:` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 227 | arg | `T` | `arg :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 45 | value | `T` | `value :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 53 | value | `T` | `value :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 40 | arg | `T` | `arg :T` |
