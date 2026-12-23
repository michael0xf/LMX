# Номера строк, которые сдвинулись: цитаты `LMX_semantics` (второй проход)

Составил mac-finder, 23 декабря 2026, по поручению opus. Только список; файлов не менял. Каждый владелец файла исправляет свои ссылки по этому списку.

## Как собрано

- Деревья: `lmx-dev/kernel-3`, `dev/k3-actors/fable`, `tools/`. В `dev/k3-work/texts/forms` таких ссылок нет.
- Ссылки `html/LMX_semantics.{en,ru}.md:N` и голые `LMX_semantics.{en,ru}.md:N`. Голые могут означать `docs/spec/` — в колонке «книга» сказано, какой файл принят.
- Второй проход: если фраза не найдена, искал пятислова и четырёхслова подряд, в `html/` и в `docs/spec/` (поручение opus). Номер проверен по файлу, в котором найдена фраза.
- «Книга» — `html` (английская или русская) или `docs/spec` (английская). `docs/spec` — авторский текст или наш, по документу; в строке сказано, что именно.
- «Сейчас» — номер строки фразы в принятом файле. «stale» — номер ведёт не на фразу. «topic» — номер на той же теме, но фраза не совпала дословно; такие строки нужно проверить глазами.
- Якорь — slug заголовка раздела в принятом файле.

## Счёт

- Ссылок: 89.
- В `html/` фраза есть и её номер сейчас указан: 58.
- В `docs/spec/` (а не в `html/`): 10.
- Тема совпадает, фраза не найдена дословно (topic/stale/not found): 17.

## Таблица

| файл:строка | номер в ссылке | книга | сейчас | фраза (цитата из ссылки) | статус | якорь сейчас |
|---|---|---|---|---|---|---|
| `lmx-dev/kernel-3/tests/reader_check.lm2:7` | 199 | html en | 199 | A free numeric atom has its own name: the full spelling. | number matches: free numeric atom spelled | literals-and-field-names |
| `lmx-dev/kernel-3/tests/parser_random.lm2:2471` | 199 | html en | 199 | A free numeric atom has its own name … | number matches | literals-and-field-names |
| `lmx-dev/kernel-3/tests/l1_emit_expr.lm2:153` | 199 | html en | 199 | A free numeric atom has its own name … | number matches | literals-and-field-names |
| `lmx-dev/kernel-3/tests/memory.lm2:367` | 440 | docs/spec en | 442 | one shared string has one address | docs/spec 442 has the subject: identical spellings use one shared string with a stable address; html has no such line at 440 | name-representation-details |
| `lmx-dev/kernel-3/tests/refused_wrong_arity.lm2:1` | 2644 | html en | 2649 | A wrong arity is rejected before the target runs. | found, moved +5 | cross-cutting-method-guarantees |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:5` | 199 | html en | 199 | A free numeric atom has its own name … | number matches | literals-and-field-names |
| `lmx-dev/kernel-3/tests/pointer_other.lm2:2` | 1823 | html en | — | (not found) | not found: the "keeps its target's type" sentence is in neither book at 1823 | — |
| `lmx-dev/kernel-3/tests/pointer_other.lm2:2` | 1476 | html en | 1476 | Structures with those fields and compatible types fit the same Consumer. | number matches | accept-different-structures |
| `lmx-dev/kernel-3/tests/type_word_input.lm2:2` | 1129 | html en | 1129 | Suppose f declares inputs a, b, c … positional | number matches (positional actual) | resolve-the-target-then-supply-its-arguments |
| `lmx-dev/kernel-3/tests/refused_static_incompatible.lm2:1` | 1712 | html en | 1712 | A statically known incompatibility in a call's data is diagnosed when that call is compiled. | found, same line | throwing-and-handling |
| `lmx-dev/kernel-3/tests/numbers_pairs.lm2:3` | 181 | html en | — | (not found) | not found: "an automatically assigned type for each spelling" is not in html; html 181 is the builder-computes sentence (topic only) | — |
| `lmx-dev/kernel-3/tests/shape_local.lm2:2` | 1823 | html en | — | (not found) | not found (as pointer_other:2) | — |
| `lmx-dev/kernel-3/tests/refused_eq.lm2:1` | 517 | html en | 517 | The correspondence follows the operation's meaning … | found, same line | expression-grouping-and-demand |
| `lmx-dev/kernel-3/kernel/walk.lm2:3306` | 2118 | html en | 2123 | once another declaration appears at the same level | the paragraph Repeated declarations is at html 2123 (moved +5); docs 2118 is an anchor | following-a-path |
| `lmx-dev/kernel-3/kernel/walk.lm2:4792` | 2134 | docs/spec en | 2134 | A name alone after `context` is insufficient. | found in docs/spec (not html): the author's text is in docs/spec | when-the-callers-name-is-available |
| `lmx-dev/kernel-3/kernel/walk.lm2:5107` | 558 | html ru | 558 | Операция получает те значения, которые действительно требуются её контракту. | found, same line | каждое-нужное-значение-получается-один-раз |
| `lmx-dev/kernel-3/kernel/walk.lm2:5151` | 2134 | docs/spec en | 2134 | A name alone after context is insufficient. | bare name: the sentence is in docs/spec 2134 (html has no such line) | when-the-callers-name-is-available |
| `lmx-dev/kernel-3/kernel/walk.lm2:5564` | 1608 | html en | 3579 | (no active owner) | stale: html 1608 is the method table; subject "no active owner": see html 3579 | fallback-and-intermediate-calls |
| `lmx-dev/kernel-3/kernel/walk.lm2:8900` | 199 | html en | 199 | A free numeric atom has its own name … | number matches | literals-and-field-names |
| `lmx-dev/kernel-3/kernel/walk.lm2:8900` | 201 | html en | 201 | For a standalone number obtained by computation the canonical spelling … | number matches | literals-and-field-names |
| `lmx-dev/kernel-3/kernel/walk.lm2:9655` | 558 | html ru | 558 | Операция получает те значения, которые действительно требуются её контракту. | number matches the ru rule at 558 | каждое-нужное-значение-получается-один-раз |
| `lmx-dev/kernel-3/kernel/walk.lm2:10463` | 2169 | docs/spec en | 2169 | Without a source `uninit:T` remains. | found in docs/spec (not html); html has no such sentence | source-of-an-own-place’s-value |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:1498` | 513 | html en | 513 | When Expression is evaluated, the grouper removes single-element wrappers. | number matches, same sentence | expression-grouping-and-demand |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:1498` | 624 | html en | 624 | Single-element wrappers are removed until an atom or an empty or multi-field group is reached. | number matches, same sentence | expression-and-array-boundaries |
| `lmx-dev/kernel-3/kernel/records.lm2:214` | 1608 | docs/spec en | 1606 | Without an active owner … binding rules apply | bare name: subject binding rules apply, docs/spec 1606; html 3579 is the same subject | shared-header-and-per-call-places |
| `lmx-dev/kernel-3/kernel/reader.lm2:3305` | 199 | html en | 199 | A free numeric atom has its own name … | number matches | literals-and-field-names |
| `lmx-dev/kernel-3/kernel/translator.lm2:6` | 3769 | html en | 3775 | sys.compile(@S) row | stale: 3769 is not a sentence; the sys.compile row is now at 3775 | inspecting-and-preparing-a-graph |
| `dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md:401` | 2114 | html en | 1798 | of a directly named Structure itself | quote not found; nearest: For a directly named Structure, `@Struct` (line 1798) | addresses-links-and-pointers |
| `dev/k3-actors/fable/STEP-B-REVIEW-20261223.md:46` | 2845 | html en | 2850 | The result is an ordinary value: it can immediately be inspected, composed, edited and interpreted. | number matches the ordinary-value sentence, moved +5 | building-and-restoring-with-sysfromlmx |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:732` | 2862 | html en | 2867 | A child actor inherits its parent's conversion table. | moved +5 (the same sentence as ACTOR-MAP:39) | messages-threads-and-serial-turns |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:761` | 2422 | html en | 2427 | Merge copies the complete used graph, including required references … | found, moved +5 | deep-copying-with-one-map |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:833` | 2422 | html en | 2427 | Merge copies the complete used graph | found, moved +5 (same sentence) | deep-copying-with-one-map |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:840` | 2422 | html en | 2427 | Merge copies the complete used graph | found, moved +5 (same sentence) | deep-copying-with-one-map |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:861` | 221 | html en | 221 | The translator and interpreter run in separate L3 Threads … | found, same line | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:877` | 2428 | html en | 2427 | every maker copying (quote not found) | Merge section moved +5; the quoted sentence not found | deep-copying-with-one-map |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:920` | 865 | html en | 865 | (topic) | topic only (call preparation, root DATA); not verified | one-executable-structure-and-its-data |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:920` | 1167 | html en | 1167 | (topic) | topic only (initial value of a new place); not verified | argument-evaluation-and-defaults |
| `dev/k3-actors/fable/WHEN-THE-TEXT-IS-READ-20261223.md:16` | 54 | html en | 54 | The program consists of its complete LMX graph and compiled methods. | number matches, same sentence | one-program-graph |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:31` | 3399 | html en | 3421 | Each L3 Thread is independent in lexical context and memory. | found, moved +22 | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:35` | 221 | html en | 221 | The translator and interpreter run in separate L3 Threads … | found, same line | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:39` | 2846 | html en | 2867 | A child actor inherits its parent's conversion table. | found, moved +21 | messages-threads-and-serial-turns |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:43` | 56 | html en | 56 | The parser first identifies names, numbers, signs and groups. | found, same line | one-program-graph |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:211` | 2854 | html en | 2854 | Restoration preserves the value and its full type requirement. | number matches (restoration; the R21 subject) | building-and-restoring-with-sysfromlmx |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:402` | 2827 | html en | 2848 | … output use the same grammar rules. | found, moved +21 | building-and-restoring-with-sysfromlmx |
| `dev/k3-actors/fable/MIX-SUPERSTRUCTURE-20261220.md:17` | 3052 | html ru | 3055 | (section 15.12 Mix marks) | stale: 3052 is a message sentence; section 15.12 Mix is at ru 3055 (heading) | метки-mix-и-пересекающиеся-интервалы |
| `dev/k3-actors/fable/MIX-SUPERSTRUCTURE-20261220.md:81` | 2832 | html en | 2837 | Mix marks are placed at their defined source anchors. | found, moved +5 | saving-the-current-graph-with-systolmx |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:27` | 131 | docs/spec en | 131 | R0 holds a local pointer to its graph. | the sentence is in docs/spec 131 (R0 holds a local pointer); html 131 is blank | the-complete-graph-and-compiled-methods |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:54` | 450 | docs/spec en | 450 | (general entry; topic) | docs/spec 450 (generated C signature by actual calls); html 450 is a heading | name-representation-details |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:84` | 450 | html en | 324 | parent(C) | term parent(C): the sentence DATA = parent(C) is at 324; 450 is now a heading | data-and-code-at-a-call |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:86` | 1604 | docs/spec en | 1602 | no parent inputs | docs/spec 1602 has no parent inputs; html 1604 is a heading | shared-header-and-per-call-places |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:98` | 1608 | docs/spec en | 1606 | Without an active owner ordinary declaration sources and binding rules apply | found in docs/spec 1606 (not html); the html sentence of the same subject is at 3579 | shared-header-and-per-call-places |
| `dev/k3-actors/fable/P0-COLON-EXPECTED-20261222.md:116` | 223 | html en | 223 | (topic) | number only; quote ultimate target not found; html 223 is the user-Structure-as-type sentence (topic) | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/GRAPH-COMMANDS-TOOL-20261220.md:113` | 2832 | html en | — | (not found) | not found: html 2832 is an anchor; the visited-addresses sentence is not in either book | — |
| `dev/k3-actors/fable/GRAPH-COMMANDS-TOOL-20261220.md:126` | 1552 | html en | 1552 | For each modifier the arena stores only marked addresses … | number matches, same sentence | const-immutable-independent |
| `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md:12` | 826 | html en | 826 | Numeric types and operations are selected through ordinary constructors, descriptions, and callable values. | number matches, same sentence | numeric-operations-and-contexts |
| `dev/k3-actors/fable/CURRENT-THREAD-20261220.md:30` | 3033 | html en | 3036 | One mail mechanism (heading) | section 15.11.3 One mail mechanism moved +3 (heading) | one-mail-mechanism |
| `dev/k3-actors/fable/CURRENT-THREAD-20261220.md:62` | 2948 | html en | 2953 | Delivery of an existing nonexecuting Message may transfer its storage … | found, moved +5 | transfer-and-construction |
| `dev/k3-actors/fable/CURRENT-THREAD-20261220.md:143` | 450 | html en | 324 | parent(C) | term parent(C): the sentence at 324; 450 is now a heading | data-and-code-at-a-call |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:19` | 1127 | html en | 1127 | Argument names are optional as long as arguments follow declaration order … | found, same line | resolve-the-target-then-supply-its-arguments |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:21` | 1131 | html en | 1131 | An unknown name, duplicate supply to one position or an extra argument is an error. | found, same line (second try: the sentence at the end of the line) | resolve-the-target-then-supply-its-arguments |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:22` | 1131 | html en | 1131 | An unknown name, duplicate supply to one position or an extra argument is an error. | found, same line (second try) | resolve-the-target-then-supply-its-arguments |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:125` | 1944 | html en | 1949 | the expressions are evaluated once in their original context | found, moved +5 | axis-requirements |
| `dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md:194` | 3767 | html en | 3772 | Check names and statically known requirements for the selected calls and the data affecting them. | found, moved +5 | inspecting-and-preparing-a-graph |
| `dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md:311` | 3033 | html en | 3036 | (number only) | number only: section 15.11.3 One mail mechanism is at 3036 (heading) | one-mail-mechanism |
| `dev/k3-actors/fable/BUILD-TOOL-20261218.md:17` | 3392 | html en | 3413 | Message; this does not create R0 launch arguments | moved +21 (same sentence as row 36) | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/BUILD-TOOL-20261218.md:110` | 54 | html en | 54 | The program consists of its complete LMX graph … | number matches, same sentence | one-program-graph |
| `dev/k3-actors/fable/OUTSIDE-OWNER-CALLS-20261218.md:12` | 3451 | html en | 3579 | Where no active owner supplies the place, the activation retains its own value … | found, moved +128 (the Lexical fallback paragraph) | fallback-and-intermediate-calls |
| `dev/k3-actors/fable/KERNEL-TRANSLATED-ONCE-20261223.md:154` | 3770 | html en | — | (site sentence, not identified) | not verified: html 3770 is a table header; the answer is one of the sys.* rows at 3772–3781 | — |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:35` | 2827 | html en | — | (program graph read from its own text) | stale: html 2827 is not this sentence; the row is about restoring a graph from its own text (near 2843–2848); not identified | — |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:36` | 3392 | html en | 3413 | If the supervising stub has values to deliver, it sends an ordinary Message … | found, moved +21 | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:50` | 221 | html en | 221 | Before a graph enters compilation, the descriptions referenced by its finished records … | found, same line | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:57` | 76 | html en | 76 | For a processor, the translation stages are L3 → L2 → L1 → C99 → L0. | found, same line | language-levels-and-execution |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:87` | 3753 | html en | 3774 | … returned as an ordinary Structure with l1 and errors | found, moved +21 | inspecting-and-preparing-a-graph |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:137` | 101 | html en | 101 | Runtime values are allocated in storage regions called arenas. | number matches: arenas sentence at 101 | values-and-type-descriptions |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:168` | 3790 | html en | 3811 | sys.native(@S) … | found, moved +21 | editing-a-graph-and-installing-machine-code |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:243` | 3392 | html en | 3413 | the stub sends an ordinary Message | moved +21 (same sentence as row 36) | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:260` | 3451 | html en | 3472 | In the absence of an active owner the usual value source rules apply | found, moved +21 | common-headers-and-call-owned-places |
| `dev/k3-actors/fable/LAZY-DECLARED-VALUE-20261223.md:28` | 2746 | html en | — | (not found) | not found in either book (the names-another-input sentence) | — |
| `dev/k3-actors/fable/GENERATIONS-20261219.md:121` | 3408 | html en | 3429 | The root's last evaluated expression supplies the file's exit value | found, moved +21 | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md:88` | 491 | html en | — | A call into C … the interpreter cannot make it in any graph | struck: the sentence is not in html or docs | — |
| `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md:88` | 1277 | html en | — | A call into C … the interpreter cannot make it in any graph | struck: not in html or docs | — |
| `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md:99` | 1436 | docs/spec en | 1436 | (not found) | docs 1436 is a code line; the "a list by name" sentence not found | group-positional-assignment |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:35` | 221 | html en | 221 | Before a graph enters compilation, the descriptions referenced by its finished records … | found, same line | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:40` | 2777 | html en | 2782 | An `import` record may be stored in DATA … | moved +5, the import sentence; quote not found as written | exposing-constant-declarations-with-import |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:69` | 2061 | html en | 2066 | Constructors such as []T, [N]T, @T and -> form complete type descriptions. | found, moved +5 | inspecting-a-type |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:80` | 2836 | html en | — | Terminal primitive declarations are reconstructed from type, value, and name. | not found in either book; nearest html 2837 | — |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:84` | 2834 | html en | — | The graph holds interned name bytes … | not found; nearest html 2839 (names written) | — |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:107` | 2777 | html en | 2782 | acts only when reached by the … | moved +5 (same as row 40) | exposing-constant-declarations-with-import |
| `tools/lmx_dev/acceptance_cases.tsv:111` | 517 | html en | 517 | a == is not an LMX operation: the Reader refuses it. | found, same line | expression-grouping-and-demand |
