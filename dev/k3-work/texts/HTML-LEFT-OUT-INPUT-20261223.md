# The initial value of an input left out: replacements for the site (texts, 23 December 2026)

The author, 23 December: «Да, вычисляется в кадре при вызове». Ruling of `opus`: read or not. PREPARED, NOT APPLIED: `opus` reads and publishes.
Each old text occurs exactly once in its file (checked by script on the commit in `BASE`). Searched: all English and Russian `html/**/*.md`; the catalogue
(`html/operators`, `html/reading`), `examples`, `patterns`, `introduction` and the grammar say nothing of it. A phrase search, not a full reading.

## Replacements

### Semantics 5.4.1, a signature or a modifier reads declarations: no call, so nothing is computed

`html/LMX_semantics.en.md:355`

```text
- Each declaration keeps its parent, and initial values are computed only when needed.
+ Each declaration keeps its parent, and reading it computes no initial value.
```

`html/LMX_semantics.ru.md:355`

```text
- Каждое объявление сохраняет своего родителя, а вычисление начального значения откладывается до того момента, когда оно понадобится.
+ Каждое объявление сохраняет своего родителя, а его чтение не вычисляет начального значения.
```

### Semantics 11.3, an Array input: «unused» meant «replaced»

`html/LMX_semantics.en.md:1847`

```text
- A supplied actual replaces its own default; an unused default is not evaluated.
+ A supplied actual replaces its own default, which is then not evaluated.
```

`html/LMX_semantics.ru.md:1847`

```text
- Поданный аргумент заменяет собственный default; неиспользуемый default не вычисляется.
+ Поданный аргумент заменяет собственный default, и тот не вычисляется.
```

### Semantics 15.2.1

`html/LMX_semantics.en.md:2679`

```text
- An omission preserves an existing value, a deferred default or a binding to active lexical DATA.
+ An omission preserves an existing value, a default or a binding to active lexical DATA.
```

`html/LMX_semantics.ru.md:2680`

```text
- При пропуске остаётся собственное значение, отложенный инициализатор или связь с активным DATA.
+ При пропуске остаётся собственное значение, инициализатор или связь с активным DATA.
```

### Semantics 15.2.1, no call of F yet

`html/LMX_semantics.en.md:2683`

```text
- or preparing an unused branch does not run deferred defaults.
+ or preparing an unused branch does not run defaults.
```

`html/LMX_semantics.ru.md:2684`

```text
- и подготовка неиспользованной ветви не выполняют отложенные значения по умолчанию.
+ и подготовка неиспользованной ветви не вычисляют значений по умолчанию.
```

### Semantics 15.2.2, `partial`

`html/LMX_semantics.en.md:2700`

```text
- later calls remain independent, with residual defaults deferred. |
+ later calls remain independent, and each computes the residual defaults it leaves out. |
```

`html/LMX_semantics.ru.md:2701`

```text
- последующие вызовы независимы, остаточные значения по умолчанию отложены. |
+ последующие вызовы независимы, и каждый вычисляет остаточные значения по умолчанию, которые не передал. |
```

### Semantics 15.2.3

`html/LMX_semantics.en.md:2725`

```text
- Deferred defaults stay deferred under the adapter rules.
+ Defaults are computed at the call of the target.
```

`html/LMX_semantics.ru.md:2726`

```text
- Значения по умолчанию остаются отложенными по правилам adapters.
+ Значения по умолчанию вычисляются при вызове цели.
```

### Semantics 15.2.5, the row «A default records an event»

`html/LMX_semantics.en.md:2746`

```text
- Construction, reflection, satisfies, and an unread branch do not start it. A real read uses the ordinary count/order; explicit actual suppresses it.
+ Construction, reflection and satisfies do not start it. A call that leaves the input out starts it once, read or not; explicit actual suppresses it.
```

`html/LMX_semantics.ru.md:2747`

```text
- Построение, отражение, satisfies и непрочитанная ветвь не запускают его. Реальное чтение сохраняет обычное число и порядок вычислений; явный аргумент подавляет его.
+ Построение, отражение и satisfies не запускают его. Вызов, не передавший вход, запускает его один раз, даже если вход не читается; явный аргумент подавляет его.
```

### Semantics 15.2.5, the row «`guard` reads only the first of two inputs»

`html/LMX_semantics.en.md:2753`

```text
- The unused second default is not forced by wrapper machinery.
+ The second default is computed at the call of the target, not by the wrapper.
```

`html/LMX_semantics.ru.md:2754`

```text
- Общий механизм обёртки не вычисляет неиспользуемое второе значение по умолчанию.
+ Второе значение по умолчанию вычисляется при вызове цели, а не обёрткой.
```

### Semantics 15.3.4

`html/LMX_semantics.en.md:2845`

```text
- branches, deferred defaults and tests are processed as the executing operation requires them.
+ branches, defaults and tests are processed as the executing operation requires them.
```

`html/LMX_semantics.ru.md:2846`

```text
- ветви, отложенные значения по умолчанию и тесты обрабатываются по мере того, как их требует выполняемая операция.
+ ветви, значения по умолчанию и тесты обрабатываются по мере того, как их требует выполняемая операция.
```

### Semantics 17.2

`html/LMX_semantics.en.md:3431`

```text
- Initializers run on demand.
+ The initializer of an input runs at the call when neither the call nor an active frame gives the value.
```

`html/LMX_semantics.ru.md:3432`

```text
- Инициализаторы вычисляются по мере надобности.
+ Инициализатор входа вычисляется при вызове, если значения не дали ни вызов, ни активный кадр.
```

### Semantics 17.3.8, the row on computed defaults

`html/LMX_semantics.en.md:3662`

```text
- | Unused computed default, or default replaced by an actual | It is not executed by an entry-wide pass. |
+ | Computed default of an input that the call left out | It runs in the frame at the call, even if the input is not read. |
+ | Default replaced by an actual | It does not run. |
```

`html/LMX_semantics.ru.md:3663`

```text
- | Вычисляемое значение по умолчанию не используется или заменено аргументом | Общий проход при входе его не исполняет. |
+ | Вызов не передал вход с вычисляемым значением по умолчанию | Оно вычисляется в кадре при вызове, даже если вход не читается. |
+ | Значение по умолчанию заменено аргументом | Оно не вычисляется. |
```

### Semantics 17.3.11, first paragraph: only the clause on initializers; the order of CODE and `mark()` stay as he wrote them

`html/LMX_semantics.en.md:3735`

```text
- It has no separate pass that executes every initializer or gathers future CODE locals.
+ It computes the initial values of the inputs left out, and gathers no future CODE locals.
```

`html/LMX_semantics.ru.md:3736`

```text
- Отдельного прохода, исполняющего все инициализаторы или собирающего будущие локальные переменные CODE, нет.
+ Тогда же вычисляются начальные значения непереданных входов, а будущие локальные переменные CODE не собираются.
```

### Semantics 17.3.11, second paragraph

`html/LMX_semantics.en.md:3737`

```text
- An unused computed input does not execute. When an own computed place is first demanded by a bare name—or by `@x`—its written expression obtains the value for that logical place. Subsequent reads use its current value.
+ A computed input left out by the call obtains its value in the frame at the call, even if it is not read. Reads use its current value.
```

`html/LMX_semantics.ru.md:3738`

```text
- Неиспользованный вычисляемый вход не исполняется. Когда собственное вычисляемое место впервые востребовано простым именем или через `@x`, написанное выражение получает значение для этого логического места. Последующие чтения используют его текущее значение.
+ Вычисляемый вход, который вызов не передал, получает значение в кадре при вызове, даже если его не читают. Чтения используют его текущее значение.
```

### Semantics 17.3.11, `@x`

`html/LMX_semantics.en.md:3741`

```text
- Taking `@x` for computed input `x :int next()` obtains x's value and addresses its local int cell.
+ Taking `@x` for computed input `x :int next()` addresses its local int cell, which already holds the value.
```

`html/LMX_semantics.ru.md:3742`

```text
- Взятие `@x` для вычисляемого входа `x :int next()` получает значение x и адресует его локальную ячейку int.
+ Взятие `@x` для вычисляемого входа `x :int next()` адресует его локальную ячейку int, где значение уже есть.
```

### Semantics 17.3.11, `fptr`

`html/LMX_semantics.en.md:3743`

```text
- With `fptr :@ getFuncPtr()`, a reached `fptr("hello world")` first obtains the callable from `getFuncPtr()`, then invokes it.
+ With the input `fptr :@ getFuncPtr()` left out, the call obtains the callable from `getFuncPtr()`, and a reached `fptr("hello world")` invokes it.
```

`html/LMX_semantics.ru.md:3744`

```text
- При `fptr :@ getFuncPtr()` достигнутый `fptr("hello world")` сначала получает вызываемое значение от `getFuncPtr()`, затем вызывает его.
+ Если вход `fptr :@ getFuncPtr()` не передан, вызываемое значение от `getFuncPtr()` получают при вызове, а достигнутый `fptr("hello world")` вызывает его.
```

### Guide 3.1

`html/LMX_semantics_guide.en.md:246`

```text
- the call to `makeValue` waits until the initial value of `y` is needed. Supplying an explicit argument sets `y` directly, so there is no reason to call `makeValue`.
+ `makeValue` runs in the frame of the method at each call that leaves `y` out. Supplying an explicit argument sets `y` directly, so there is no reason to call `makeValue`.
```

`html/LMX_semantics_guide.ru.md:246`

```text
- вызов `makeValue` откладывается до момента, когда понадобится начальное значение `y`.
+ `makeValue` выполняется в кадре метода при каждом вызове, который не передал `y`.
```

### Guide 4.3

`html/LMX_semantics_guide.en.md:512`

```text
- A computed default that is not needed therefore remains unevaluated.
+ The computed default of a supplied input therefore remains unevaluated.
```

`html/LMX_semantics_guide.ru.md:512`

```text
- Поэтому вычисляемое значение по умолчанию, которое не понадобилось, не исполняется.
+ Поэтому вычисляемое значение по умолчанию у переданного входа не исполняется.
```

### Guide 4.6, `next()`

`html/LMX_semantics_guide.en.md:577`

```text
- For `x :int next()` in DATA, the call retains the initializer description until x is first needed. It then obtains the value and keeps it in that activation's place. Further reads use its current value.
+ For `x :int next()` in DATA, a call that leaves x out obtains the value in its frame and keeps it in that activation's place. Reads use its current value.
```

`html/LMX_semantics_guide.ru.md:577`

```text
- Для `x :int next()` в DATA вызов удерживает описание инициализатора до первого обращения, которому нужен x. Затем получает значение и сохраняет его в месте данной активации. Последующие чтения используют текущее значение.
+ Для `x :int next()` в DATA вызов, который не передал x, получает значение в своём кадре и сохраняет его в месте данной активации. Чтения используют текущее значение.
```

### Guide 4.6, `fptr`

`html/LMX_semantics_guide.en.md:579`

```text
- an explicit `fptr("hello world")` first obtains the pointer if needed and then calls its target.
+ the pointer is obtained at the call that leaves it out, and an explicit `fptr("hello world")` calls its target.
```

`html/LMX_semantics_guide.ru.md:579`

```text
- явное `fptr("hello world")` сначала при необходимости получает указатель, а затем вызывает его цель.
+ указатель получают при вызове, который его не передал, а явное `fptr("hello world")` вызывает его цель.
```

### Guide 4.6, `@x`

`html/LMX_semantics_guide.en.md:581`

```text
- `@x` instead obtains its value if needed and addresses its working cell.
+ `@x` instead addresses its working cell, which already holds the value.
```

`html/LMX_semantics_guide.ru.md:581`

```text
- `@x`, напротив, при необходимости получает её значение и адресует рабочую ячейку.
+ `@x`, напротив, адресует рабочую ячейку, где значение уже есть.
```

### Guide 5, own input

`html/LMX_semantics_guide.en.md:780`

```text
- A deferred initializer still counts as a source.
+ An initializer counts as a source.
```

`html/LMX_semantics_guide.ru.md:780`

```text
- Отложенный инициализатор тоже считается источником.
+ Инициализатор тоже считается источником.
```

### Semantics 7.2.1, the path of a single declaration (S 3.5, 13.1.1)

`html/LMX_semantics.en.md:887`

```text
- | `Model\(1)int\x` | Read 8 from `x` in the second occurrence of `int`. |
+ | `Model\(1)x` | Read 8 from the second occurrence of `x`. |
```

`html/LMX_semantics.ru.md:887`

```text
- | `Model\(1)int\x` | Прочитать 8 из поля `x` во втором вхождении `int`. |
+ | `Model\(1)x` | Прочитать 8 из второго вхождения `x`. |
```

### Guide 4.1, the path of a single declaration

`html/LMX_semantics_guide.en.md:461`

```text
- `Model\(0)int\x` reads 5, and `Model\(1)int\x` reads 8.
+ `Model\(0)x` reads 5, and `Model\(1)x` reads 8.
```

`html/LMX_semantics_guide.ru.md:461`

```text
- `Model\(0)int\x` читает 5, а `Model\(1)int\x` — 8.
+ `Model\(0)x` читает 5, а `Model\(1)x` — 8.
```

### Guide 4.6, the example `CodeGraph`: the path of a single declaration

`html/LMX_semantics_guide.en.md:598`

```text
- return: CodeGraph\run\(0)int\local
+ return: CodeGraph\run\(0)local
```

`html/LMX_semantics_guide.ru.md:598`

```text
- return: CodeGraph\run\(0)int\local
+ return: CodeGraph\run\(0)local
```

## Left as they are, and why

- S 3.5 (en:276), 7.4, 7.6.2: a description or a supplied actual; no left-out input.
- S 15.2.2 `once` and `trace` (en:2702, 2704), 15.2.5 `once` (en:2752), `trace` (en:2754), and en:2708: on a cache hit the target is not called; a passive sink
  computes nothing itself. Both stay true.
- S 17.3.2 (en:3522) «A computed initializer is an available source even before it runs»: the order of the sources, not the moment.
- S 17.3.11 (en:3735) the rest of the paragraph: «The first reached CODE instruction executes first» and `mark()` before `makeValue()`.
- S 6 and 6.2.3 (en:507, 641, 661): the arguments of an operation that does not need them, not a declared value.
- S 14.3 (en:957) sources of `import`, `copy`, `merge`.

## The three paths of a single declaration

Added by the ruling of `opus`: S:272 has no intermediate `int` field. In `CodeGraph` the cell `local := 9` is a Structure named `:=`, so `(0)local` is the declaration `local :int 5`.
This is by reading (`walk.lm2:1633`, `occurrence`; `tests/occurrences.lm2:17-22` has `S\(0)x` and `S\(1)x` of single declarations); no test has a declaration and an
assignment of one name in a CODE that a path reads.

## For the author, with these pairs

S 15.2.2 `guard` (en:2703, ru:2704): «A predicate may demand a value, run its default, and reject the call». The predicate runs before the target is called. If the
default runs there, the call of the target must not run it a second time, and no sentence says who hands the value over. I propose no words.
