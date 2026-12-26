# Причины отказов

Ядро 222 (`80b4601155`). Прогнаны группы `patterns/10_algorithms` (12 программ: 6 задач в двух стилях) и `patterns/08_objects_and_composition` (10 программ). Остальные группы впереди.

**Итог: из 22 программ по всем трём дорогам не выполняется ни одна.** Одна (`075_object_pool`) отвечает верно в интерпретаторе, а C переводчика для неё не собирается. Неверных ответов без слов нет.

Переводчик обходит все методы программы и называет по отказу на метод, поэтому программа считается в каждой своей причине. Полные списки по файлам: [COUNT.tsv](COUNT.tsv). Счёт: `sh tally.sh` по [causes.tsv](causes.tsv). Короткие программы проверяет `sh causes.sh` (`TOOL=` переводчик из `seed/linux`); слова отказа в таблице — ссылки на них.

## Переводчик

| Слова отказа | Форма | Программ из 22 | в тексте примера |
| --- | --- | ---: | ---: |
| [`a length of what is no Array and no pointer to a Structure`](causes/length_of_at.lm2) | `length` через вход или поле `:@` | 9 | 8 |
| [`the name is not declared FxKernel`](causes/fxkernel.lm2) | библиотеке нужен мост `FxKernel` | 4 | 0 |
| [`a step through a bare @ with no written value of a known model`](causes/step_without_model.lm2) | поле через `:@` без названной модели | 4 | 2 |
| [`A statement that is a bare word is not written yet`](causes/bare_word_statement.lm2) | списки имён отказов `FxThrows\…` | 3 | 0 |
| [`the TYPE of a value that is no Array, as a value`](causes/type_of_no_array.lm2) | `type(x)` не у Array | 3 | 0 |
| [`A group that holds several values here is not written yet`](causes/group_of_values.lm2) | `copy(())`, `sys.resize` | 2 | 0 |
| [`an operation whose operands only a conversion joins`](causes/call_through_at_in_expression.lm2) | результат вызова через `:@` в выражении | 2 | 2 |
| [`a field read through a bare pointer … is not written yet`](causes/field_through_at.lm2) | `state\n` при `state :@` | 2 | 2 |
| [`A field named as an operand is not written yet`](causes/type_as_argument.lm2) | TYPE `[]int` аргументом | 2 | 2 |
| [`a type word that is no system TYPE … at the name lm_shape_N`](causes/callable_field_in_area.lm2) | поле `log :@ @(S\write)`; в словах внутреннее имя | 1 | 0 |
| [`throws list (what is copied is no list …)`](causes/throws_list_bare_name.lm2) | `copy(@(range\throws))` | 1 | 0 |
| [`a named block that has no value stands where a value is due`](causes/address_of_structure_with_method.lm2) | `@Структура`, у которой есть метод; книга [:1942](../../../html/LMX_semantics.en.md) разрешает | 1 | 1 |
| [`a named block that has no value stands where a value is due`](causes/block_without_value.lm2) | `return: First`, см. ниже | 1 | 1 |
| [`a counted step that is called`](causes/counted_step_called.lm2) | `locator\resolve(1)()` | 1 | 1 |
| [`A declaration written as a value … is not written yet`](causes/declaration_as_value.lm2) | `return: (cost :int 5)` | 1 | 1 |
| [`This kind of path step is not written yet`](causes/path_after_call.lm2) | `a\f(3)\g(7)` | 1 | 1 |
| [`This form of satisfies is not written yet`](causes/satisfies_form.lm2) | `satisfies(item, @Marker)` | 1 | 1 |
| [`throws expression (a call that can fail inside a larger expression)`](causes/throws_in_expression.lm2) | вызов с отказом, аргумент которого тоже вызов | 1 | 1 |

## Интерпретатор

| Слова отказа | Форма | Программ из 22 |
| --- | --- | ---: |
| [`holds no machine code of a method whose address is taken as @`](causes/interpreter_address_of_method.lm2) | `@метода` в интерпретаторе | 9 |
| [`a call of what is not one method of the program is not interpreted yet`](causes/interpreter_call_of_no_method.lm2) | вызов по пути или результата | 4 |
| [`a length of what is no Array … is not interpreted yet`](causes/interpreter_length.lm2) | `length` через `:@` | 3 |
| [`a named block that has no value stands where a value is due`](causes/block_without_value.lm2) | `return: First`, см. ниже | 1 |
| [`an expression of this form is not interpreted yet`](causes/interpreter_expression_form.lm2) | объявление значением | 1 |
| [`this form of satisfies is not interpreted yet`](causes/interpreter_satisfies.lm2) | `satisfies` | 1 |

## Находки помимо отказов

1. **C не собирается** при поле `free :@ @R` в области: [c_does_not_build_area_pointer](causes/c_does_not_build_area_pointer.lm2), письмо отправлено.
2. **Структура программы с именем `Host`** и указатель на структуру с полем `:@ @Host` ломают перевод метода самого ядра: `an operation whose operands only a conversion joins entry in immutable\Calls\entry_lexical\invoke`. С именем `Alpha` та же программа переводится и даёт 0. [name_of_program_hits_kernel](causes/name_of_program_hits_kernel.lm2)

## Что это значит для очереди

1. **Всё, что берёт `LMX_Fn_Receivers` (150 файлов из 337), ждёт мост `FxKernel`** и публикацию голых имён по [API](../../../docs/spec/patterns/LMX_Fn_Receivers/API.md): `range(0 3)` отвечает [`A call of a method reached through a path is not written yet. range`](causes/bare_library_name.lm2).
2. Формы самих примеров: `length`, поле и вызов через `:@` (вход, поле, результат), `@Структура` и `@метода`.

## Примеры против книги

Решения за вами.

1. **`077_multiton`**: `Registry\get` пишет `return: First` и `return: Second` при `return: @`, а дальше ждёт, что `a` и `b` укажут на один объект. Книга [:2496](../../../html/LMX_semantics.en.md) «A bare name of a declared Structure on either side stands for its group», [:1942](../../../html/LMX_semantics.en.md) «For a directly named Structure, `@Struct` gives the Structure's address». Предлагаемый текст: `return: @First`, `return: @Second`. Проверено: слова `a named block that has no value` уходят, остаётся известный отказ о поле через `:@`.
2. **`100`, `101`, `102`, `105`**: вход объявлен `items :@`, `graph :@`, от него берётся `length`. Книга [types.en.md:24](../../../html/operators/types.en.md) «The standalone `@` denotes an untyped native address», [:1974](../../../html/LMX_semantics.en.md) «`[]@` stores raw void-pointer addresses; those addresses do not automatically designate typed graph records», [:2365](../../../html/LMX_semantics.en.md) `length(S)` определена для Structure и Array. Если `@`-вход по книге теряет тип Array, переводчик прав. Замена для плоского массива проверена: `items :[]int`. Для списков смежности замены сейчас нет: `row :@[]int rows[0]` отвечает `a view is taken of a Structure or an Array`.
