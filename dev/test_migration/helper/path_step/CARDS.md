# CARDS — перенос пяти строк набора с держателем merge (SONNET-HELPER-PATHSTEP-20261130-01, правка -02)

Норма: путь по имени вычисляемого объявления (`@: R merge(…)` в данных) результата merge не
находит — отказ 3; результат merge доступен там, где объявление исполняется, — в кадре вызова
(#path-reads-no-execution; #complete-source-graph; #retained-data-frame, последняя строка таблицы).
Черновики — в этом каталоге, рядом с CARDS.md. В новых текстах нет fn: и sub:.

Форма тел (правка -02 по замечанию sonnet): тело метода — дочерняя Structure `name:` с блоком
CODE внутри области (правило 1 структурного вызова, AGENT_RULES.md#structural-call-migration);
`name(…)` — вызов, не объявление. Формалы — прямые поля области, отдельного `args` у тела нет
(правило 2). Вызовы — `area\name(…)`.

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
ссылки — внутри тела `c:` области CArea, в кадре вызова; публикация итога через Observed.

Черновик: merge_reference.lm2. Ожидание в шапке: построение проходит; Observed\seen = 102
(9*10 + 7 + 5: R\a := 9, S\a := 7, R\p читает N\a = 5); Observed\n_a = 5. (вывод из текста черновика)

## 2. merge_held (selfbuild/tests/graph/merge_held.lm3)

Назначение: держатель merge построен в своих данных; финальная ссылка показывает полное
значение; вызов читает фактическое место по пути (`mytest(pack)` с pack = merge(args; a 5)).

Строки, теряющие смысл:
- selfbuild/tests/graph/merge_held.lm3:6 — `@: pack merge(mytest\args; (int: a 5))` — в данных main;
- :12 — `int: r mytest(main\data\pack)` — путь к pack не найдет merge-результат;
- :16 — `@: observed_pack main\data\pack` — то же.

Новое ожидание: (#retained-data-frame) merge выполняется в кадре вызова; фактические вызову
поставляет явный `call(pack MyArea\mytest)`.

Что остаётся: состав pack (значения c 3 и a 5), вызов тела с pack как структурой фактических,
результат c*10+a.

Черновик: merge_held.lm2. Ожидание в шапке: Observed\seen = 35 (c 3, a 5 → 3*10+5).
(вывод из текста черновика)

Ответ на вопрос 2 (sonnet-02): форма вызова — `call(pack MyArea\mytest)` по правилу 3
структурного вызова (AGENT_RULES.md#structural-call-migration, пункт 3: «В явном
`call(A area\name)` структура `A` поставляет аргументы»); якорь указан в этой карточке и в
шапке черновика. В новой форме у тела нет дочернего `args` — формалы суть поля области, —
поэтому прежний `merge(MyArea\mytest\args; …)` не выражаем; pack собирается как
`merge(MyArea; (int: a 5))` — целая область как носитель значений c 3 / a 5 (предположение:
последняя часть merge поставляет a 5 — взято из состава pack исходного теста).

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
- :13 — `fn: g R` — построение функции из R по пути (fn: в новых текстах запрещено);
- :22 — `int: r2 main\data\r2` (r2 := g(1) в main) — вызов g опирается на R из данных.

Новое ожидание: (#path-reads-no-execution) путь к R — отказ 3; (#complete-source-graph)
merge дескрипторов — результат в кадре вызова, где объявление исполнено.

Ответ на вопрос 1 (sonnet-02: «fn не вернётся… попробуй структурную форму»): черновик
descriptor_merge.lm2 СОСТАВЛЕН — «две области, одна без тела»: F1 (формалы a; b 12, `return: int`,
тело `calc:`), F2 (те же формалы, b 17, `return: int`, без тела); в кадре `@: R merge(F1; F2)`;
вызовы `R\calc(1)` и `F1\calc(1)`. Вывод ожидания по книге: «При вызове `area\name(…)` исполняется
`name`, а DATA берутся из его родителя `area`» — родитель при пути `R\calc` есть R (merge несёт
дочернее тело как часть Structure), поэтому b читается из R (= 17); передача тела как значения
(`F1\calc` без скобок) сохранила бы исходного родителя — правило 3. Ожидание шапки:
Observed\from_r = 17, Observed\from_f1 = 12.

Два возможных исхода (если вывод не принят):
1. `R\calc(1)` читает b из R → 17 — назначение (новая сигнатура из merge) структурной формой
   сохранено; черновик принимается как есть.
2. Вызов находит тело с исходным родителем F1 → b = 12 в обоих наблюдениях — назначение
   «вызов из R берёт b из R» книгой не выражено; тогда строка возвращается sonnet с этой
   программой (descriptor_merge.lm2) и исходами 1/2 как открытым вопросом автору.
Дополнительное предположение черновика: merge несёт дочернее тело `calc:` как обычную часть
Structure (та же карта частей, что в merge_nested_part).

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
1. merge_held: предположение «последняя часть merge поставляет a 5» (pack = merge(MyArea;
   (int: a 5))) — композиция берётся из состава исходного pack; форма вызова ответена
   (`call(pack MyArea\mytest)`, якорь — правило 3).
2. descriptor_merge: черновик составлен; исход 1 (b из R = 17) выведен правилом «DATA берутся
   из его родителя»; если принят исход 2 (b из F1 = 12 в обоих) — строка возвращается автору
   с программой и исходами (см. карточку 4).
