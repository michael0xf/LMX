# Вызовы, где входу `@` (указатель) отдан Array по имени без `@` (для fable_pc через mac-numbers / opus). Только чтение, mac-finder.

Правило (DECISIONS.md:767, «Адрес массива пишется явно: `@b`»): входу-указателю передают `@b`; без `@` массив копируется во вход-массив, а входу-указателю отказано. Книга, 12.1.3:
- html/LMX_semantics.en.md:2139 — «To retain an existing Array's identity, pass a compatible pointer such as `@b` to an `@[]int` input.»
- html/LMX_semantics.ru.md:2139 — «Для сохранения тождества существующего массива передайте совместимый указатель, например `@b` во вход `@[]int`.»

Решает вход по объявлению: `:@`, `@:`-блок или `@[]T` — указатель; `[]T` или `T` — значение (копия). Вид вызова сам по себе не решает (см. уточнение mac-numbers).

## A. Вход объявлен `@` (указатель), вызов отдаёт имя Array без `@` — нарушение

Все строки — из dev/k3-work/astra-web/books/. Объявление входа — в библиотеке (сигнатура), не в книге; ссылка на книгу — по правилу выше (книги с этим вызовом на страницах не найдены: grep по html/docs пустой).

| программа | строка вызова | вызов как написан | аргументы-Array без `@` | объявление входа (файл:строка) | вход |
|---|---|---|---|---|---|
| s2772/01a.lm2 | 7 | `b :[]int replaceRange(a 1 2 v)` | `a`, `v` | src/sequences_mutation.lmx:8 (`target :@`) и :10 (`values :@`), метод `replaceRange` строка 12 | `@` (target и values) |
| s2772/01b.lm2 | 7 | `b :[]int replaceRange(a 1 2 v)` | `a`, `v` | то же | `@` |
| s2772/02a.lm2 | 7 | `b :[]int splice(a 1 2 v)` | `a`, `v` | src/sequences_mutation.lmx:71 (`target :@`) и :73 (`values :@`), метод `splice` строка 75 | `@` |
| s2772/02b.lm2 | 7 | `b :[]int splice(a 1 2 v)` | `a`, `v` | то же | `@` |
| s2772/03a.lm2 | 7 | `b :[]int splice(a 1 1 v)` | `a`, `v` | то же | `@` |
| s2772/03b.lm2 | 7 | `b :[]int splice(a 1 2 v)` | `a`, `v` | то же | `@` |
| s2790/03a.lm2 | 7 | `b :[]int replaceRange(a 1 2 v)` | `a`, `v` | то же | `@` |
| s2790/03b.lm2 | 7 | `b :[]int splice(a 1 2 v)` | `a`, `v` | то же | `@` |
| s2781/01a.lm2 | 6 | `return: hasPrefix(s "ab")` | `s` (`s :[]char`) | docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx:149-151 (`hasPrefix:`, блок `@: source pattern`) | `@` (source) |
| s2781/01b.lm2 | 6 | `return: hasPrefix(s "bc")` | `s` | то же | `@` |
| s2781/02a.lm2 | 6 | `return: hasSuffix(s "cd")` | `s` | operations.lmx:157 (`hasSuffix:`, блок `@: source pattern`) | `@` |
| s2781/02b.lm2 | 6 | `return: hasSuffix(s "bc")` | `s` | то же | `@` |

Примечание: в s2772/s2790 `v :[]int [8]` — `values` тоже пишется как `@`-вход; отметить для fable_pc. Программы s0739/03a, 03b пишут `@a` и `@addition` — это правильная форма (для сравнения).

## B. Вход — значение или форма языка `sys.*` — не нарушение по объявлению

| программа | строка | вызов | аргумент | почему не нарушение |
|---|---|---|---|---|
| s0785/03a.lm2, 03b.lm2 | 6-8 | `linear\norm(a)`, `linear\cond(a)`, `linear\slogdet(a)` | `a` | lmx-dev/libraries/math/math.lm2:14-16 — вход `A :T` (значение, не `@`); внутри метода берётся `@A` |
| s2207/01a, 01b, 02b | 5-6 | `sys.descriptor(a)`, `sys.resize(a, 1)` | `a` | форма языка sys: docs/spec/L2_spec_en.md:87, 145-146 — `sys.resize(S, n)`, `sys.descriptor(S)` принимают имя Array |
| s2113/02a, 02b, 03a, 03b, 04a, 04b | 5 | `sys.capacity(a)`, `sys.reserve(a, 12)`, `sys.descriptor(a)` | `a` | то же (L2_spec_en.md:119, 133, 146) |
| s2327/01a, 01b | 5 | `sys.capacity(a)` | `a` | то же |
| s2344/01a, 01b, 02a, 02b | 5 | `d :@ sys.descriptor(a)` | `a` | то же |
| s2986/01a, 01b; s3001/01a, 01b; s3320/02a, 02b; s3387/01a, 01b | 5, 8, 14 | `sys.fromLmx(text)`, `sys.fromLmx(bytes)` | `text`, `bytes` | sys-форма; контракт входа не найден в книге (см. раздел C) |
| s0726/01a, 01b | 5 | `sys.priority(name)` | `name` | sys-форма (имя) |

## C. Входы в DATA группы (значения), не у метода — не нарушение (поправка fable_pc)

Входы метода стоят в DATA его группы, строкой выше метода, а не под самим методом. Все три входа ниже — значения (`[]T`), массив в них копируется, имя без `@` верно (fable_pc: o-types0235 как раз проверяет копию). Раздел остаётся как написано, открытых вопросов нет.

| программа | строка | вызов | вход (DATA группы) | решение |
|---|---|---|---|---|
| o-types0235/01b.lm2 | 11 | `copied :int Copy\setFirst(source)` | `Copy:` строка 2: `data :[]int [0 0]` (метод `setFirst:` строка 4) | значение (копия), не нарушение |
| o-types0235/01a.lm2 | 11 | то же | то же | то же |
| s3261/01a.lm2 | 18, 19 | `Reservation\covers(held [34 3 7])`, `(held [34 3 1])` | `Reservation:` строки 1–2: `prefix :[]int`, `address :[]int` (метод `covers:` строка 5) | значения, не нарушение |
| s3261/01b.lm2 | 18, 19 | то же | то же | то же |
| s3387/01a.lm2, 01b.lm2 | 16 | `Local\deliver("https://…" payload)` | `Local:` строки 1–3: `uri :[]char`, `bytes :[]char` (метод `deliver:` строка 5) | значения, не нарушение |
| s3387/01a, 01b | 8 | `sys.fromLmx(bytes)` | см. B: контракт `sys.fromLmx` в книге не найден | sys-форма |

## D. Что ещё нужно

- Книжных страниц, где эти программы цитируются с номером строки (ru и en), по поиску не нашлось: grep по html/ и docs/ даёт только правило 12.1.3. Если нужна ссылка «страница и строка» для каждой программы — это новая работа по книгам.
- Библиотека `LMX_Receivers.lmx` содержит те же `splice`/`replaceRange` (строки 2629, 2692, 8844); сигнатуры там совпадают с src/sequences_mutation.lmx (target :@, values :@) — не сверял построчно.
