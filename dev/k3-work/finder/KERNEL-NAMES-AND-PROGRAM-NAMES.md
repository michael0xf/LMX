# Имена ядра на корне программы и имена программ: счёт, места, слова

Запрос fable_pc (страница для Opus). Только чтение; ничего не менял и не запускал. Дословные строки с `файл:строка`; наше — отмечено «наше»; слова автора — отдельно. Счёт имён — по `lmx-dev/kernel-3/kernel/*.lm2`.

Четыре ответа — в конце, в разделе «Четыре строки».

## A. Имена ядра на корне

Счёт: **96** Structure с заглавной буквы стоят на верхнем уровне под `immutable:` в `lmx-dev/kernel-3/kernel/*.lm2` (отступ 4 пробела, строка вида `    Имя:`). Ещё **4** строчных корневых имени: `prototype` (atomic_doors.lm2), `layout` (layout.lm2), `sys` (sys.lm2), `tls` (thread_tls.lm2). Всего 100. Второй счёт (все строки `^    [A-Z]\w*:$` без привязки к `immutable:`) тоже даёт 96: они совпадают.

Команда счёта: скрипт в scratchpad (awk по `immutable:` и отступу 4; перепроверен grep-ом). Таблица ниже — имя → файл; «общее слово» — моя отметка: слово, которое программа могла бы написать сама (списком ниже).

| имя | файл | общее слово |
|---|---|---|
| `AddressTable` | `lmx-dev/kernel-3/kernel/address_table.lm2` |  |
| `Admission` | `lmx-dev/kernel-3/kernel/admission.lm2` | да |
| `Arena` | `lmx-dev/kernel-3/kernel/arena.lm2` | да |
| `ArrayCommit` | `lmx-dev/kernel-3/kernel/array_commit.lm2` |  |
| `ArraySnapshot` | `lmx-dev/kernel-3/kernel/array_snapshot.lm2` |  |
| `Arrays` | `lmx-dev/kernel-3/kernel/arrays.lm2` | да |
| `Builder` | `lmx-dev/kernel-3/kernel/builder.lm2` | да |
| `Callback` | `lmx-dev/kernel-3/kernel/callback.lm2` | да |
| `Calls` | `lmx-dev/kernel-3/kernel/calls.lm2` | да |
| `CDoor` | `lmx-dev/kernel-3/kernel/cdoor.lm2` |  |
| `CDoorRecords` | `lmx-dev/kernel-3/kernel/cdoor_records.lm2` |  |
| `Checkpoint` | `lmx-dev/kernel-3/kernel/checkpoint.lm2` | да |
| `Child` | `lmx-dev/kernel-3/kernel/child.lm2` | да |
| `Clock` | `lmx-dev/kernel-3/kernel/clock.lm2` | да |
| `Collection` | `lmx-dev/kernel-3/kernel/collection.lm2` | да |
| `ConversionIndex` | `lmx-dev/kernel-3/kernel/conversion_index.lm2` |  |
| `ConversionTable` | `lmx-dev/kernel-3/kernel/conversion_table.lm2` |  |
| `Deliver` | `lmx-dev/kernel-3/kernel/deliver.lm2` | да |
| `Door` | `lmx-dev/kernel-3/kernel/door.lm2` | да |
| `ExecutionRoots` | `lmx-dev/kernel-3/kernel/execution_roots.lm2` |  |
| `Executor` | `lmx-dev/kernel-3/kernel/executor.lm2` | да |
| `ExecutorMail` | `lmx-dev/kernel-3/kernel/executor_mail.lm2` |  |
| `Fold` | `lmx-dev/kernel-3/kernel/fold.lm2` | да |
| `FrameTypes` | `lmx-dev/kernel-3/kernel/frame_types.lm2` |  |
| `Graph` | `lmx-dev/kernel-3/kernel/graph.lm2` | да |
| `GraphPut` | `lmx-dev/kernel-3/kernel/graph_put.lm2` |  |
| `GraphTool` | `lmx-dev/kernel-3/kernel/graph_tool.lm2` |  |
| `GraphTransfer` | `lmx-dev/kernel-3/kernel/graph_transfer.lm2` |  |
| `GraphWalk` | `lmx-dev/kernel-3/kernel/graph_walk.lm2` |  |
| `Interpreter` | `lmx-dev/kernel-3/kernel/interpreter.lm2` | да |
| `L1CName` | `lmx-dev/kernel-3/kernel/l1_cname.lm2` |  |
| `L1EmitDecl` | `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` |  |
| `L1EmitExpr` | `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` |  |
| `L1EmitFn` | `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` |  |
| `L1EmitHeader` | `lmx-dev/kernel-3/kernel/l1_emit_header.lm2` |  |
| `L1EmitStmt` | `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2` |  |
| `L1Graph` | `lmx-dev/kernel-3/kernel/l1_graph.lm2` |  |
| `L1Headers` | `lmx-dev/kernel-3/kernel/l1_headers.lm2` |  |
| `L1Path` | `lmx-dev/kernel-3/kernel/l1_path.lm2` |  |
| `L1Platform` | `lmx-dev/kernel-3/kernel/l1_platform.lm2` |  |
| `L1Receivers` | `lmx-dev/kernel-3/kernel/l1_receivers.lm2` |  |
| `L1State` | `lmx-dev/kernel-3/kernel/l1_state.lm2` |  |
| `L1Text` | `lmx-dev/kernel-3/kernel/l1_text.lm2` |  |
| `L1Unit` | `lmx-dev/kernel-3/kernel/l1_unit.lm2` |  |
| `Literal` | `lmx-dev/kernel-3/kernel/literal.lm2` | да |
| `LowerOut` | `lmx-dev/kernel-3/kernel/lower_text.lm2` |  |
| `Manager` | `lmx-dev/kernel-3/kernel/manager.lm2` | да |
| `Memory` | `lmx-dev/kernel-3/kernel/memory.lm2` | да |
| `Message` | `lmx-dev/kernel-3/kernel/message.lm2` | да |
| `Modifiers` | `lmx-dev/kernel-3/kernel/modifiers.lm2` | да |
| `Names` | `lmx-dev/kernel-3/kernel/names.lm2` | да |
| `Numbers` | `lmx-dev/kernel-3/kernel/numbers.lm2` | да |
| `Operand` | `lmx-dev/kernel-3/kernel/operand.lm2` | да |
| `Operations` | `lmx-dev/kernel-3/kernel/operations.lm2` | да |
| `Orphan` | `lmx-dev/kernel-3/kernel/orphan.lm2` | да |
| `Ownership` | `lmx-dev/kernel-3/kernel/ownership.lm2` | да |
| `ParserService` | `lmx-dev/kernel-3/kernel/parser_service.lm2` |  |
| `Platform` | `lmx-dev/kernel-3/kernel/platform.lm2` | да |
| `Post` | `lmx-dev/kernel-3/kernel/post.lm2` | да |
| `Printer` | `lmx-dev/kernel-3/kernel/printer.lm2` | да |
| `ProcessDeadline` | `lmx-dev/kernel-3/kernel/process_deadline.lm2` |  |
| `Reader` | `lmx-dev/kernel-3/kernel/reader.lm2` | да |
| `Recipe` | `lmx-dev/kernel-3/kernel/recipe.lm2` | да |
| `RecordWords` | `lmx-dev/kernel-3/kernel/record_words.lm2` |  |
| `Records` | `lmx-dev/kernel-3/kernel/records.lm2` | да |
| `Reparent` | `lmx-dev/kernel-3/kernel/reparent.lm2` | да |
| `Retention` | `lmx-dev/kernel-3/kernel/retention.lm2` | да |
| `RunningLane` | `lmx-dev/kernel-3/kernel/running_lane.lm2` |  |
| `RunningWork` | `lmx-dev/kernel-3/kernel/running_work.lm2` |  |
| `RuntimeRecords` | `lmx-dev/kernel-3/kernel/runtime_records.lm2` |  |
| `Scan` | `lmx-dev/kernel-3/kernel/scan.lm2` | да |
| `Schedule` | `lmx-dev/kernel-3/kernel/schedule.lm2` | да |
| `Service` | `lmx-dev/kernel-3/kernel/service.lm2` | да |
| `Settle` | `lmx-dev/kernel-3/kernel/settle.lm2` | да |
| `Document` | `lmx-dev/kernel-3/kernel/source_document.lm2` | да |
| `Splice` | `lmx-dev/kernel-3/kernel/splice.lm2` | да |
| `SquareParts` | `lmx-dev/kernel-3/kernel/square_parts.lm2` |  |
| `Static` | `lmx-dev/kernel-3/kernel/static.lm2` | да |
| `Stub` | `lmx-dev/kernel-3/kernel/stub.lm2` | да |
| `SyntaxGraph` | `lmx-dev/kernel-3/kernel/syntax_graph.lm2` |  |
| `Tables` | `lmx-dev/kernel-3/kernel/tables.lm2` | да |
| `Target` | `lmx-dev/kernel-3/kernel/target.lm2` | да |
| `Text` | `lmx-dev/kernel-3/kernel/text.lm2` | да |
| `Thread` | `lmx-dev/kernel-3/kernel/thread.lm2` | да |
| `ThreadMail` | `lmx-dev/kernel-3/kernel/thread_mail.lm2` |  |
| `Tool` | `lmx-dev/kernel-3/kernel/tool.lm2` | да |
| `Translator` | `lmx-dev/kernel-3/kernel/translator.lm2` | да |
| `Turn` | `lmx-dev/kernel-3/kernel/turn.lm2` | да |
| `Types` | `lmx-dev/kernel-3/kernel/types.lm2` | да |
| `Unit` | `lmx-dev/kernel-3/kernel/unit.lm2` | да |
| `UnitCheck` | `lmx-dev/kernel-3/kernel/unit_check.lm2` |  |
| `UnitDeclarations` | `lmx-dev/kernel-3/kernel/unit_declarations.lm2` |  |
| `UnitText` | `lmx-dev/kernel-3/kernel/unit_text.lm2` |  |
| `Walk` | `lmx-dev/kernel-3/kernel/walk.lm2` | да |
| `WalkText` | `lmx-dev/kernel-3/kernel/walk_text.lm2` |  |
| `Writer` | `lmx-dev/kernel-3/kernel/writer.lm2` | да |
| `prototype` (строчное) | `lmx-dev/kernel-3/kernel/atomic_doors.lm2` | да |
| `layout` (строчное) | `lmx-dev/kernel-3/kernel/layout.lm2` | да |
| `sys` (строчное) | `lmx-dev/kernel-3/kernel/sys.lm2` | да |
| `tls` (строчное) | `lmx-dev/kernel-3/kernel/thread_tls.lm2` | да |

Общих слов (отмечено «да»): **54** из 96; из строчных — все четыре отмечены как реестры/служебные (`sys` — системный пакет книги, см. §C).

Слова, которые программа могла бы написать как имя своей Structure: `Service`, `Thread`, `Tables`, `Names`, `Text`, `Clock`, `Memory`, `Post`, `Message`, `Graph`, `Records`, `Types`, `Reader`, `Writer`, `Tool` и ещё около сорока из таблицы. Отметка — моя, по смыслу слова; книга такого списка не даёт.

## B. Кто достаёт их голым

«Голым» = путь, который начинается с имени из §A и не стоит после точки, `\`, `@` или `c.`/`py.` (скрипт `bare.py`, без строк-комментариев). Счёт по файлам.

| папка | файлов | достают голым | не достают | с `import: @layout` | с `include: "<stddef.h>"` первой строкой |
|---|---|---|---|---|---|
| `lmx-dev/kernel-3/tests` | 505 | 192 | 313 | 448 (из них голым 182) | 219 |
| `dev/k3-work/examples/programs` | 114 | 83 | 31 | 113 | 114 |
| `tools/lmx_dev/acceptance_cases.tsv`, вне двух папок | 0 (все 483 путя .lm2 лежат в `lmx-dev/kernel-3/tests`) | — | — | — | — |
| библиотека чисел (`dev/k3-work/mac-numbers/lmx-dev/libraries/numbers`) | 7 | 0 | 7 | 3 | — |

Замечание: `lmx-dev/libraries` на `main` **не существует**; библиотека чисел лежит в `dev/k3-work/mac-numbers/lmx-dev/libraries/numbers` (7 файлов `.lm2`/`.lmx`).

Чаще всего голыми в тестах: `Platform` (158 файлов), `Memory` (95), `Types` (73), `Arena` (62), `Thread` (60), `Message` (59), `Graph` (55), `Records` (46), `Ownership` (45), `Names` (44). В примерах: `Platform` (83), `Memory` (10), `Tool` (1).

Отличие теста от программы по голове: в примерах первая строка всегда `include: "<stddef.h>"`, потом комментарий `# eNNN: example NNN (LMX_semantics.en.md:…)` (пример: `dev/k3-work/examples/programs/e115.lm2:1–3`). В тестах первая строка — `include: "<stddef.h>"` в 219 из 505; остальные начинаются с комментария или со структуры (пример: `lmx-dev/kernel-3/tests/arrays.lm2`).

### Объявления корневых имён в программах (тесты и примеры)

В `lmx-dev/kernel-3/tests` объявлений Structure с именем из §A **нет** (0). В `dev/k3-work/examples/programs` четыре:

```text
    8          width :int 2
    9  
   10  Other:
   11      Tool:
   12          value :int 3
---
    4  Library:
    5      x :int 10
    6      Reader:
    7          return: int
---
    3  # g032: example 32 (LMX_grammar.en.md:601)
    4  Root:
    5      Child:
    6          Leaf:
---
    8          width :int 2
    9  
   10  Other:
   11      Tool:
   12          value :int 3
```

Их исход в прогоне книг на `d91c2a732` (`dev/k3-work/texts/books/run-d91c2a732.txt`, строки 51, 57, 74, 101): `e115` — `REFUSED 15: a form is not written yet: name limit in Use\get`; `e121` — `REFUSED 15: a form is not written yet: context_chain x in Library\Reader\fromCaller`; `g032` — `VALUE`; `p_e115_alone` — `VALUE`. В приёмке (`tools/lmx_dev/acceptance_cases.tsv`) таких кейсов нет.

Программа с объявлением `Service` **одна** найдена вне ядра: `dev/k3-work/haiku/fable_three/post_block.lm2` (строка с `Service:` — проверено поиском по `dev/k3-work` и `lmx-dev/kernel-3`; остальные совпадения — копии `kernel/service.lm2` ядра и старых деревьев). Тест на отказ этой программы в приёмке не найден; шесть строк и исход по чтению не проверял.

## C. Книга

### C1. Пакеты ядра и точка

```text
 1083  `S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition.
 1084  
 1085  The entire path is attached. Leading `\` selects lexical scope, as in `\state`. Standalone `\` denotes that scope and `@\` takes its address. So `a \ b` is three values, the middle one being the scope, and `a\ b` is an error.
 1086  
 1087  Every kernel package separates its first field with one dot and later steps with `\`: `math.cephes\sqrt`, `sys.c\layout`, `crypto.monocypher\crypto_aead_lock`. Import a package with `import: math.*`. Use `math.*`, `sys.*`, and likewise for other packages without a continuation.
 1088  
 1089  An ordinary user Structure with the same name retains its own paths, such as `net\layers`.
 1090  
 1091  One dot between an initial identifier and its first member is accepted for any identifier root: `library.member`, `library.member\child`, `import: library.*`. The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists and what it denotes.
```

```text
 1089  An ordinary user Structure with the same name retains its own paths, such as `net\layers`.
 1090  
 1091  One dot between an initial identifier and its first member is accepted for any identifier root: `library.member`, `library.member\child`, `import: library.*`. The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists and what it denotes.
 1092  
 1093  `include` inserts the named file into the current source. When that file declares a kernel package, the name is a Structure of this text and its fields stay structural: `include: "../math.lm2"` is followed by `math\transform\pffft\pffft_transform_t`. The same holds for every kernel package. Documentation and examples that do not include the package source write the first step with a dot, as in `math.sdl\case\double\x\sqrt`.
```

```text
 1091  One dot between an initial identifier and its first member is accepted for any identifier root: `library.member`, `library.member\child`, `import: library.*`. The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists and what it denotes.
 1092  
 1093  `include` inserts the named file into the current source. When that file declares a kernel package, the name is a Structure of this text and its fields stay structural: `include: "../math.lm2"` is followed by `math\transform\pffft\pffft_transform_t`. The same holds for every kernel package. Documentation and examples that do not include the package source write the first step with a dot, as in `math.sdl\case\double\x\sqrt`.
 1094  
 1095  A repeated name is selected by a zero-based occurrence: `S\(number)field`. The whole `(number)field` head is retained, with the number expression and name or call inside. Count all same-named fields of the owner before testing type or callability. `S\ (number)field` and `S\(number) field` violate adjacency.
```

```text
 1094  
 1095  A repeated name is selected by a zero-based occurrence: `S\(number)field`. The whole `(number)field` head is retained, with the number expression and name or call inside. Count all same-named fields of the owner before testing type or callability. `S\ (number)field` and `S\(number) field` violate adjacency.
 1096  
```

Замечание: «двух Structure одного имени на одном уровне» книга в этом абзаце **не говорит**: абзац о полях одного владельца (`S\(number)field`). Про одинаковые имена корня книга в найденных местах молчит.

### C2. `import:` в книге

```text
 2798      Tool:
 2799          value :int 3
 2800  
 2801  Use:
 2802      import: @Library @Other
 2803  ```
```

```text
 2807  Import keeps each declaration's identity, contents, and physical parent. An imported method therefore uses its original DATA and lexical context. Constant naming of a Structure does not make every field inside it immutable. For example, importing a `cycles` source can expose its constant `iterate` while leaving `iteration` and `body` as inputs of cycles; a qualified `cycles\iterate` call needs no import at all.
```

Форма `import: @layout` (как в тестах и примерах) в книге **не встречается** (grep по `html/*.md` и `docs/spec/LMX_grammar.en.md`: 0).

### C3. `sys.` и что программа видит без `import:`

```text
 3770  The system package is written `sys.*`, and its fields are `sys.check`, `sys.c\layout`, and so on. Package spelling, `import` and `include` are described with [path steps](LMX_grammar.en.md#field-paths-and-updates).
 3771  
 3772  `length` is globally available, and `parent` is ordinary structural navigation. In the following examples S names an available Structure; `@S` passes a reference to the whole object.
```

```text
 3771  
 3772  `length` is globally available, and `parent` is ordinary structural navigation. In the following examples S names an available Structure; `@S` passes a reference to the whole object.
```

```text
  588  A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form. The translator uses the registered descriptions. An `operatorPriority` field in DATA does not make a method an operator. User operations occupy the highest expression-precedence group; address, dereference, call and path attachment retain their structural rules.
```

Предложение, которое прямо говорит, что программа видит из ядра без `import:` или точки: **в книге нет**. Есть два близких: `length` «globally available», `parent` «ordinary structural navigation» (`LMX_semantics.en.md:3772`), и `sys.operators` как место записи пользовательских операций (`:588`). Слово «ядро» в связке с видимостью книга не использует.

## D. Слова автора

### D1. `AUTHOR-WORDS.md` (мой указатель)

- строка 88: «Голова `language.*` зарезервирована для прямых ворот в другие языки» — `LMX_blog/2026-12-06-kernel-redesign.md:77`.
- строка 214: «Путь через точку — только через двери `c.*` и `py.*`; `item.length` — не форма» — `LMX_blog/2026-12-06-kernel-redesign.md:65`.
- строка 153: «Новые операторы — в `sys\`; можно сколько угодно» — `LMX_blog/2026-12-07-operators-in-sys.md:11`.
- строка 225: «Ресиверы, которые делают только C-действие, — в блок `sys\c\include`» — `LMX_blog/2026-12-05-l2-abi-prelude-receivers.md:19`.

### D2. Блог, все даты (выбор по теме; цитаты дословно)

**16 декабря** (`LMX_blog/2026-12-16-dot-only-without-include.md`):

```text
    6  апдейст по правилам (уточнение, сейчас отправлю в доки сам): библиотеки ядра пишутся через точку только без непосредственного include исходников (правило очевидное), то есть если сверху include "math.lm2" то ежу понятно что структура тамошняя уже не "math.sqrt" а "math\sqrt"
```

```text
   14  да не в этом уточнение то. Причемздесь как пишется include. Это касается очевидного разделения: точка сигнализирует что нечто подключается, а непосредственный include очевидно вносит в namespace кастомную структуру к которой писать точку это костыль. Если вы в ядре напишите точку и не сделаете include _это должно работать и надо на это тест_
```

**6 декабря** (`LMX_blog/2026-12-06-kernel-redesign.md`):

```text
   65  > Нет, путь через c.* и py.* точно такой как в этих языках, парсер сейчас правильно выделяет это в атом
```

```text
   77  > все правильно, language.* зарезервировано для прямых ворот в другие языки
```

**7 декабря** (`LMX_blog/2026-12-07-operators-in-sys.md`):

```text
   11  > Вы можете добавлять любые операторы, кладите их в sys\ и хоть миллион сколько вам надо
```

```text
   19  > так как язык не просто пишется на себе а рантайм собирается из графа, в языке будут доступны все егооператоры
   20  > ядра и сборки тем или иным способом, поэтому одновременно с внесением операторов старайтесь их же и
```

**8 декабря** (`LMX_blog/2026-12-08-square-meaning-at-compile.md`, и `…-square-brackets-general-parser.md`):

```text
  118  "a.b — одно слово, а запрет точечных путей в коде проверяет компиляция." -- разумеется! Какой ещё "py.*" в парсере :))
```

```text
   20  Все просто разрешается -- да, ты прав _у нас один namespace_
```

**9 декабря** (`LMX_blog/2026-12-09-no-g-subparser-receivers.md`):

```text
   11  О `Clock\ulong` (дословно): «"Clock\ulong " -- что это такое? У нас так ресиверы не вызываются потому что граф хранит все как есть и "\\" уже означает то никаких ресиверов не подразумевается. "struct\for" -- не вызывает ресивер как и struct\[2]for» и «"sys\" это не пользовательская структура -- там можно. Если Clock -- тоже то это другой разговор, но дело в том что как раз в этих случаях мы просто как будто вызываем методы sys\operator: a b #так и с обычными структурами можно». Путь до метода и форма вызова — обычный структурный вызов; шаг `\` ресивера не вызывает; особое правило G для головы-TYPE («член») было лишним.
```

```text
   13  И уточнение (дословно): «точней сказать так: все эти библиотечные sys\ Clock\ ведут себя совершенно стандартно -- точно так же как польззовательские структуры. Ресиверы отличаются тем что прямо в кадре вызываются по своим правилам, а "sys\" тут уже не меняет никаких парвил»
```

**18 декабря** (`LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md`):

```text
   11  ЗАЧЕМ ВАМ ТАБЛИЦА ИМЕН В RUNTIME NATIVE????? ЧТО ВЫ БУДЕТЕ С НЕЙ ДЕЛАТЬ ЕСЛИ ОНА БУДЕТ У КАЖДОГО THREAD СВОЯ?  ТАБЛИЦА ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx,  А ЭТО ДЕЛАЮТ СИСТЕМНЫЕ УТИЛИТЫ КОТОРЫЕ САМИ В СВОИХ L3 THREAD (парсер, построитель графа, транслятор -- ЭТО ТАКИЕ ЖЕ L3 THREAD модули стандартные, вот они и хранят все имена всех арен address->name, если арена что-то очистила или перекомпилируется -- соответствующая служба об этом узнает из самой арены. НЕ ПЕШИТЕ СОСИСКУ ! ВЫ ДОЛЖНЫ УЖЕ ПОДСТРАИВАТЬСЯ ПОД MESSAGE философию! Вы делаете гигабайты какой-то хрени а лишний раз разделить на акторы там где это нужно -- стесняетесь  
```

```text
   21  Вы же тестировали почту и L3 Thread -- так делайте все по акторам. НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО!!!!!! ЯДРО САМО ПОДЕЛЕНО НА АКТОРЫ!!!!
```

**16 декабря, имена** (`LMX_blog/2026-12-16-names-restricted-only-where-compiled.md`):

```text
   10  И второе правило: не компилируемые (по дереву вызовов) структуры использут для наименования структур любые символы которые не запрещает грамматика, в переходах "////" эти символы не мешаются -- то есть правило применяйте не формально а именно конкретно -- если случай мешает компиляции то запрещен, компиляцию делать только по вызовам
```

**29 ноября** (`LMX_blog/2026-11-29-lexical-name-visibility.md`, наше сообщение, цитата автора):

```text
    9  > чистый граф позволяет непосредственные ссылки-атомы только по лексическому дереву назад и вверх. То есть этим не парсер занимается, а транслятор- интерпретатор. Но проверяет.
```

### D3. Удалённый журнал (отдельно)

По `git grep -n -E "import:|\\bsys\\\\|точк|namespace|пакет" 3324c44b8^ -- LMX_blog`: слово «namespace» в журнале 8–15 ноября означает служебные таблицы обходчика, не имена программы (`2026-11-08.md:43`, `2026-11-09.md:9`); `import:` как форма программы в журнале не найден. Слово «пакет» — о пакете задач, не о ядре.

## E. Как два корня становятся одним (чтение)

### E1. Сборка: ядро и программа в один граф (`tool.lm2`)

```text
  430              # THE SOURCES: every file of every component in the order of the recipe, joined into one text and read into the arena, so that
  431              # the Structures of every file are the fields of one root (one graph); then the program's own file, read ONCE, continues that root
  432              # (Builder\arena_root_bytes_count_refusal\continued: cell for cell as one text). The number of the root's cells between the two is
  433              # told in before_out@: they are the ones not the program file's (the first line of the C says it, kernel/splice.lm2). The index keeps
```

```text
  440                  # `components` is what the system of the product is made of, however many folders the kernel is laid out in, and it is read first, as one text; where the graph is there already,
```

```text
  659                  # 2. THE SOURCES, read into one graph. A recipe with `components` names every source, the kernel's among them, and the graph is read from them. A
  660                  # recipe without asks for a program with the kernel of this tool (dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md): the tool's own
```

### E2. Рецепт: `components:` и `program:` (`lmx-dev/kernel-3/recipe.lm2`)

```text
    2  # components: the folders of the sources inside the folder of the components, in their order. lmx-dev/kernel-3 has one
    3  # folder today, kernel; in src/ the line names the folders of src/kernel/ in the order of CORE 0.4:
    4  #   components: arena types records names parser graph expression binding translator l1 cdoor thread
```

```text
   11  recipe:
   12      components: kernel
   13      product: "lmx.c"
```

### E3. Место, где второй корень продолжает первый (`builder.lm2`)

```text
  123              # CONTINUE THIS ROOT WITH A TEXT: the graph at root, built already, takes the cells of the text behind its own, and the graph is the one that the two
  124              # texts give read as one, the text of root first (dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md). The Reader reads the text into the
  125              # same arena, so a spelling is the one the root's cells have; its cells move under root and the pass of the Builder goes over them, and over the cells
```

```text
  128              continued:
  129                  refusal@ := 0
  130                  settled_out@ := 0U
  131                  if: arena = 0 || root = 0 || Names\arena\own_spellings(arena) != 0
```

### E4. Одинаковое имя на одном уровне (`walk.lm2`)

```text
 2115                  # a name that a declaration holds is that place, whatever Structure above bears the same name
 2116                  wanted :@KernelLmx state\wanted
 2117                  found :@KernelLmx state\found
```

```text
 7055                  if: seen = 3
 7056                      return: Walk\state_rule_to_int\refuse(state "the name is declared more than once at this level; write (i)name")
 7057                  if: seen = 0
```

Что делается: тот же текст (`the name is declared more than once at this level; write (i)name`) — отказ, если имя объявлено дважды; никакого «выбора» корневого `Service` ядра здесь нет. Место, которое «взяло программный `Service` вместо ядерного», по чтению не найдено.

### E5. Имя C метода из пути (`l1_cname.lm2`)

```text
    1  # The C name of a method by its full path (P2-C-BODIES section 7n; section 7q for the calls of a method): l_ + the readable part of the
    2  # path + _ + the FNV-1a 64-bit hash of the whole path in 16 lowercase hexadecimal digits. The readable part is the first 40 bytes of
    3  # the path, and each byte that is not a letter, a digit or the underscore is written as _. One method has this one name wherever it
    4  # is named: its function, its prototype, and every call of it. The text is a new buffer, which the caller frees; 0 when memory is out.
```

```text
  125          name:
  126              if: buffer_start\begin() = 0 || word\add("l_") != 0 || readable\write(path path_count) != 0 || bytes\add("_" 1U) != 0 || hex16\write(fnv\hash(path path_count)) != 0
  127                  return: 0
  128              return: out
  129          ---
```

Вызывают: `l1_emit_fn.lm2:262, 270, 472`, `l1_receivers.lm2:235`, `unit.lm2:335, 702`.

### E6. Поиск имени в интерпретаторе и в записи

```text
 1788                      found :@@ Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena slot))
 1789                      if: found = 0
 1790                          return: Interpreter\state_rule_to_int\refuse(state "a write to what is no place of an activation is not interpreted yet")
```

```text
  255                  walk\name := Names\arena_slot\lookup(arena walk\slot)
  256                  walk\kind := Printer\arena_place\field(arena walk\slot)
  257                  walk\value := (cast: (@byte) inner)
```

`sys.toLmx` (`writer.lm2:255`) берёт имя из таблицы имён арены (`Names\arena_slot\lookup`); `sys.translate` по отдельности не проверял; интерпретатор — из `state_name_to_ref_ref\visible` (`interpreter.lm2:1771`). Что они делают с корневым именем, совпавшим с программным, по чтению я не выяснил.

## Четыре строки

1. Имён 100 на корне ядра: 96 заглавных и 4 строчных (`prototype`, `layout`, `sys`, `tls`). Общих слов среди 96 — 54 (список в §A, отметка моя).
2. Тесты: 192 из 505 достают имя ядра голым (182 из них с `import: @layout`), 313 не достают. Примеры: 83 из 114. Приёмка: 0 кейсов вне `kernel-3/tests`. Библиотека чисел: 0 из 7.
3. Предложения, которое прямо говорит, что программа видит из ядра без `import:` или точки, в книге **нет**; близко — `length` «globally available» (`html/LMX_semantics.en.md:3772`) и `sys.operators` (`:588`). В словах автора — `LMX_blog/2026-12-16-dot-only-without-include.md`: «точка сигнализирует что нечто подключается».
4. Место, где два корня становятся одним: `lmx-dev/kernel-3/kernel/builder.lm2:115–128` (`arena_root_bytes_count_refusal › continued`, «CONTINUE THIS ROOT WITH A TEXT»), с входом из `tool.lm2:645–672` (`read`, «one graph»).

Оговорки: счёт «голых» — эвристика по тексту (имя в начале пути, без комментариев); «общее слово» — моя отметка; условие «второго корневого имени» (шесть строк, отказ) по репозиторию не воспроизведено: программа `post_block.lm2` найдена, её исход не запускался.
