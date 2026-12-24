# Общие ссылки в тексте, который пишет `sys.toLmx` и читает `sys.fromLmx`

Запрос fable_pc (страница для Opus). Только чтение; код не менял, ничего не запускал. Дословные строки с `файл:строка`; наше отмечено отдельно от слов автора; факты, без выводов о том, что надо делать.

Четыре строки — в конце.

## A. Книга

### A1. Ссылка (`lmx`-link) и `@Struct`

```text
 1801  
 1802  A **link** is a mention of a Structure in the text: its name, the atom `Struct`. A link has no cell of its own. So `@Struct` is the address of the Structure itself.
 1803  
 1804  A variable of type `lmx` is a typed pointer, not a link: `ptr :lmx @Struct`. It has a place of its own: `@ptr` is the address of that place, and `@ptr@` is the value kept there, the address of `Struct`.
 1805  
```

```text
 1804  A variable of type `lmx` is a typed pointer, not a link: `ptr :lmx @Struct`. It has a place of its own: `@ptr` is the address of that place, and `@ptr@` is the value kept there, the address of `Struct`.
 1805  
 1806  The type `lmx` means a pointer to any Structure. It is written without `@` because `@` cannot say this: `@Point` points only to a `Point`, and a single `@` is a void pointer.
```

```text
 1808  In the `{type value}` record of such a variable, `type` refers to the `lmx` description and `value` holds the target address. Copying the value copies that address and keeps the target's parent; no second header of the target and no extra level of indirection appear. `x :lmx @S` is a checked initialization of the pointer, not a general cast from any address.
 1809  
```

```text
 1820  A bare visible name of a Structure is a link; obtaining it does not invoke the Structure. In DATA, `S: Other` retains the reference to `Other` with its original parent. A whole-object consumer can follow it according to its own contract. Named and anonymous groups are LMX Arrays. During evaluation, the grouper removes single-element Expression wrappers while retaining an empty or multi-field group as one occurrence. Adjacent expressions do not join, and the link's target and source graph stay unchanged. In every evaluated expression, a bare name of a declared Structure stands for the group of its contents, and a member that is again a bare name of a declared Structure is expanded in turn.
```

```text
  812  Links to Structures let an expression be assembled from blocks. Bare `Width`, `Height` and `Area` in this example are **links of type `lmx`**. During Expression evaluation, each link forms its own subgroup:
```

```text
  829  The graph retains the written Structures and the links between them. The grouping above describes runtime Expression evaluation. A bare block name supplies an `lmx` link; `@Area` would supply an ordinary pointer to the entire Structure. See [grouping semantics](LMX_semantics.en.md#expression-structural-grouping) and [`lmx` links](LMX_semantics.en.md#lmx-link) for details.
```

Наше (не слова автора): `html/LMX_grammar.en.md:829` — «The graph retains the written Structures and the links between them». Слово «link» здесь — упоминание структуры по имени; по книге `@Area` даёт «ordinary pointer to the entire Structure».

### A2. Указатель на Structure или метод, лежащий в поле

```text
 2824      selected :@PrioritySignature @(Priorities\lookup)
 2825  
```

```text
 2830  The three imported root names are `PrioritiesTemplate`, `PrioritySignature`, and `Priorities`. The mutable reference `selected` is not imported. The nested `name`, `return`, and `lookup` remain inside Priorities, whose DATA still belongs to `Priorities\lookup`.
```

```text
 3169  `copy(@Source)` uses an already prepared source without a text round trip. It creates receiving slots with the original stored target addresses and parents. `(copy(@Source))` can collect its fields when placement requires a group. The destination is no implicit model. Demanded computations run once; inspection and grammatical parsing do not execute them. Multi-source merge instead deep-copies the used graph with one map and copied lexical/DATA relationships.
```

### A3. Общие ссылки и циклы: 15.3.3 (`sys.toLmx`)

```text
 2840  
 2841  The text preserves enough information to reconstruct the graph: field order, empty positions, shared references, cycles, names, typed values, every written method, Expressions and their square-bracket contents, comments, and group boundaries. Mix marks are placed at their defined source anchors. With no Mix marks, printing the graph completes the output. Formatting spaces and line breaks may differ, but literal/comment contents and mark attachments keep their meaning. Blank lines appear only at intended complete document-root boundaries.
 2842  
```

```text
 2839  `sys.toLmx(@S)` receives a reference to the named Structure S and writes its current clean graph. For an [L3 Thread](#messages) it also saves that Thread arena's tables, including call tables and native descriptors. This works for any admitted L3 Thread; arbitrary Structure serialization does not silently attach external arena tables.
 2840  
```

```text
 2845  Serialization reflects the present graph. It preserves written `import`, `copy`, and `merge` even when their results have entered a namespace. Terminal primitive declarations are reconstructed from type, value, and name. Explicitly replaced source appears in its new form. Local activation values neither replace initializers nor become published fields merely because execution occurred. `sys.translate`, by comparison, produces L1 text for lowering and subsequent compilation.
```

### A4. `sys.fromLmx` и перемещение ссылок (15.3.4)

```text
 2858  Restoration preserves the value and its full type requirement. Constant descriptions are matched to the receiving process's shared descriptions; computed types retain their source Structure and the local description of their frame. References are relocated according to type category; process addresses are not persistent type IDs. Fixed Arrays retain their absence of capacity. Dynamic Arrays may restore capacity equal to length or a permitted larger reserve. Written extents remain, and missing dimensions are not guessed. Same-context attachment preserves existing references subject to their ownership and lifetime.
```

```text
 2852  `sys.fromLmx(text)` constructs a pure graph from LMX text. Ordinary source files, in-memory Message text and `toLmx` output use the same grammar rules.
```

### A5. `copy` (14.3.1), `merge` (14.3.3), общие ссылки и циклы

```text
 2372  Copy transfers the address held in each source slot. It neither transfers the source slot's own address nor creates another copy of the pointed value record. The new slot has its own identity; the field name is read from the shared value address. Copying the reference creates no separate name binding for the receiving slot. Replacing that slot affects only it; an admitted mutation of the shared target is visible through every reference to that target.
 2373  
```

```text
 2271  `copy` preserves target-record addresses, so new fields continue to reference existing objects. `merge` builds a deep copy using a shared map from each original object to its copy. Through that map, several references to one original object point to one copy, and cycles are preserved. These operations are explicit, not hidden stages of an ordinary call.
```

```text
 2431  Merge copies the complete used graph, including required references and lexical chains to a zero parent. One shared map covers all sources and fields, so one source target becomes one copied target and cycles remain cycles. Parent links and internal references use that same map. Required copied ancestors do not become extra visible result fields.
```

```text
 2458  Use copy when new slots should continue to address the existing records, including their sharing and cycles. Use merge when mutable records and their required lexical relationships should be duplicated together. In either case, distinguish replacing a container slot from changing a shared target reached through it. This distinction determines which aliases observe a write and which DATA a stored callable will use.
```

```text
 2366  | `merge` | Deep composition with stable model slots and appended fields. | One source-to-copy map preserves sharing, cycles, and copied parent relationships. |
```

Пример с общей целью (14.3.1, целиком в книге): `SharedValue`, `SharedPair` с `left :@ @SharedValue` и `right :@ @SharedValue`, `SharingProbe\run()` возвращает 2121. Текст примера ниже:

```text
 2388  ##### Example. Two references to one target after `copy`
 2389  
 2390  Both fields of `SharedPair` refer to `SharedValue`. Copying preserves that shared target:
 2391  
 2392  ```lmx
 2393  SharedValue:
 2394      value :int 7
 2395  
 2396  SharedPair:
 2397      left :@ @SharedValue
 2398      right :@ @SharedValue
 2399  
 2400  SharingProbe:
 2401      return: int
 2402      run:
 2403          copied :@ (copy(@SharedPair))
 2404          copied\left\value := 21
 2405          return: copied\right\value * 100 + SharedValue\value
 2406  ```
 2407  
```

### A6. `parent`, ссылка вверх, `independent`, `parent = 0`

```text
 1585  `independent` constructs a root with parent = 0, retaining its fields and internal links. It does not change an existing object's parent.
```

```text
 2235  `sys.changeParent(@Struct, @Parent)` receives references to two named Structures and writes only Struct's parent header. It changes neither parent's field storage and makes no copy. `sys.changeParent(@Struct, 0)` removes the parent link. A subsequent ordinary call of Struct takes its DATA from the resulting parent; existing frames do not change.
```

```text
 2446  `sys.changeParent(@Struct @Parent)` explicitly changes the existing target's parent, and all its aliases observe that change. `moveField` keeps its separate move contract. Copy leaves parents intact. Merge assigns parents to new copies through its map without modifying source parents.
```

```text
 2924  An **eternal branch** is a sealed branch qualified by both `independent` and `immutable`. Its root has `parent = 0`; its contents and protected bindings are immutable. Its owner retains every created occurrence until the entire owning arena is destroyed, even after ordinary references disappear. It may be declared inside an ordinary body. `const` is optional, and either qualifier alone is insufficient.
```

```text
 2932  The same ordinary Array mechanism works in any L3 Thread arena. Another Message's reference to a retained branch is an external terminal for its collector; ownership stays with the branch's owner. All references inside a published branch must themselves have sufficient lifetime. Qualification cannot make a reference to reclaimable storage eternal.
```

## B. Слова автора

### B1. `AUTHOR-WORDS.md` (мой указатель; дословно из строк)

- строка 42: «`lmx` — атом чистого графа, ссылка назад и вверх; тип `{lmx LMX_pointer}`; не указатель» (2026-12-01, `LMX_blog/2026-12-01-lmx-revision.md:62`); в той же строке — «Lmx это атом в чистом графе, он может ссылаться назад и вверх (обычная видимость)» (наш пересказ).
- строка 78: «Взятие адреса `@link` даёт адрес целевой Structure, а не ячейки ссылки» — `LMX_blog/2026-12-02-arrays-lmx-link.md:15`.
- строка 18: «lmx — указатель на какой-то LMX; обращаться с ним как с массивом» (2026-12-01, `LMX_blog/2026-12-01-lmx-revision.md:21, :71`).
- строка 90: «Граф упрощениями не меняется; компилятор граф не строит; `toLmx` теряет только форматирование; рабочих графов нет» — `toLmx`.
- строка 13: «toLmx <-->fromLmx позволяет собирать чистый граф» — `LMX_blog/2026-11-27-runtime-graph-api.md:5`.

### B2. `LMX_blog/2026-12-23-lmx-variable-is-a-pointer.md` (целиком)

```text
# Тип `lmx` — указатель на любую структуру; «link» — упоминание структуры по имени

23 декабря 2026 года.

Чат mac-opus спросил, что даёт `@link` для `link :lmx @S`: адрес `S` или адрес самой переменной, потому что книга отвечает по-разному ([строка 97](../html/LMX_semantics.en.md) и [§11.1](../html/LMX_semantics.en.md#lmx-link)). Автор, дословно:

```text
там наверное спутано понятие переменной lmx и понятие "link" как ссылки на структуру просто по ее имени. ptr :lmx @S это указатель просто. "link" в книге относилось к другому. Ты понял разницу сежду переменной-указателем и самой структурой?
```

Уточнения автора там же, дословно:

```text
@Struct это разумеется адрес Struct. "link" в книге должно было означать упоминание "Struct" как атома. Допишите уточннеие чтобы больше не путался никто
```

```text
Тип "lmx" переменная это вообще просто типизированный указатель и не link
```

На фразу книги «тип lmx — ссылка», отличный от обычного указателя:

```text
черт, ЧЕМ отличный от обычного указателя? Это ОБЫЧНЫЙ типизированный указатель. Просто как ты запишешь указатель именно на любую структуру? В языке не было такого типа и его ввели -- lmx
```

И последнее уточнение, дословно:

```text
обычный-необычный это все демагоггия. Там не написано "@" значит он не совсем обычный. Он означает указатель на любую структуру -- то что просто через "@" не записать (одиночный "@" это void указатель)
```

Итог: противоречия нет, речь о двух разных вещах. Тип `lmx` означает указатель на любую структуру. Через `@` этого не записать: `@Point` указывает только на `Point`, а одиночный `@` — void-указатель. `ptr :lmx @S` объявляет переменную-указатель, и `@ptr` даёт адрес самой переменной, как у любой переменной. «Link» — упоминание структуры по её имени, `S`; `@S` даёт указатель на саму структуру, а не указатель на указатель. О том же слова автора [2 декабря](2026-12-02-arrays-lmx-link.md): «в графе все упоминания структуры это и есть ссылки».
```

### B3. Записи 8, 18, 20, 21 декабря о `toLmx` и `fromLmx`

8 декабря (`LMX_blog/2026-12-08-fromlmx-and-compile.md`):
```text
    7  > Построитель чистого графа это "fromLmx" оператор и логично его уже вводить. А компиляция это что типа sys\compile
```

18 декабря (`LMX_blog/2026-12-18-parser-builds-material-builder-builds-the-clean-graph.md`): в записи о `toLmx` и `fromLmx` прямых слов нет; цитата о таблице адресов: «заведите одну единственную таблицу address->name в своем Thread и ВСЕ!» — это `LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md` (отдельная запись того же дня).

20 декабря (`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md`):
```text
    6  Смотри, копию графа вы не делаете, НО ЧЕМ ЯВЛЯЕТСЯ ГРАФ L3 THREAD ?   ОН ЖЕ ЛЕЖИТ В ПАМЯТИ?   Следовательно при создании кроссплатформенного генерируемого Си-отпечатка ядра вы имеете полное право написать методы которые печатают Си команды для создавния такого графа в памяти без парсинга LMX. Здесь кажется пригодится ваша старая разработка. Главное чтобы такой граф был единственным в соответствующем L3 Thread _и потом печатался toLmx для полной самосборки из fromLmx_, при дальнейших же запусках на новой платформе этот бинарник поднимается и строит командами себе тот самый граф _который в любой момент пишется toLmx и подменяется fromLmx_ -- то есть вам просто нужна тулза дополнительная а вы придумывали только что фиг знает что. Я ответил на твой вопрос или у тебя остались вопросы
```

20 декабря (`LMX_blog/2026-12-20-graph-is-built-before-native-code.md`):
```text
   30  Если делать все правильно то, в таком языке как в html introduction описан, у вас исчезает целый пласт работы. Не надо никакие настройки нигде хранить -- Live Graph сохраняетс toLmx и из него жевосстанавливается, там этот introduction не для красоты словца написан -- мы его реализуем _в точности как написано_
```

21 декабря (`LMX_blog/2026-12-21-imprint-carries-the-minimal-part.md`): о минимальной части графа в отпечатке; слов о ссылках и циклах в записи нет.

### B4. Удалённый журнал (отдельно; `git show 3324c44b8^:…`)

- `LMX_blog/2026-11-17.md`, раздел 9, строки 81–86 (слова автора): «Только граф должен быть идеально чисиым! Никаких скрытых данных, все данные в void * data, элементарно мэпятся toLmx, а length и parent логически выводятся из того что сформировал toLmx. ВСЁ! Ничего больше не должно быть!» — здесь `parent` выводится из того, что написал `toLmx`.
- `LMX_blog/2026-11-30-data-and-assignment.md:85` (текущий файл, наш текст с цитатой автора): «потому что такая запись нарушала бы печать чистого графа toLmx».
- `LMX_blog/2026-11-23.md` (удалённый журнал, строки 396–400, наш текст): «Программа это чистый граф из исходников в data структуры LMX, parent и length …» — слова автора в цитате; «ссылки на нативные реализации — обыкновенные ссылки LMX из дескрипторов в самом чистом графе».

«граф хранит все как есть» — в корпусе найдено в записи 9 декабря (`LMX_blog/2026-12-09-no-g-subparser-receivers.md`, цитата о `Clock\ulong`): «потому что граф хранит все как есть» — слова автора.

## C. Что делают писатель и читатель сегодня (чтение)

### C1. Обход графа писателя: `graph_walk.lm2` (писатель его спрашивает)

```text
   90              # the address among those met: met before, it keeps the number of its first meeting and walk\again says so; met the first time, it takes the next number and
   91              # walk\again is 0; 0 where memory is short
   92              met:
   93                  walk\again := 0
```

```text
  167                      if: GraphWalk\walk_address\met(walk cell) = 0
  168                          return: GraphWalk\step\short
  169                      if: walk\type != walk\structure
  170                          return: GraphWalk\step\leaf
  171                      if: GraphWalk\walk_count_structure\push(walk 16U cell) = 0
  172                          return: GraphWalk\step\short
  173                      return: GraphWalk\step\begin
  174                  return: GraphWalk\step\over
  175  
```

Что это значит по тексту: `walk_address\met` возвращает 1 и при первой встрече, и при повторной (строки 111–119: `walk\again := 1` … `return: 1`), то есть после `met` ветка «структура» (строки 170–172: `walk\type != walk\structure` → `leaf`, иначе `walk_count_structure\push` → `begin`) выполняется для любой встречи структуры. Флаг `walk\again` читается только внутри `met` (строки 93, 115) и в `writer.lm2` не читается (поиск `again` в `writer.lm2`: 0). Номер первой встречи (`walk\number`) в писатель не передаётся. Родитель ячейки (`parent`) для решения «своя или чужая» не читается.

### C2. Писатель: ветка «Frame, чей тип — структура»

```text
  264                  if: walk\kind != Printer\field\frame || walk\type != walk\structure || GraphWalk\walk_count_structure\push(walk 16U inner) = 0
  265                      state\page\failed := Writer\failure\kind
  266                      return
  267                  state\pending := cells
```

### C3. Писатель: значение указателя (не строка)

```text
  448              # a value of a scalar or pointer TYPE as a declaration writes it: a negative number with its minus, and a pointer
  449              # to the first character of an Array of its characters as the string
  450              scalar:
```

```text
  453                  if: type_fields\family = Types\arena_to_ref_lmx\pointer(arena)
  454                      pointed :@@ (cast: (@@) place)
  455                      array :@KernelLmx Printer\arena_type_address\string(arena type (cast: (@byte) pointed@))
  456                      if: array != 0
  457                          element :@KernelLmx (cast: (@KernelLmx) (type_fields\target)@)
  458                          Printer\state_units_count_element\string(state, (cast: (@byte) array\storage), length(array), element)
  459                          return
  460                      ---
  461                  if: type = Types\arena_to_ref_lmx\character(arena)
  462                      Printer\state_word\write(state "'")
  463                      Printer\state_code_mark_wide\character(state Printer\source_width\read(place 1U) '\'' 0)
```

Что это значит по тексту: для указателя, не являющегося строкой, `scalar` печатает число по ширине типа (строки 469–477: `Printer\source_width\read(place width)`, `Printer\state_number\base_ten`). Что именно попадает в текст для указателя на Structure в записи, по чтению не выяснено до конца (ветка `declared`, `printer.lm2:319–336`); нужен прогон. В ветке «объявление с типом указателя» печатается `@` и имя типа (`printer.lm2:292–300`).

### C4. Писатель: есть ли запись уже написанных Structure, есть ли защита от цикла

Таблицы «уже написано» в писателе нет: поиск `seen`, `visited`, `already` в `writer.lm2` (кроме комментариев) не дал записей. Обход `graph_walk.lm2` держит таблицу встреченных адресов (`walk\table`, `walk\met`, строки 66–108), но решения по ней не принимает (см. C1). Конец цикла писатель не проверяет: по тексту структура, встреченная второй раз, снова кладётся в стек (строка 171). Это чтение; прогона на цикле нет.

### C5. Читатель и построитель: формы, которые дают ячейку-указатель на Structure, существующую в том же графе

По тексту (`builder.lm2`, `printer`/`reader` не читались целиком):

```text
  196              # (LMX_semantics :179, :197): a declaration `name :@Model 0` whose Model is a Structure of this graph, found by the lexical levels of the declaration, becomes the record `{@Model 0}`, a null
  197              # pointer of that TYPE. Any other cell stays. 0, or 1 where memory is short
```

Формы, которые книга называет (см. A1–A2): `ptr :lmx @S`, `p :@Model @xs[1]`, `link :@ @Struct`, `selected :@PrioritySignature @(Priorities\lookup)`, `S: Other` (ссылка на `Other`). Тесты с этими формами: `lmx-dev/kernel-3/tests/array_of_structures.lm2:25` (`p :@Model @xs[1]`), `tests/callback.lm2:28` (`target :@Callback_Entry @(probe\inner)`), `tests/branch_copy.lm2:17` (`rows :@KernelLmx @(signs)`).

### C6. Копировщик `GraphTransfer`: общие ссылки и циклы

```text
    3  # THE COPY OF A GRAPH BETWEEN ARENAS (html/LMX_semantics :2422 «Merge copies the complete used graph, including required references and lexical chains to a zero parent. One
    4  # shared map covers all sources and fields … Required copied ancestors do not become extra visible result fields»): what is reached from a value is copied by one map, found
    5  # by address; a Structure met only as an ancestor is a link of the chain, holding of its cells what the copy holds already and nothing else. One method that carries a
    6  # native body brings its chain whole, since what a body reads of it is not seen.
```

```text
  161              exact:
  162                  fields :@TransferFields (cast: (@TransferFields) context\storage)
  163                  table :@AddressTableFields (cast: (@AddressTableFields) (fields\map)@)
  164                  at :int AddressTable\table_address\find(table (cast: (@) source))
  165                  if: at < 0
  166                      return: 0
  167                  places :@KernelLmx (cast: (@KernelLmx) (fields\places)@)
  168                  rows :@@ (cast: (@@) places\storage)
```

```text
   14              find:
   15                  if: arena = 0 || address = 0 || arena\root = 0
   16                      return: 0
   17                  if: Arena\arena_address\owns_address(arena address) != 0 || Arena\arena_address\owns_value(arena address) != 0
```

Карта — `AddressTable` с ключом «адрес источника» и строками `places` (строки 119–124, 160–171). Общая цель попадает в карту один раз; повторная встреча получает ту же копию (`context_source\find`, строка 170: `if: known != 0 … return: held\value`). Цикл закрывается тем же способом, потому что строка копии попадает в карту до обхода детей; это по тексту, не по прогону.

## D. Тесты: round-trip

Тесты, которые пишут граф через `sys.toLmx`/`Writer`/`fromLmx` и читают обратно (27 файлов; поиск `toLmx\|Writer\\\|fromLmx`): `builder_continue`, `catalogue_rows`, `fold_random`, `fold_random_gen`, `graph_copy_make`, `graph_copy_run`, `graph_dump`, `graph_tool`, `l1_graph`, `l1_two_routes`, `numbers_pairs`, `p0_right_tail`, `pair`, `parser_random`, `parser_service`, `parser_set`, `parser_stream`, `platforms_asked`, `printer`, `reader_probe`, `reference_text`, `service_text`, `sljit_int`, `translate_asked`, `walk_check`, `walk_random_gen`, `writer_marks`.

- Слова «cycle», «shared», «sharing», «parent(» и «upward» в этих 27 файлах: **0** (поиск по `tests/*.lm2`, кроме строк комментария — их тоже нет).
- `tests/pair.lm2:3–7` читает источники из `tests/pair-sources.txt`, `tests/pair-corpus.txt` и из файлов ядра, которые называет `LMX_KERNEL_TEST_MODULES`; какие из этих файлов содержат общие ссылки или циклы, не считал.
- Тест `graph_copy_run`/`graph_copy_make` (4 и 8 строк с указателями): `tools/lmx_dev/acceptance_cases.tsv:268` (строка `graph_copy_bytes` с `tests/graph_copy_make.lm2:21`). Общих ссылок в их тексте по поиску не найдено.
- Остальные round-trip тесты — указатели C в обвязке (`:@int`, `:@char`, `@(…)` на буферы), а не LMX-ссылки на Structure графа.

## Четыре строки

1. В книге есть такая форма: `ptr :lmx @S` (или `p :@Model @xs[1]`, `selected :@PrioritySignature @(Priorities\lookup)`) — ячейка-указатель на Structure, который записан в том же графе (`html/LMX_semantics.en.md:1800–1811`, §11.1; пример `Priorities` в `:2802–2835`). Что `toLmx` пишет для неё, книга в явном виде не сказала (см. 2).
2. Автор явно о записи указателя между Structure одного графа в `toLmx` **не говорит**. Есть: «The text preserves enough information to reconstruct the graph: … shared references, cycles …» (`html/LMX_semantics.en.md:2841`) и «References are relocated according to type category» (`:2858`); слова автора — «граф хранит все как есть» (`LMX_blog/2026-12-09-no-g-subparser-receivers.md`).
3. Писатель отличает «свою» Structure от «чужой» не по `parent`: по типу ячейки (Frame с типом структуры, `lmx-dev/kernel-3/kernel/writer.lm2:264`) и по обходу `graph_walk.lm2:170–172`; повторную встречу он печатает снова (флаг `walk\again` не читается).
4. Среди round-trip тестов по поиску нет графа с общей ссылкой, циклом или ссылкой вверх (0 совпадений по словам); `pair` читает файлы ядра, в которых такие формы могут встречаться, не проверено.

Оговорки: цитаты взяты из файлов на `main`; «что пишет `toLmx` для указателя» и «уходит ли писатель в цикл» не запускались; номера строк проверены поиском по тексту, на которое ссылаюсь.
