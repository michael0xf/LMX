# CARDS — перенос пяти строк набора с держателем merge (SONNET-HELPER-PATHSTEP-20261130-01)

Норма: путь по имени вычисляемого объявления (`@: R merge(…)` в данных) результата merge не
находит — отказ 3; результат merge доступен там, где объявление исполняется, — в кадре вызова
(#path-reads-no-execution; #complete-source-graph; #retained-data-frame, последняя строка таблицы).
Черновики — в этом каталоге, рядом с CARDS.md. В новых текстах нет fn: и sub:.

## 1. merge_reference (selfbuild/tests/graph/merge_reference.lm3)

Назначение: R/S построены merge из M/N с ссылочной частью `(@: p int @N\a)`; записи по явным
путям; финальные ссылки показывают обе полные копии.

Строки, теряющие смысл (файл:номер):
- selfbuild/tests/graph/merge_reference.lm3:8-9 — `@: R merge(M; N; (…))`, `@: S merge(M; …)` — в данных:
  Structure с головой `@`, результата merge в графе нет;
- :26-27 — `main\data\R\a := 9`, `main\data\S\a := 7` — путь к вычисляемому указателю не находит поля;
- :28-29 — `int: r_seen \main\data\R\p`, `int: s_seen \main\data\S\p` — то же;
- :32-33 — `@: observed_R/S main\data\R|S` — адрес вычисляемого объявления не разыменовывается в печать.

Новое ожидание: (#path-reads-no-execution) путь по имени `@: R merge(…)` в данных — отказ 3;
(#retained-data-frame) результат merge читается в кадре вызова, где объявление исполнилось.

Что остаётся: состав частей merge (M/N, ссылочная часть `@N\a`), записи в результат и чтение
ссылки — внутри метода в кадре вызова; публикация итога через Observed.

Черновик: merge_reference.lm2. Ожидание в шапке: построение проходит; Observed\seen = 97 + 5
(R\a := 9, S\a := 7, R\p читает N\a = 5); Observed\n_a = 5. (вывод из текста черновика)

## 2. merge_held (selfbuild/tests/graph/merge_held.lm3)

Назначение: держатель merge построен в своих данных; финальная ссылка показывает полное
значение; вызов читает фактическое место по пути (`mytest(pack)` с pack = merge(args; a 5)).

Строки, теряющие смысл:
- selfbuild/tests/graph/merge_held.lm3:6 — `@: pack merge(mytest\args; (int: a 5))` — в данных main;
- :12 — `int: r mytest(main\data\pack)` — путь к pack не найдет merge-результат;
- :16 — `@: observed_pack main\data\pack` — то же.

Новое ожидание: (#retained-data-frame) merge выполняется в кадре вызова; вызов метода с pack
как фактическим берёт значения из кадра.

Что остаётся: состав pack (args: c 3; a 5), вызов метода с pack, результат c*10+a.

Черновик: merge_held.lm2. Ожидание в шапке: Observed\seen = 35 (mytest: c 3, a 5 → 3*10+5).
(вывод из текста черновика)

## 3. declare_merge (selfbuild/tests/graph/declare_merge.lm3)

Назначение: держатель merge объявляется ресивером `@`; повторное `@: R merge(B; A)` — второе
вхождение ([0]R/[1]R); Plain\R — обычная Structure с атомами A B; S:S — вложение без цикла;
корневые наблюдения показывают обе копии после прохода данных.

Строки, теряющие смысл:
- selfbuild/tests/graph/declare_merge.lm3:21-22 — `@: R merge(A; B)`, `@: R merge(B; A)` — в данных;
- :31-32 — `int: first main\data\[0]R\y`, `int: second main\data\[1]R\x` — пути к вычисляемым
  объявлениям;
- :35-36 — `@: observed_first/second main\data\[0]R|[1]R` — то же.

Новое ожидание: (#path-reads-no-execution) пути `main\data\[0]R|[1]R` — отказ 3;
(#retained-data-frame) оба merge и чтения вхождений — в кадре вызова.

Что остаётся: два отдельных merge в кадре, чтение обоих вхождений по индексам, Plain\R и S:S
как данные main_case, length-чтения.

Черновик: declare_merge.lm2. Ожидание в шапке: Observed\first = 2 (R[0]\y), Observed\second = 1
(R[1]\x), Observed\plain_len = 2, Observed\s_len = 1. (вывод из текста черновика)

## 4. descriptor_merge (selfbuild/tests/graph/descriptor_merge.lm3)

Назначение: дескриптор f2 без тела сливается с f1 общими правилами Structure (args берёт
умолчание b 7, return — слово f2, код остаётся f1); `@: R merge(f1; f2)` держит R как данные;
`fn: g R` делает функцию g из R; g(1) читает b из новой сигнатуры (17), f1(1) — свою (12).

Строки, теряющие смысл:
- selfbuild/tests/graph/descriptor_merge.lm3:12 — `@: R merge(f1; f2)` — R в данных — вычисляемое
  объявление, результата в графе нет;
- :13 — `fn: g R` — построение функции из R по пути (fn: в новых текстах запрещено, а дескриптор
  метода без fn:/sub: не существует);
- :22 — `int: r2 main\data\r2` (r2 := g(1) в main) — вызов g опирается на R из данных.

Новое ожидание: (#path-reads-no-execution) путь к R — отказ 3; (#complete-source-graph)
merge дескрипторов — результат в кадре вызова, где объявление исполнено.

Что остаётся: по правилам 1-2 (нет fn:/sub: в новых текстах) дескриптор метода сам по себе
не записывается: merge частей дескриптора (args/return/код) не выражается областью без fn:.
Назначение теста по норме СОХРАНИТЬ НЕЛЬЗЯ — черновик не выдуман. (открытый вопрос sonnet:
вернуть descriptor_merge в перенос после возвращения fn:-дескрипторов в грамматику.)

## 5. merge_nested_part (selfbuild/tests/graph/merge_nested_part.lm3)

Назначение: merge компонует соответствующие части Structure по одним правилам и одной карте:
R\P держит u (из A) и v (из B), R\x — от A; A и B остаются как написаны; корневые чтения
сохраняют счётчики полей.

Строки, теряющие смысл:
- selfbuild/tests/graph/merge_nested_part.lm3:13 — `@: R merge(A; B)` — R в данных;
- :30-32 — `int: u main\data\R\P\u`, `int: v main\data\R\P\v`, `int: x main\data\R\x` — пути;
- :36 — `@: observed_R main\data\R` — то же.

Новое ожидание: (#path-reads-no-execution) путь `main\data\R` — отказ 3;
(#retained-data-frame) merge и чтения P\u, P\v, R\x — в кадре вызова.

Что остаётся: вложенная композиция P (u из A, v из B), счётчики length(A), length(A\P),
length(B), length(B\P) — в кадре вызова; публикация через Observed.

Черновик: merge_nested_part.lm2. Ожидание в шапке: Observed\u = 2, Observed\v = 3, Observed\x = 1,
Observed\counts = 2/1/2/1. (вывод из текста черновика)

## Открытые вопросы
1. descriptor_merge: подтверждить, что перенос строки откладывается до возвращения
   fn:-дескрипторов (правила 1-2 запрещают fn: в новых текстах; черновик не выдуман).
2. merge_held: форма вызова `MyArea\mytest(pack)` — целая Structure как фактический args —
   соответствует ли замыслу «вызов читает фактическое место по пути», или expected другой
   формы вызова (уточнение не блокирует черновик).
