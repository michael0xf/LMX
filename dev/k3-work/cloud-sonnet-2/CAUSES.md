# Причины отказов

Ядро 222 (`80b4601155`). Прогнана группа `patterns/10_algorithms`: 12 программ (6 задач, процедурная и функциональная), остальные группы впереди.

**Итог группы: ни одна из 12 не транслируется и не выполняется.** Ответов, расходящихся без слов, нет.

Переводчик обходит все методы программы и называет по отказу на метод, поэтому программа считается в каждой своей причине, а не только в первой. Полные списки по файлам: [COUNT.tsv](COUNT.tsv).

## Переводчик

| Отказ дословно (имя в конце меняется) | Где | Программ из 12 | Короткая программа |
| --- | --- | ---: | --- |
| `a length of what is no Array and no pointer to a Structure …` | 8 в примерах, 1 в библиотеке | 9 | [length_of_at](causes/length_of_at.lm2) |
| `the name is not declared FxKernel` | библиотека: мост `FxKernel` | 4 | [fxkernel](causes/fxkernel.lm2) |
| `A statement that is a bare word is not written yet. …` | библиотека: списки `FxThrows\…` | 3 | [bare_word_statement](causes/bare_word_statement.lm2) |
| `the TYPE of a value that is no Array, as a value …` | библиотека: `FxSeqPredicate\truth` | 3 | [type_of_no_array](causes/type_of_no_array.lm2) |
| `a step through a bare `@` with no written value of a known model: …` | библиотека: `FxApply\apply` | 2 | [step_without_model](causes/step_without_model.lm2) |
| `A group that holds several values here is not written yet. …` | библиотека: `FxOne\make`, `FxTwo\make` | 2 | [group_of_values](causes/group_of_values.lm2) |
| `A field named as an operand is not written yet in this position. make` | пример: TYPE `[]int` аргументом | 2 | [type_as_argument](causes/type_as_argument.lm2) |
| `a field read through a bare pointer, whose Structure is not named at the place, is not written yet …` | пример: `state\n` при `state :@` | 1 | [field_through_at](causes/field_through_at.lm2) |
| `throws expression (a call that can fail inside a larger expression) …` | пример: `LowerBoundStep\search` | 1 | [throws_in_expression](causes/throws_in_expression.lm2) |
| `throws list (what is copied is no list and no method of the program) copy` | `copy(@(range\throws))`: голое библиотечное имя | 1 | [throws_list_bare_name](causes/throws_list_bare_name.lm2) |
| `A call of a method reached through a path is not written yet. …` | вызов голого библиотечного имени (вне группы 10 проверено пробой) | | [bare_library_name](causes/bare_library_name.lm2) |

## Интерпретатор

| Отказ дословно | Программ из 12 | Короткая программа |
| --- | ---: | --- |
| `a call of a post was not made: the running program holds no machine code of a method whose address is taken as `@`: …` | 8 | [interpreter_address_of_method](causes/interpreter_address_of_method.lm2) |
| `a call of a post was not made: a length of what is no Array and no pointer to a Structure is not interpreted yet` | 3 | [interpreter_length](causes/interpreter_length.lm2) |

Короткие программы проверяет `sh dev/k3-work/cloud-sonnet-2/causes.sh` (`TOOL=` переводчик из `seed/linux`).

## Что это значит для очереди

1. **Библиотека целиком ждёт мост `FxKernel`.** Пока его нет, ни одна программа на `LMX_Fn_Receivers` не заработает, какие бы формы ни добавили. Таких файлов в описи 150 из 337.
2. **Публикация голых имён** (`map`, `range`, `partial`) по [API](../../../docs/spec/patterns/LMX_Fn_Receivers/API.md) в ядре отсутствует.
3. Формы самих примеров группы 10: `length` и поле через вход или поле `:@`, TYPE аргументом, `@метода` в интерпретаторе.

## Примеры против книги

Пока один вопрос, решения за вами. Примеры 101, 102, 105 и 100 объявляют вход как `graph :@`, `items :@` и берут от него `length(…)`. Книга: [types.en.md:24](../../../html/operators/types.en.md) «The standalone `@` denotes an untyped native address», [semantics :1974](../../../html/LMX_semantics.en.md) «`[]@` stores raw void-pointer addresses; those addresses do not automatically designate typed graph records», [:2365](../../../html/LMX_semantics.en.md) `length(S)` определена для Structure и Array. Если `@`-вход по книге теряет тип Array, примеры против книги, а переводчик отказывает верно. Замена для плоского массива, проверена: `items :[]int`, `length(items)` даёт 3. Для списков смежности замены сейчас нет: `rows :[]@` и `row :@[]int rows[0]` отвечают `a view is taken of a Structure or an Array`.
