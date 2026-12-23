# Проверка формы Array при инициализации: всё, что сказано и записано

Запрос fable_pc. Только факты с файлом и строкой; оценок нет. Формулы `size_t` для числа осей и наибольшего размера (мой поиск) — mac-finder ищет их на Mac; здесь дано то, что найдено в Windows-корпусе.

## Три строки

1. **Однозначность.** Есть одна фраза автора о том, что отвергается: «Присвоение в документации неоднозачно поэтому отвергается -- ты должен применять общие правила. Все неоднозначности отвергаются.» (`LMX_blog/2026-12-01-type-prefix-forms.md:78`, в разделе «Допуск по типу; неоднозначное отвергается», строки 66–78; автор, третье сообщение). Что такое однозначное соответствие, автор не определил. Фразы «если есть однозначное соответствие — принимать» в корпусе **не найдено**: она есть только в тексте задания fable_pc (23.12, через mac-opus), в записи блога не встречается.
2. **Формулы `size_t`.** Ни одной формулы для числа осей или наибольшего размера оси в виде `size_t` автор не давал, в книге и в guide их нет. В коде формула произведения есть: `lmx-dev/kernel-3/kernel/arrays.lm2:6–30` читает произведение размеров и число неизвестных осей (`size_t: factor := 1U, missing := 0U`); проверки переполнения произведения в ядре не найдено (поиск `overflow`, `SIZE_MAX` по `memory.lm2`, `arrays.lm2`, `arena.lm2` пуст). Формулы «длина ≤ размер_t» в `docs/spec/ARRAY_STORAGE.en.md` нет: единственная строка про перенос — «diagnosed without truncation or wraparound» (`:170`).
3. **Источник с собственными осями.** Сказано только для плоского источника и для двух осей с той же длиной. Автор (23.12, `LMX_blog/2026-12-23-array-lengths-of-receiver-and-source.md:32`): «у меня там были примеры -- как раз плоский из шести он должен принять, из 7 -- нет, из 5 нет». Для `[3][2]int` при получателе `[2][3]int` прямого предложения нет. Книга (`html/LMX_semantics.en.md:1996`): «`[2][3]int` and `[3][2]int` | Different ordered axis constraints» — это различие типов, не правило присваивания. Книга `:2006`: «A parameter of type `@[]int` can point to a `[2][3]int` Array, which retains both axes. Assignment checks the destination shape.»

## A. Слова автора

**Индексы.** `dev/k3-work/finder/AUTHOR-WORDS.md:98` (допуск, «все неоднозначности отвергаются»), `:259` (требование размерности `[](оси)Model`), `:248` (счётчик в скобках). Журнал до 2 декабря (`git show 3324c44b8^`) — файлы `2026-11-27-array-axis-sizes.md` и `2026-11-29-array-admission.md` (второй есть и в текущем `LMX_blog/`).

**1 декабря, `LMX_blog/2026-12-01-type-prefix-forms.md`:**
- Строка 22 (автор): «`[](ТУТ НИКАКАЯ НЕ ДЛИНА)`».
- Строка 23 (агент, текст выдержки): «Целое в скобках после `[]` — число осей: `[](3)int` равно `[][][]int`. Одномерный Array целых в этих скобках задаёт точные размеры осей: при `[]int: sizes [2 2 3 3]` требование `[](sizes)T` равно `[2][2][3][3]T`. Длина — свойство значения, она в TYPE не входит.» — это пересказ, автор — в строках 45–57 (ниже).
- Строка 45 (автор): «"@(2)" это "@@", "[](2)" это "[][]" А []([2 3]) это [2][3]»
- Строка 53 (автор): «[](Expression)Model принимает int или массив из Expression (размерность которая хранится в дескрипторе типа)»
- Строка 57 (автор): «Надо [](оси)Model: где оси задаются либо числом (безразмерные) ли массивом (размерные), более общий тип принимает менее общий при присваивании, типы не меняются, наоборот не принимает»
- Строка 72 (автор): «Да, в документе кто-то сделал баг»; строка 74 (автор): «только "u := b"»
- Строка 78 (автор): «Присвоение в документации неоднозачно поэтому отвергается -- ты должен применять общие правила. Все неоднозначности отвергаются.»
- Строки 80–82 — текст агента (не автор): «Размер, требуемый местом, следует из типа, а не из текущей длины значения…»

**2 декабря, `LMX_blog/2026-12-02-arrays-lmx-link.md`:**
- Строка 9 (автор): «присваивание массивов это именно копирование в storage, без изменения дескриптора того кому присваивают (иначе мы получим плохую ситуацию с length).»
- Строка 11 (автор): «все массивы, которые объявлены без указания точного размера -- динамические (там где указаны отдельные оси -- capacity выделяется пропрционально им). Память под массивы, у которых при создании указана вся длина осей, выделяется сразу и capacity у них нет -- они не меняют своего размера.»

**12 декабря, `LMX_blog/2026-12-12-type-counts-template-structure.md`:** строки 135–136 (агент, по «восьмой реплике»): «`[N]type` и `@(N)type` — вычисляемые runtime типы… Неопределённым, как размер динамического массива `[]type`, бывает только размер оси; вложенность указателей…». Строка 66: «Тождество типов. Тип с выражением отождествляется по имени-шаблону: [a]@(b)T и [c]@(d)T — один тип. С типами без выражений он не смешивается: [n]int и []i…». Автора цитат в этих строках нет.

**23 декабря, `LMX_blog/2026-12-23-array-lengths-of-receiver-and-source.md`** (целиком, 40 строк):
- Строка 8 (автор, первый ответ, отменён): «…если принимающий тип с фиксированной длиной то OK если он равен либо больше, если не фиксированной то capacity позволяет любую принять»
- Строка 20 (автор, действующий): «присваивание это не какой-то merge. В данном случае длина меняется. И я дал ошибочный ответ про "такой же или больше" для массивов с фиксированной длиной. В книге написано должно быть что фиксированный тип не принимает другие фиксированные типы с другой длиной…»
- Строка 26 (автор): «"запись с ;" -- это там просто способ помечать безымянные структуры, просто на этих примерах мы распиывали пвеоедение присваивания»
- Строка 32 (автор): «к сожалению если в книге не написано что принимает плоский из шести, и нет примера то значит плохо книгу написали. У меня там были примеры -- как раз плоский из шести он должен принять, из 7 -- нет, из 5 нет»

**Журнал до 2 декабря** — `git show 3324c44b8^:LMX_blog/2026-11-29-array-admission.md`: «более конкретизированные типы всегда подходят более общим.Наоборот -- нет. `[2][3]int` это одномерный массив в памяти, какие проблемы?» (автор, строка 5); «более конкретизированные типы всегда подходят более общим. Наоборот -- нет.» (автор, строка 9). Файл `2026-11-27-array-axis-sizes.md`: «форму описания типа "[]\(sizes)type" где sizes -- не число а массив чисел» (автор в чате Sol, 27.11).

## B. Книга и guide

`html/LMX_semantics.en.md` (раздел 12, строки 1902–2080):
- `:1902` «A dynamic Array may allocate extra storage: its capacity is at least its length.» (вместе с определением «For shape `[d0, …, dN−1]`, its total length is the product of the extents» — строка 1906)
- `:1929` «Each `[]` or `[extent]` adds one axis, from outermost to innermost. Empty brackets leave the size unspecified.»
- `:1939` «Written row boundaries check rectangular input and flatten it, but neither become persistent shape metadata nor specialize the type.»
- `:1941` «A flat `[][]int: [1 2 3 4 5 6]` is valid without guessing a rectangle… One missing extent can be derived by exact division of the current length by the positive product of the known extents. Multiple missing extents remain unknown.»
- `:1943` «A noninteger or negative extent, contradictory rows, violated explicit extent, or nonexact division is invalid. For example, `[][3]int: [1 2 3 4 5]` cannot be repaired by padding or truncation.»
- `:1947` «When the expression contains a variable, a call or a user-defined operator, its value becomes known at runtime.»
- `:1960` «Given `sizes :[]int [2 2 3 3]`, reading `sizes` in `[](sizes)T` yields the same concrete type as `[2][2][3][3]T`. An individual extent may be zero. The number of axes and the pointer depth must be positive.»
- `:1973` «For typed Arrays, assignment copies admitted elements into destination storage… If the destination has no fixed length, its length becomes the length of the source.»
- `:1979` «`b := u` is not an error: length 3 matches `[3]int`. L3 and the L2 interpreter accept it. `L2 native`, compiled L2, does not check. Compilation of all three emits only a `warning`.»
- `:1981` «Constructing an Array for the new call differs from assigning to an established Array. The latter copies elements after checking shape.»
- `:2006` «Assignment checks the destination shape. The length of a flat six-element Array alone does not imply the shape `[2][3]`.»
- `:2029` «L3 and interpreted L2 check the final index once against `0 <= k < length(array)`… index 6 fails with the implicit `interpreter` failure.»
- Раздел 6.4 (`:697–740`): пример матрицы `:807` — «a :[2][2]int [2 1 0 3]» (строки 807–816, таблица значений).

`html/LMX_grammar.en.md`: `:906` «`[][3]int` describes a two-dimensional Array of integers. The first extent is unspecified, and each row has three elements along the second axis.»; `:910` «fixed :[2][5]int [[1 2 3 4 5] [1 2 3 4 5]]»; `:961` «[][]int: [[1 2] [3 4] [5 6]]». Про `;` в списке и динамический постфикс в грамматике прямых предложений не найдено (поиск `semicolon`, `row`, `postfix`).

`docs/spec/LMX_semantics_guide.en.md` (раздел 6, строки 224–258): `:224` «`[](3)` describes a void Array with three unspecified axes, while `[]([2 3])` describes extents 2 and 3.»; `:242` «Explicit row boundaries validate rectangular input and flatten it; they do not…»; `:254` «A flat initializer supplies elements but does not always determine every extent… without choosing between shapes `[2,3]` and `[3,2]`.»; `:256` «When exactly one axis is unknown, its extent follows by exact division of the length by the positive product of the other extents. Thus `[][3]int: [1 2 3 4 5]` is invalid.»; `:258` «A zero extent cannot determine another unknown axis.»

**История книги (`git log -p -- html/LMX_semantics.en.md docs/spec/LMX_semantics_guide.en.md html/LMX_grammar.en.md`).** Удалённые фразы про оси и размеры:
- `86effd64d` (14.12): «Resizing is explicit: `sys\resize(S,n)` changes dynamic length within the original type and axis constraints, while `sys\reserve(S,n)` changes only spare storage. Fully specified axis extents, including zero, create a fixed Array without capacity.»
- `2787720cd` (14.12): «The same omitted-element form supports axis requirements: `[](3)` requires three unspecified axes; `[]([2 3])` specifies extents 2 and 3.» (эта фраза есть сейчас как `:1971`, восстановлена позже)
- `c2ae59ed5` (14.12): «positive, while an extent may be zero. Canonical normalization stores the full…» (удалено)
- `5f314b44b` (23.12, текущее): «`sys.reserve(S,n)` changes dynamic reserve alone…» — прежний текст о длине заменён на «Array assignment changes the elements and, where the length is not fixed, the length.»
Формулы «наибольшего размера» или «числа осей не больше …» в истории книги и guide по этим путям не найдены (поиск `size_t`, `largest`, `maximum`, `overflow`, `SIZE_MAX` по diff).

## C. Наши тексты (не слова автора)

`docs/spec/ARRAY_STORAGE.en.md`:
- `:3` «An array has a **shape**, the lengths of its axes, and **storage** for its elements.»
- `:17–19` «Each consecutive `[]` or `[extent-expression]` prefix describes one axis…»
- `:104–112` (раздел shape inference): «the known last-axis size 3 partitions the six initializer elements…»; «The first and fourth declarations have type [][3]int, from which shape `[2,3]`…»
- `:136–138`: «A size is an exact axis constraint. If some axes remain unspecified, the reserve is proportional to the explicitly supplied axes…»
- `:170`: «The expression must yield a finite nonnegative integer admitted by the existing integer/size contract. A negative, noninteger, unavailable, or unsupported size is diagnosed without truncation or wraparound.»
- `:227–228` (таблица): «All axis lengths explicitly specified, for example `[2][3]int` | Fixed… Length is immutable.»
- `:697` (раздел о произведениях): «Check integer products/offsets without wraparound and publish one flat Array» — это про view/offset, не про форму инициализатора.
- `docs/spec/CORE.md` и `design/`: по словам `ARRAY_STORAGE`, `shape`, `axis`, `extent` — только список файлов (`design/astra/*.md`, `design/names-p1-2/*.md`); подробно не читал.

## D. Код (`lmx-dev/kernel-3/kernel`, и `lmx-dev/old/kernel-2`)

- **Формула произведения и неизвестных осей.** `arrays.lm2:6–30` (`arena_description_product_unknown`, `read`): `size_t: factor := 1U, missing := 0U`; при `actual = absent_size` или `expression_size` — `missing += 1U`; иначе `actual != size` → `return: 1`. Для `old/kernel-2/kernel/arrays.lm2:4–10` — тот же метод.
- **Допуск длины по делимости.** `arrays.lm2:58–67` (`admits`): `if: unknown = 0U || product = 0U` → `return: count = product`; иначе `return: count % product = 0U`. Это точное деление из книги `:1941`.
- **Строки и оси инициализатора.** `admission.lm2:158–194` (проверка «rows agree with the axes»); `admission.lm2:206` (`axis\rows := axis\extent`); `admission.lm2:312–320` (`opened`): `if: … axis\rows != length(square)` → `return: 1` (строки не прямоугольны).
- **Два неизвестных.** `array_commit.lm2:23–24`: `if: Arrays\arena_description_product_unknown\read(...) != 0 || unknown > 1U` (отказ при более чем одной неизвестной оси).
- **Ёмкость.** `arrays.lm2:105–107`: `if: unknown != 0U && unknown < length(shape) && capacity < product` → `capacity := product`.
- **Размер в `size_t` и переполнение.** Проверки переполнения произведения в ядре не найдено (`arrays.lm2`, `admission.lm2`, `memory.lm2`, `arena.lm2`). Выделение `Memory\count_size\allocate` (`memory.lm2:397`) получает число и размер; проверки на переполнение внутри не видны (не читал полностью).
- **Старое ядро.** `lmx-dev/old/kernel-2/kernel/admission.lm2:316–319` — тот же приём `product_unknown`; `arrays.lm2:4–10`.

**Тесты, покрывающие это.**
- `lmx-dev/kernel-3/tests/extents.lm2` (акцептанс `extents`, `tools/lmx_dev/acceptance_cases.tsv:68`): «The extents of Array TYPES that a head writes as an expression… (extent_of_an_overflowing_sum)» — 25 случаев в `extents-reference.txt`.
- `array_assign` (`array_assign.lm2`, «an assignment of an Array to an Array copies the elements»); `array_declared_from_array` («an Array declared from another Array copies its elements»); `array_commit`; `array_snapshot` и `array_snapshot_oom`; `arrays`; `arrays_family` (haiku: «the matrix of Arrays»); `data_rows` («rows of literals are data, not statements»); `char_array_text`.
- Отказы без названия отказа: `arrays_growth_int_m07`, `arrays_growth_pointer_m14`, `arrays_growth_structure_m20` («sys.resize is not written in native code yet»); `arrays_pointer_depth_m11` («a pointer of depth 2 to int declared by a count, not written yet»); `refused_structure_array`.

Таблица акцептанса: `tools/lmx_dev/acceptance_cases.tsv` — строки `extents` (68), `array_assign`, `array_declared_from_array`, `array_commit`, `arrays_*`. Точно, какие случаи покрывают `[2][3]` против `[3][2]`, не проверял.
