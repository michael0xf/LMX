# Причины отказов

Ядро 222 (`80b4601155`). Все группы, файлы без `LMX_Fn_Receivers`: **167 программ**. Файлы с библиотекой (170 из 337) не гоняю и помечаю «ждёт `FxKernel`» ([мост](../../../docs/spec/patterns/LMX_Fn_Receivers/validation/bridge/README.md)); группа 10 прогнана раньше и помечена так же.

| Что | Программ |
| --- | ---: |
| без библиотеки | 167 |
| верны на всех трёх дорогах | 17 |
| переводчик называет ровно одну форму | 103 |
| проверены настоящим вызовом со сверкой ответа | 36 |

Остальные пройдены **обходом**: обёртка берёт `@(Область\метод)` у каждого метода, переводчик называет по отказу на метод ([walkwrap.awk](walkwrap.awk)). Отказы, которые приносит само взятие адреса, из счёта убраны. Обход не видит мест вызова и второй отказ того же метода, поэтому «только она мешает» значит «других пока не названо».

Счёт: `sh tally.sh` по [causes.tsv](causes.tsv), по файлам [COUNT.tsv](COUNT.tsv). Короткие программы проверяет `sh causes.sh`.

## Переводчик: какая форма сколько программ открывает

| Слова отказа (ссылка на короткую программу) | Форма | Только она мешает | Всего программ |
| --- | --- | ---: | ---: |
| [a field read through a bare pointer … is not written yet](causes/field_through_at.lm2) | поле через вход или поле `:@` без названной модели (`db\x` при `db :@`) | 22 | 27 |
| [This kind of path step is not written yet](causes/path_after_call.lm2) | шаг пути после вызова или группы (`a\f(3)\g(7)`, `queue\push`) | 13 | 14 |
| [an operation whose operands only a conversion joins](causes/call_through_at_in_expression.lm2) | результат вызова или чтения через `:@` внутри выражения | 12 | 23 |
| [a returned group with a value of this TYPE](causes/returned_group_value_type.lm2) | `return: (a; b)` с таким значением | 8 | 9 |
| [an input of the group has no TYPE text](causes/group_input_without_type_text.lm2) | вход-группа `[]int: a b` | 7 | 7 |
| [a named block that has no value stands where a value is due](causes/address_of_structure_with_method.lm2) | `@Структура` с методом или результатом; `return: First` | 5 | 8 |
| [the call leaves out an input … has no value](causes/call_leaves_out_input.lm2) | вход читается в `if:`, а передан внутренним вызовом | 5 | 6 |
| [a merge of two sources in code](causes/merge_two_sources.lm2) | `merge(a b)` | 4 | 8 |
| [a step through a bare @ with no written value of a known model](causes/step_without_model.lm2) | поле через `:@` после `merge`, вызова | 4 | 6 |
| [post (a method that stands in no group of the Thread's graph)](causes/post_method_in_no_group.lm2) | `post:` из такого метода | 3 | 6 |
| [post (an answer by a path that does not begin at the root)](causes/post_answer_path.lm2) | `answer:` по пути | 3 | 4 |
| [a step after a leading backslash that is no name](causes/step_after_backslash.lm2) | вызов `\load()` после начального `\` | 3 | 4 |
| [A name that is not declared here is not written yet](causes/name_not_declared_here.lm2) | имя вызывающего без своего объявления | 2 | 5 |
| [a length of what is no Array and no pointer to a Structure](causes/length_of_at.lm2) | `length` через `:@` (законна, после 224) | 2 | 3 |
| [a form that is not written, and the walk names no rule of it](causes/form_without_a_rule.lm2) | вызов метода копии из `merge` по пути | 2 | 2 |
| [A call of a method reached through a path is not written yet](causes/call_through_path.lm2) | вызов по пути через несколько областей, `finally`, `import` | 1 | 3 |
| [a type word … at the name lm_shape_N](causes/callable_field_in_area.lm2) | поле `log :@ @(S\write)`; в словах внутреннее имя | 1 | 1 |
| [a counted step that is called](causes/counted_step_called.lm2) | `locator\resolve(1)()` | 1 | 1 |
| [the two sides of a group assignment have different numbers of places](causes/group_assignment_counts.lm2) | группа из одного вызова с двумя значениями | 1 | 1 |
| [the name is not declared](causes/name_not_declared.lm2) | именованный аргумент у вызова через `:@` | 1 | 1 |
| [the place has no value to be written](causes/place_without_value_written.lm2) | поле, объявленное без значения | 1 | 1 |
| [This form of satisfies is not written yet](causes/satisfies_form.lm2) | `satisfies(item, @Marker)` | 1 | 1 |
| [A square that is not an index, here the extent [2] before a TYPE](causes/square_before_type.lm2) | `:[2]Model` | 1 | 1 |
| [the sys operations are not written in this slice](causes/sys_operations.lm2) | `sys.*` | 0 | 2 |
| [an Array actual that is no named Array](causes/array_actual_unnamed.lm2) | поле `:@` на месте входа `[]int` | 0 | 1 |
| [the conversion table has no route from the TYPE of the actual](causes/conversion_no_route.lm2) | значение на входе TYPE `T` | 0 | 1 |
| [A declaration written as a value is not written yet](causes/declaration_as_value.lm2) | `return: (cost :int 5)` | 0 | 1 |
| [An index of an element of a path is not written yet](causes/index_of_path_element.lm2) | `state\values[index]` | 0 | 1 |
| [An index of a member of a path is not written yet](causes/index_of_path_member.lm2) | `state\next[i]` | 0 | 1 |
| [An operator applied to a whole Array is not written yet](causes/operator_on_whole_array.lm2) | `[copy(cells)]`, операция над Array | 0 | 1 |

## Интерпретатор (только программы, проверенные вызовом)

| Слова отказа (ссылка на короткую программу) | Форма | Программ |
| --- | --- | ---: |
| [a call of what is not one method of the program is not interpreted yet](causes/interpreter_call_of_no_method.lm2) | вызов по пути или результата | 5 |
| [a named block that has no value stands where a value is due](causes/block_without_value.lm2) | `return: First` | 1 |
| [holds no machine code of a method whose address is taken as @](causes/interpreter_address_of_method.lm2) | `@метода` | 1 |
| [an expression of this form is not interpreted yet](causes/interpreter_expression_form.lm2) | объявление значением | 1 |
| [the arena of the Thread has no TYPE in this graph](causes/interpreter_no_type_in_arena.lm2) | `sys.resize` у `[]char` | 1 |
| [this form of satisfies is not interpreted yet](causes/interpreter_satisfies.lm2) | `satisfies` | 1 |

## Находки помимо отказов

1. **C не собирается** при поле `free :@ @R` в области: [программа](causes/c_does_not_build_area_pointer.lm2). Примеры `075_object_pool`, `014_blackboard`; интерпретатор отвечает на них верно.
2. **Переводчик отказывает там, где интерпретатор отвечает верно**: вход читается в `if:` метода `handle`, `demo` зовёт `handle(3)`, а вызов `demo()` получает `the call leaves out an input`. [Программа](causes/call_leaves_out_input.lm2). Паттерны `035`, `036`, `037`, `005`, `047`.
3. **Имя структуры программы `Host`** и указатель на структуру с полем `:@ @Host` ломают перевод метода самого ядра `immutable\Calls\entry_lexical\invoke`; с именем `Alpha` та же программа даёт 0. [Программа](causes/name_of_program_hits_kernel.lm2).

## Примеры против книги

### Array передан входу-указателю без `@` (`html/LMX_semantics.en.md:2139`)

Найдено скриптом по именам, строки проверьте перед правкой. `perl P19` проверен: с `@out` переводится и даёт записанный ответ; в копии он исправлен ([fixes.tsv](fixes.tsv)). Остальные места лежат в файлах с библиотекой и не гонялись; входы там `@:` по исходникам библиотеки.

| Файл и строка (от `docs/spec`) | Строка | Вход и вызываемое |
| --- | --- | --- |
| `comparision/perl_comparison/source/lmx/procedural/P19.lm3:28` | `Mask\apply(out begin i)` | вход target |
| `comparision/SBCL_comparison/alternatives/lmx/S01_core.lm3:8` | `return: (calibrated; sum(calibrated)@)` | вход items, sum |
| `comparision/SBCL_comparison/alternatives/lmx/S11_core.lm3:8` | `charged := sum(charges)@` | вход items, sum |
| `comparision/SBCL_comparison/alternatives/lmx/S11_core.lm3:9` | `credited := sum(credits)@` | вход items, sum |
| `comparision/SBCL_comparison/alternatives/lmx/S23_core_memoize.lm3:23` | `result := map(items cached)` | вход items, map |
| `comparision/SBCL_comparison/source/lmx/S01.lm3:8` | `return: (calibrated; sum(calibrated)@)` | вход items, sum |
| `comparision/SBCL_comparison/source/lmx/S09.lm3:9` | `replaceRange(result start end replacement)` | вход target, replaceRange |
| `comparision/SBCL_comparison/source/lmx/S09.lm3:9` | `replaceRange(result start end replacement)` | вход values, replaceRange |
| `comparision/SBCL_comparison/source/lmx/S11.lm3:8` | `charged := sum(charges)@` | вход items, sum |
| `comparision/SBCL_comparison/source/lmx/S11.lm3:9` | `credited := sum(credits)@` | вход items, sum |
| `comparision/SBCL_comparison/source/lmx/S17.lm3:7` | `odd :[]int compress(items, items % 2 != 0)` | вход source, compress |
| `comparision/julia_comparison/source/lmx/J04.lm3:7` | `return: compress(xs mask)` | вход mask, compress |
| `comparision/julia_comparison/source/lmx/J06.lm3:6` | `return: unique(compress(xs, xs % 2 != 0))` | вход source, compress |
| `comparision/julia_comparison/source/lmx/J12.lm3:13` | `return: groupBy(unique(xs), @(Parity\key))` | вход items, unique |
| `comparision/julia_comparison/source/lmx/J22.lm3:7` | `return: last(digits 4)@` | вход items, last |
| `comparision/julia_comparison/source/lmx/J24.lm3:13` | `return: map(compress(right, x + right <= budget), partial(@(Pair\make), [x]))` | вход source, compress |
| `comparision/julia_comparison/source/lmx/procedural/J01.lm3:9` | `info :@ FxSeqInfo\get(out)` | вход source, FxSeqInfo\get |
| `comparision/julia_comparison/source/lmx/procedural/J12.lm3:23` | `FxSeqPush\append(out group)` | вход target, FxSeqPush\append |
| `comparision/perl_comparison/source/lmx/P03.lm3:7` | `balance :int (initial + sum(items)@)` | вход items, sum |
| `comparision/perl_comparison/source/lmx/P06.lm3:7` | `return: (select(items positions); select(labels positions))` | вход indices, select |
| `comparision/perl_comparison/source/lmx/P09.lm3:6` | `selected :@ unique(items)` | вход items, unique |
| `comparision/perl_comparison/source/lmx/P21.lm3:6` | `return: reverse(translate(text "ACGT" "TGCA"))@` | вход text, translate |
| `comparision/perl_comparison/source/lmx/procedural/P14.lm3:22` | `FxSeqPush\append(out, (record(part)))` | вход left, record |
| `comparision/perl_comparison/source/lmx/procedural/P17.lm3:26` | `FxSeqPush\append(out, (record(word)))` | вход left, record |
| `comparision/perl_comparison/source/lmx/procedural/P20.lm3:34` | `FxSeqPush\append(out, (record(word)))` | вход left, record |
| `patterns/11_state_and_simulation_patterns/examples/lmx/107_dirty_flag.lm3:8` | `return: maximum(values)@` | вход items, maximum |

### `077_multiton`: `return: First` вместо `return: @First`

`Registry\get` при `return: @` пишет имя структуры, а дальше ждёт один общий объект. Книга [:2496](../../../html/LMX_semantics.en.md) «A bare name of a declared Structure on either side stands for its group», [:1942](../../../html/LMX_semantics.en.md) «For a directly named Structure, `@Struct` gives the Structure's address». Текст: `return: @First`, `return: @Second`; с ним слова `a named block that has no value` уходят.

### `length(items)` при `items :@`

Форма законна (ответ `fable_pc`), тексты не трогаю; программы считаются ждущими этой формы.
