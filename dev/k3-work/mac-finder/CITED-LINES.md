# Номера строк, которые сдвинулись: цитаты `html/LMX_semantics`

Составил mac-finder, 23 декабря 2026, по поручению opus. Только список; файлов не менял. Каждый владелец файла исправляет свои ссылки по этому списку.

## Как собрано

- Деревья: `lmx-dev/kernel-3`, `dev/k3-actors/fable`, `dev/k3-work/texts/forms` (пусто: там нет таких ссылок), `tools/`.
- Ищу ссылки вида `html/LMX_semantics.{en,ru}.md:N` и `LMX_semantics.{en,ru}.md:N` (без префикса `docs/spec/`; голые имена без `html/` тоже включены, их файл надо проверить). Диапазоны `N-M` учтены по первому числу.
- Цитата — последний текст в «…», "…" или `…` перед ссылкой в той же строке. Если её нет — «number only».
- «Сейчас» — строка этой фразы в текущем `html/LMX_semantics.{en,ru}.md`, найденная поиском по тексту фразы (не +5). «not found» — фразы в книге нет в таком виде.
- Якорь — slug заголовка раздела (без номера). Для «number only» взят заголовок на старом номере в текущем файле: он может быть неверным, отмечено.

## Счёт

- Ссылок: 89.
- Фраза найдена (номер сейчас): 22.
- Фраза не найдена в книге: 9.
- «number only» (фразы нет): 60.
- Сдвиги у найденных фраз (без двух строк «термин», см. ниже): [5, 5, 5, 5, 21, 21, 21, 21, 21, 21, 21, 22] — 5 и 21–22 строки. Сдвиг 5 там, где сдвиг 21, — не один и тот же.
- Две строки «термин» (`GRAPH-POINTER-20261221.md:84`, `CURRENT-THREAD-20261220.md:143`): цитата `parent(C)` — не фраза; книга говорит о нём в строке 324, а 450 теперь заголовок. Это не сдвиг фразы.

## Таблица

| файл:строка | язык | номер в ссылке | цитата | сейчас | статус | якорь |
|---|---|---|---|---|---|---|
| `lmx-dev/kernel-3/tests/reader_check.lm2:7` | en | 199 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/tests/parser_random.lm2:2471` | en | 199 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/tests/l1_emit_expr.lm2:153` | en | 199 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/tests/memory.lm2:367` | en | 440 | «number only» | — | number only | computed-declaration-types (на старом номере) |
| `lmx-dev/kernel-3/tests/refused_wrong_arity.lm2:1` | en | 2644 | A wrong arity is rejected before the target runs. | 2649 | found | cross-cutting-method-guarantees |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:5` | en | 199 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/tests/pointer_other.lm2:2` | en | 1823 | «number only» | — | number only | a-link-and-a-pointer-of-type-lmx (на старом номере) |
| `lmx-dev/kernel-3/tests/pointer_other.lm2:2` | en | 1476 | «number only» | — | number only | accept-different-structures (на старом номере) |
| `lmx-dev/kernel-3/tests/type_word_input.lm2:2` | en | 1129 | «number only» | — | number only | resolve-the-target-then-supply-its-arguments (на старом номере) |
| `lmx-dev/kernel-3/tests/refused_static_incompatible.lm2:1` | en | 1712 | A statically known incompatibility in a call's data is diagnosed when that call is compiled. | 1712 | found | throwing-and-handling |
| `lmx-dev/kernel-3/tests/numbers_pairs.lm2:3` | en | 181 | «number only» | — | number only | finished-primitive-values-throughout-the-tree (на старом номере) |
| `lmx-dev/kernel-3/tests/shape_local.lm2:2` | en | 1823 | «number only» | — | number only | a-link-and-a-pointer-of-type-lmx (на старом номере) |
| `lmx-dev/kernel-3/tests/refused_eq.lm2:1` | en | 517 | The correspondence follows the operation's meaning: LMX `:=` matches C assignment `=`, and LMX `=` matches C equality `==`; `==` itself is not an LMX operation, | 517 | found | expression-grouping-and-demand |
| `lmx-dev/kernel-3/kernel/walk.lm2:3306` | en | 2118 | «number only» | — | number only | following-a-path (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:4792` | en | 2134 | A name alone after `context` is insufficient | — | not in the book as quoted | case-branches-and-implementation-selection (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:5107` | ru | 558 | Операция получает те значения, которые действительно требуются её контракту | 558 | found | каждое-нужное-значение-получается-один-раз |
| `lmx-dev/kernel-3/kernel/walk.lm2:5151` | en | 2134 | «number only» | — | number only | case-branches-and-implementation-selection (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:5564` | en | 1608 | «number only» | — | number only | branches-and-loops (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:8900` | en | 199 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:8900` | en | 201 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:9655` | ru | 558 | «number only» | — | number only | каждое-нужное-значение-получается-один-раз (на старом номере) |
| `lmx-dev/kernel-3/kernel/walk.lm2:10463` | en | 2169 | `uninit:T` remains | — | not in the book as quoted (uninit:T occurs at 3703 and 3732) | counting-named-occurrences (на старом номере) |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:1498` | en | 513 | «number only» | — | number only | expression-grouping-and-demand (на старом номере) |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:1498` | en | 624 | «number only» | — | number only | expression-and-array-boundaries (на старом номере) |
| `lmx-dev/kernel-3/kernel/records.lm2:214` | en | 1608 | «number only» | — | number only | branches-and-loops (на старом номере) |
| `lmx-dev/kernel-3/kernel/reader.lm2:3305` | en | 199 | «number only» | — | number only | literals-and-field-names (на старом номере) |
| `lmx-dev/kernel-3/kernel/translator.lm2:6` | en | 3769 | «number only» | — | number only | inspecting-and-preparing-a-graph (на старом номере) |
| `dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md:401` | en | 2114 | «number only» | — | number only | following-a-path (на старом номере) |
| `dev/k3-actors/fable/STEP-B-REVIEW-20261223.md:46` | en | 2845 | «number only» | — | number only | saving-the-current-graph-with-systolmx (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:732` | en | 2862 | «number only» | — | number only | messages-and-serial-execution (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:761` | en | 2422 | «number only» | — | number only | a-merges-model-and-result-order (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:833` | en | 2422 | «number only» | — | number only | a-merges-model-and-result-order (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:840` | en | 2422 | «number only» | — | number only | a-merges-model-and-result-order (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:861` | en | 221 | «number only» | — | number only | shared-type-descriptions-and-local-structures (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:877` | en | 2428 | «number only» | — | number only | deep-copying-with-one-map (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:920` | en | 865 | «number only» | — | number only | one-executable-structure-and-its-data (на старом номере) |
| `dev/k3-actors/fable/WALK-NOTES-20261222.md:920` | en | 1167 | «number only» | — | number only | argument-evaluation-and-defaults (на старом номере) |
| `dev/k3-actors/fable/WHEN-THE-TEXT-IS-READ-20261223.md:16` | en | 54 | «number only» | — | number only | one-program-graph (на старом номере) |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:31` | en | 3399 | Each L3 Thread is independent in lexical context and memory. […] Sharing a binary shares machine methods, while each Thread retains its own graph and state. | 3421 | found | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:35` | en | 221 | The translator and interpreter run in separate L3 Threads and use the process-wide type tables. | 221 | found | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:39` | en | 2846 | A child actor inherits its parent's conversion table. Other data and references—parent state, bootstrap settings, method Arrays, eternal branches and service re | 2867 | found | messages-threads-and-serial-turns |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:43` | en | 56 | The parser first identifies names, numbers, signs and groups. […] The parser does not evaluate expressions. The graph builder uses the parse result to construct | 56 | found | one-program-graph |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:211` | en | 2854 | «number only» | — | number only | building-and-restoring-with-sysfromlmx (на старом номере) |
| `dev/k3-actors/fable/ACTOR-MAP-20261218.md:402` | en | 2827 |  output use the same grammar rules." ( | 2848 | found | building-and-restoring-with-sysfromlmx |
| `dev/k3-actors/fable/MIX-SUPERSTRUCTURE-20261220.md:17` | ru | 3052 | «number only» | — | number only | как-читать-типичные-сценарии-обмена (на старом номере) |
| `dev/k3-actors/fable/MIX-SUPERSTRUCTURE-20261220.md:81` | en | 2832 | Mix marks are placed at their defined source anchors | 2837 | found | saving-the-current-graph-with-systolmx |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:27` | en | 131 | «number only» | — | number only | where-a-values-type-is-stored (на старом номере) |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:54` | en | 450 | «number only» | — | number only | structures-and-variables (на старом номере) |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:84` | en | 450 | (term parent(C): the sentence "DATA = parent(C)" stands at 324; cited 450 is now a heading) | 324 | found (term, not a quote) | data-and-code-at-a-call |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:86` | en | 1604 | «number only» | — | number only | branches-and-loops (на старом номере) |
| `dev/k3-actors/fable/GRAPH-POINTER-20261221.md:98` | en | 1608 | Without an active owner ordinary declaration sources and binding rules apply | — | not in the book as quoted | branches-and-loops (на старом номере) |
| `dev/k3-actors/fable/P0-COLON-EXPECTED-20261222.md:116` | en | 223 | «number only» | — | number only | shared-type-descriptions-and-local-structures (на старом номере) |
| `dev/k3-actors/fable/GRAPH-COMMANDS-TOOL-20261220.md:113` | en | 2832 | «number only» | — | number only | exposing-constant-declarations-with-import (на старом номере) |
| `dev/k3-actors/fable/GRAPH-COMMANDS-TOOL-20261220.md:126` | en | 1552 | «number only» | — | number only | const-immutable-independent (на старом номере) |
| `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md:12` | en | 826 | «number only» | — | number only | numeric-operations-and-contexts (на старом номере) |
| `dev/k3-actors/fable/CURRENT-THREAD-20261220.md:30` | en | 3033 | «number only» | — | number only | outcomes-and-timing (на старом номере) |
| `dev/k3-actors/fable/CURRENT-THREAD-20261220.md:62` | en | 2948 | «number only» | — | number only | delivery-ownership-transfer-and-mutation-order (на старом номере) |
| `dev/k3-actors/fable/CURRENT-THREAD-20261220.md:143` | en | 450 | (term parent(C): "DATA = parent(C)" at 324; cited 450 is now a heading) | 324 | found (term, not a quote) | data-and-code-at-a-call |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:19` | en | 1127 | Argument names are optional as long as arguments follow declaration order | 1127 | found | resolve-the-target-then-supply-its-arguments |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:21` | en | 1131 | duplicate supply to one position | — | not in the book (the sentence about duplicate supply is not found) | resolve-the-target-then-supply-its-arguments (на старом номере) |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:22` | en | 1131 | An unknown name, duplicate supply to one position or an extra argument is an error | — | not in the book | resolve-the-target-then-supply-its-arguments (на старом номере) |
| `dev/k3-actors/fable/SILENT-LOSSES-20261220.md:125` | en | 1944 | the expressions are evaluated once in their original context | 1949 | found | axis-requirements |
| `dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md:194` | en | 3767 | Check names and statically known requirements for the selected calls and the data affecting them. | 3772 | found | inspecting-and-preparing-a-graph |
| `dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md:311` | en | 3033 | «number only» | — | number only | outcomes-and-timing (на старом номере) |
| `dev/k3-actors/fable/BUILD-TOOL-20261218.md:17` | en | 3392 | «number only» | — | number only | native-implementations-and-returned-values (на старом номере) |
| `dev/k3-actors/fable/BUILD-TOOL-20261218.md:110` | en | 54 | «number only» | — | number only | one-program-graph (на старом номере) |
| `dev/k3-actors/fable/OUTSIDE-OWNER-CALLS-20261218.md:12` | en | 3451 | «number only» | — | number only | common-headers-and-call-owned-places (на старом номере) |
| `dev/k3-actors/fable/KERNEL-TRANSLATED-ONCE-20261223.md:154` | en | 3770 | «number only» | — | number only | inspecting-and-preparing-a-graph (на старом номере) |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:35` | en | 2827 | (quote is the CORE.md reference, not a sentence of the book) | — | number only | exposing-constant-declarations-with-import (на старом номере) |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:36` | en | 3392 | If the supervising stub has values to deliver, it sends an ordinary Message; this does not create R0 launch arguments. | 3413 | found | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:50` | en | 221 | Before a graph enters compilation, the descriptions referenced by its finished records must be available. | 221 | found | shared-type-descriptions-and-local-structures |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:57` | en | 76 | For a processor, the translation stages are L3 → L2 → L1 → C99 → L0. | 76 | found | language-levels-and-execution |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:87` | en | 3753 | returned as an ordinary Structure with l1 and errors | 3774 | found | inspecting-and-preparing-a-graph |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:137` | en | 101 | «number only» | — | number only | values-and-type-descriptions (на старом номере) |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:168` | en | 3790 | sys.native(@S) | 3811 | found | editing-a-graph-and-installing-machine-code |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:243` | en | 3392 | «number only» | — | number only | native-implementations-and-returned-values (на старом номере) |
| `dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md:260` | en | 3451 | In the absence of an active owner the usual value source rules apply | 3472 | found | common-headers-and-call-owned-places |
| `dev/k3-actors/fable/LAZY-DECLARED-VALUE-20261223.md:28` | en | 2746 | «number only» | — | number only | examples-of-observable-preservation (на старом номере) |
| `dev/k3-actors/fable/GENERATIONS-20261219.md:121` | en | 3408 | The root's last evaluated expression supplies the file's exit value | 3429 | found | program-entry-and-a-null-parent |
| `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md:88` | en | 491 | A call into C … the interpreter cannot make it in any graph | — | not in the book (struck, as the note says) | names-and-retained-bodies (на старом номере) |
| `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md:88` | en | 1277 | A call into C … the interpreter cannot make it in any graph | — | not in the book (struck, as the note says) | the-result-belongs-to-datas-contract (на старом номере) |
| `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md:99` | en | 1436 | «number only» | — | number only | when-checks-run (на старом номере) |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:35` | en | 221 | «number only» | — | number only | shared-type-descriptions-and-local-structures (на старом номере) |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:40` | en | 2777 | «number only» | — | number only | tables-and-explicit-queries (на старом номере) |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:69` | en | 2061 | «number only» | — | number only | inspecting-a-type (на старом номере) |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:80` | en | 2836 | «number only» | — | number only | saving-the-current-graph-with-systolmx (на старом номере) |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:84` | en | 2834 | «number only» | — | number only | saving-the-current-graph-with-systolmx (на старом номере) |
| `dev/k3-actors/fable/TYPE-WORDS-20261220.md:107` | en | 2777 | «number only» | — | number only | tables-and-explicit-queries (на старом номере) |
| `tools/lmx_dev/acceptance_cases.tsv:111` | en | 517 | «number only» | — | number only | expression-grouping-and-demand (на старом номере) |
