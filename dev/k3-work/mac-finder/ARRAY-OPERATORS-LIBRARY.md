# Авторская библиотека операторов над массивами: что уже есть (для 232)

Источник: `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx` (377 строк; шапка, строка 4: «Production parser/translator/runtime execution: NOT_RUN»). Соседние файлы: `src/generic_runtime.lmx` (FxApply, FxOne, FxTwo), `src/sequences_core.lmx` (FxSeqRead, FxSeqInfo, FxSeqAllocate, FxSeqStore), `src/generic_functions.lmx` (FxCaptureOne), `src/failures.lmx` (FxThrows), `src/coreStandardLisp.lmx:255-269` (единственный вызов FxArrayDepth). В сборке (`tools/assemble.py`, PARTS) файл есть.
Дизайн: `dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md` (после pull). Только чтение.

## 1. Таблица методов

| метод (точное имя) | строка | входы (TYPE) | результат | что вызывает | срез страницы |
|---|---|---|---|---|---|
| `FxArrayExpressionFill\fill` | 18 (fill 24) | context @, target @, cell @, count int, store int, validate int, writer @ | target @ | `FxApply\apply(heldCell, FxTwo\make(...))`, `FxApply\apply(writer)` | общий: все пути заполнения |
| `FxArrayResultTree\make` | 48 (make 51) | context @, layout @ | новый Array @ | `FxApply\apply(context\allocate)` | 4 (где лежит результат) |
| `FxArrayBuild\build` | 55 (build 58) | context @, cell @ | Array @ | `FxArrayResultTree\make`, `FxArrayExpressionFill\fill` | 4 |
| `FxArrayInputsAt\at` | 69 (at 74) | context @, index int, reader @ | values []@ | `FxApply\apply(heldReader, ...)`, `FxSeqAllocate\make` | 1, 2 (чтение ячеек по индексу) |
| `FxArrayElementCell\at` | 90 (at 94) | context @, index int | ячейка @ | `FxApply\apply(context\kernel, FxArrayInputsAt\at)` | 1 |
| `FxArrayElementwise\apply` | 98 (apply 101) | context @ | Array или ячейка @ | `FxArrayElementCell\at`, `FxArrayBuild\build` | 1 (`a * b`, `a + b`, сравнения) |
| `FxArrayDepthBase\apply` | 113 (apply 116) | context @, inputs @ | @ | `FxApply\apply(context\base, inputs)` | 1, 4 (базовый метод без повторного Map) |
| `FxArrayDepthCell\at` | 124 (at 128) | context @, index int | @ | `FxArrayInputsAt\at`, `FxArrayDepthBase\apply` | 1, 4 |
| `FxArrayDepth\apply` | 135 (apply 140) | context @, depth int, inputs @ | Array @ или ячейка | `FxApply\apply(context\frame, ...)`, `FxArrayDepthBase\apply`, `FxArrayExpressionFill\fill`, `FxArrayBuild\build` | **1 и 4: Map по глубине `.(d)`** (design §1) |
| `FxArrayIndexedCell\at` | 170 | context @, index int | @ | `FxApply` по term, start, stop, mapToState, reduce, finish, empty | 3 (сводка по оси, редукция) |
| `FxArrayIndexed\apply` | 198 | context @ | Array или ячейка | `FxArrayIndexedCell\at`, `FxArrayBuild\build` | **3 (`[*]` whole, design §5)** |
| `FxArrayProduct\multiply` | 209 | context @ | @ | `FxArrayIndexed\apply` | **3 (`[*]`)**; в каталоге: «FxArrayProduct\multiply -> FxArrayIndexed\apply» (docs/core_catalog/core/array_expression_forms.lmx:545) |
| `FxArrayProductProfile` | 248 | (начальные значения) | профиль: kernel `*`, reduce `+` | — | **3 (обычное матричное произведение)** |
| `FxArrayMinPlusProfile` | 254 | — | kernel `+`, reduce min | — | вне шести срезов (полугруппа min-plus) |
| `FxArrayBooleanProductProfile` | 260 | — | kernel `&`, reduce `|` | — | вне шести срезов |
| `FxArrayGf2ProductProfile` | 266 | — | kernel `&`, reduce `^` | — | вне шести срезов |
| `FxArrayFirstStart\make`, `FxArrayInitialStart\make` | 221, 228 | context @, index int | state @ | `merge(@FxArrayFoldState)`, `FxApply\apply(context\cloneInitial)` | 3 (начальное состояние редукции) |
| `FxArraySnapshot\capture` | 277 | source @ | out []@ | `FxSeqInfo\get`, `FxSeqAllocate\make`, `FxSeqRead\read`, `FxCaptureOne\capture` | (design §4: «`a := a [*] b`» — снимок правой части) |
| `FxArrayAssignPrepared\assign` | 297 | context @, source @ | target @ | `FxArraySnapshot\capture`, `FxApply` по readRhs, admit, write | (`:=` и `.:` — вне шести срезов) |
| `FxFusePrepared\run` | 326 | context @ | @ | `FxApply` по cell, `FxArrayBuild\build` | вне шести срезов (`fuse`, §6 страницы) |
| `FxMatrixPower\power` | 351 | context @, matrix @, exponent int | @ | `FxApply` по identity, copyValue, solve, multiply | вне шести срезов (целая степень; design §5 упоминает её у этого файла) |

Примечания к таблице:
- Имени `` `[*]` `` как метода библиотеки в файле нет. Матричное произведение записано как `FxArrayProduct\multiply` с профилем `FxArrayProductProfile` (kernel `` `*` ``, reduce `` `+` ``). Это прямое соответствие `[*]` только для обычного произведения; векторные и батч-правила (design §5: последние две оси, batch совпадают) в этом файле не записаны: комментарий строки 214 говорит «Whole matmul prepares its automatic axis rules and then reuses this executor», но сами правила осей в src не найдены (`axisRules` встречается только здесь и в tools/rebuild_generic_acceptance.py).
- Поля контекста, которыми пользуются методы, нигде в src не заданы: `singleResult`, `readRhs`, `cloneInitial`, `axisRules`. `mapToState`, `copyValue`, `hasResult` есть в других файлах (`hasResult` — во многих).
- Единственный вызов FxArrayDepth: `src/coreStandardLisp.lmx:268-269` (`FxKernel\operandDepthContext(heldFrame args)` → `FxArrayDepth\apply(context depth args)`). Вызовов FxArrayElementwise, FxArrayProduct, FxMatrixPower, FxArrayAssignPrepared, FxFusePrepared в src нет.

## 2. Срезы страницы (ARRAY-OPERATORS-20261228.md, «The slices, each with its judge»)

1. **Map с ядерным знаком над машинными TYPE, фиксированные формы** (`a * b`, `a + b`, сравнения, скаляр, `.(0)`, `.(2)`). В библиотеке: `FxArrayDepth\apply` (135) → `FxArrayDepthCell\at` (124) → `FxArrayDepthBase\apply` (113); поэлементно — `FxArrayElementwise\apply` (98) → `FxArrayElementCell\at` (90) → `FxArrayInputsAt\at` (69) (скаляр: `input\iterate = 0`, передаётся как есть). Судьи: s0710/02a, s0710/02b, s0785/04a, 04b. **Покрыто по структуре; вызова FxArrayElementwise нет.**
2. **То же над вычисляемыми осями** (сравнение один раз на run). В файле такой проверки не найдено: `FxArrayBuild\build` берёт `context\layout` и не сравнивает формы. **Не покрыто.**
3. **`[*]` целиком** (вектор, матрица, батч). `FxArrayProduct\multiply` (209) → `FxArrayIndexed\apply` (198) → `FxArrayIndexedCell\at` (170). Обычное матричное произведение покрыто профилем (248). Векторные и батч-правила — **не найдены в файле**. Судьи: s0710/01a (19), s0785/01a (12), 01b (отказ), первый результат s0785/04a и 04b.
4. **`.(d)` перед `[*]`**. Механизм глубины есть (`FxArrayDepth\apply` 135 с базой из `context\base`), но контекст с базой `FxArrayProduct\multiply` в src не собран. **Механизм есть, связки нет.** Судьи: s0710/01b (отказ), второй результат s0785/04a (41), 04b (87).
5. **Числа библиотеки как элементы** (`decimal` под `+` и под `[*]`). В этом файле ничего нет: общий `context\kernel` (90). **Не покрыто.**
6. **`[+]`, `[-]`, унарный `[-]`, `[=]`, `[!=]`, `[**]`**. Ни одного из этих имён в файле нет (`**` в файле не встречается). Степень `**` в книге — `A ** B` (ARRAY_EXPRESSIONS.en.md:53); целая матричная степень есть как `FxMatrixPower\power` (351), но это не `[**]`. **Не покрыто.**

## 3. Кандидаты для запуска на выпущенном ядре (mac-haiku)

Прогоны — за mac-haiku. Программы по три строки, с формами из книг. Ожидаемые ответы — из книг (CHECKS-225-all.tsv).

| кандидат (метод) | программа (три строки) | ожидаемый ответ / примечание |
|---|---|---|
| FxArrayProduct\multiply (`[*]`) | `Probe:` / `return: int` / `run:` … `p :[2][2]int (a [*] b)` (a, b — `[2][2]int`) | как s0710/01a: 19 |
| FxArrayDepth\apply (`.(0)*`) | то же с `p :[2][2]int (a .(0)* b)` | как s0710/02a: 32 |
| FxArrayDepth\apply (`.(d)[*]`) | то же с `p :[2][2]int (a .(1)[*] b)` | как s0785/04a второй результат: 41 (книжная таблица) |
| FxMatrixPower\power (`**` целая) | то же с `q :[2][2]int (a ** 2)` (неясно, что книга называет целой степенью через `**`; проверить форму) | не определено книгой — проверить |

Замечание: в каждом случае тело программы берут из `dev/k3-work/astra-web/books/` (s0710/01a, 02a; s0785/04a) — там уже записанные строки.

## 4. Оговорки

- Файл помечен как «NOT_RUN» (строка 4): ни одна строка не выполнялась ни в одном ядре.
- Страница дизайна ссылается на этот файл как на алгоритм матричной степени (design §5); её ссылка на `array_expression_ops.lmx` даёт «уже есть в библиотеке» только для FxArrayProduct и FxMatrixPower, а не для всех шести срезов.
- Дизайн-страница говорит, что `array_expression_ops.lmx` «не читалась» (её шапка). Этот список — первое чтение файла.
