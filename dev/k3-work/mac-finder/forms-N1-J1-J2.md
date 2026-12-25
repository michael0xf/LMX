# Формы N1, J1, J2: что сказано в книгах и docs/spec и есть ли тест

Поиск только по чтению. Файлы проекта не менялись. Пути относятся к корню репозитория. Цитаты дословные, из английского текста, если не указано иное. Тесты — из `lmx-dev/kernel-3/tests`.

## N1 — `return:` без значения

| Место | Точная фраза | Тест в kernel-3/tests |
|---|---|---|
| `html/LMX_semantics.en.md:1351` | «Bare return exits without a value; ordinary completion of the body likewise leaves the call without a return value.» | есть: `piece_call.lm2:59`, `piece_call.lm2:83`, `end_without_value.lm2:17` (голый `return` в теле) |
| `docs/spec/LMX_semantics.en.md:1590` | «Bare `return` exits without a value; `return: value` is admitted where DATA describes the result.» | то же |
| `docs/spec/LMX_semantics.en.md:1883` | «In code `return` is the return method: bare `return` keeps the exit without a value … and reaching the end of the body does not create `return`.» | то же |
| `html/LMX_semantics.ru.md:1351` | «Bare return exits без значения …» (русский вариант того же абзаца) | — |

Вывод: голый `return` и обычное окончание тела описаны одинаково. Готовый тест на голый `return` есть.

## J1 — `cast:` к типу языка C (`c.` имена), указатели и `cast` нуля

| Тема | Место | Точная фраза | Тест |
|---|---|---|---|
| `cast: (T) expression` — явное C-приведение | `docs/spec/L1_spec_en.md:475` | «`cast: (T) expression` emits an explicit C cast, not an L3 checked conversion.» | — |
| то же, на уровне L2 | `docs/spec/L2_spec_en.md:940` | «`cast: (T) value` is a machine cast, not a checked L3 conversion or proof of range, alignment, or lifetime.» | — |
| `c.name` — внешний C-символ | `docs/spec/L1_spec_en.md:475` | «`c.name` is an explicit foreign C symbol.» | — |
| `c.` имена, без авто-поиска | `html/LMX_semantics.en.md:3556` | «A foreign symbol is requested explicitly; an unknown LMX name is not automatically sent to C.» | — |
| `c.name` как атом парсера | `html/LMX_grammar.en.md:1219` | «The parser and graph builder therefore treat `c.sqrt` … as one atom each.» | — |
| запись `foreign` задаёт TYPE из заголовка | `docs/spec/L1_spec_en.md:477` | «A `foreign` record names the header that defines the type: the receiver prints that `#include` and never a body.» | — |
| переход указателя через приведение: ошибка при запуске | `html/LMX_semantics.en.md:1529` | «a type that does not fit in a cast … » (проверка делается в своей операции) | — |

Про **cast нуля** (`(cast: (@c.cJSON) 0)`) в книгах и docs/spec ничего нет: ни строки о приведении литерала `0` к указателю на C-тип не найдено.

Тесты:
- `cast` к типу C-указателя: `decimal_signs.lm2:13`, `:15`, `:18`, `:22` — `(cast: (@c.decQuad) @a)`. Это ближайшая готовая форма к `(@c.cJSON)`.
- `cast` нуля к примитиву: `graph_copy_make.lm2:27` — `(cast: (char) 0)`; `walk_random_gen.lm2:123` — то же.
- `(cast: (@c.cJSON) 0)` — **нет готового теста** с точно этой формой.

## J2 — вызов метода с результатом-указателем

| Тема | Место | Точная фраза | Тест |
|---|---|---|---|
| `return: @x` сохраняет локальное место | `docs/spec/L2_spec_en.md:912` | «`return: @x` preserves the selected local place. `return: @(right@ / 2)` evaluates the expression once and returns the address of a typed result record.» | — |
| пример `return: @int` | `html/LMX_semantics.en.md:2011–2016`; `docs/spec/LMX_semantics.en.md:201–203` | `half` возвращает `@int`, адрес остаётся действительным после возврата | — |
| вызов как значение-указатель: контейнерные операции | `html/LMX_semantics.en.md:2621` | «Universal `apply` and container operations return a pointer to a typed result record.» | — |
| `choose` возвращает указатель | `html/LMX_grammar.en.md:1134`; `docs/spec/LMX_semantics.en.md:963` | «returns a pointer to the first match» | — |
| `@: c.FILE` как записанный контракт результата | `docs/spec/implementation-notes.en.md:1180` (также `.ru.md:503`) | «`name`/`return` retain their written-description contract, including `@: c.FILE`.» | — |

Тесты:
- Вызов C-функции, которая возвращает указатель, как **значение**: `c_call_platforms.lm2:46` — `p :@char c.strstr(a "ll")`. Есть.
- Вызов C-функции как **оператор** (результат отбрасывается): `c_call_platforms.lm2:87`, `:96` — `c.printf(...)`. Есть, но результат не указатель.
- `return: @c.FILE` (именно эта форма в тесте): **нет**. `return: @KernelLmx`, `return: @KernelArena` есть (`ownership.lm2:8,88,102,127`), но это типы LMX, не `c.` типы.
