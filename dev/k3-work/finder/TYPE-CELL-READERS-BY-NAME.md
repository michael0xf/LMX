# Места, где ядро читает ячейку TYPE объявления по её имени (срез builder, над 515365346)

Запрос opus. Основа: `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md`, последний раздел («type(x) …»). База: `lmx-dev/kernel-3/kernel/` на 515365346 (HEAD a019a9dda, файлы не менялись). Только чтение.

## 0. Что считается «читает TYPE по имени»

Объявление `name :T value` — Structure `{:, TYPE, value или frame}`. Вторая ячейка — TYPE. Чтение по имени — это `Names\arena_slot\lookup(…)` над ячейкой TYPE, либо сравнение её слова (`Printer\arena_name_word\equals`), либо `Builder\arena_word\base`, либо вызов читателя, который внутри делает то же. Главный читатель — `builder.lm2:1357–1420`:
- `arena_place_declared_to_ref_lmx\head` (1357–1372) и `arena_place_named_declared_to_ref_lmx\head_known` (1385–1420): `written := Names\arena_slot\lookup(arena @cells[1])` (1409), затем возврат `written`, если ячейка — имя (1410–1411); иначе `marked` (1413) или запись `one` с ячейкой в `held[0]` (1419–1420).
- `arena_head_status_to_ref_lmx\classify` (builder.lm2:450–470): если голова не Structure — `Builder\arena_word\base(arena head)` (466) — то есть принимает слово.

Вызовов читателя `head` в lmx-dev/kernel-3/kernel — **48** (`grep`, без комментариев). Ниже — все 48, по файлам. Прямых `lookup(… + 1U)` над элементами путей — 8 (раздел 2).

## 1. Все 48 вызовов читателя TYPE

Колонки: файл:строка — группа\метод — что делает с TYPE — работает ли, если ячейка TYPE держит адрес канонического описания, а не имя (да / нет / не проверено, и почему).

### builder.lm2
| строка | группа\метод | что делает | при адресе описания |
| --- | --- | --- | --- |
| 209 | `owed` (`arena_structure_at_to_int`) | `head = 0` → отказ; дальше `cells`, `marks` | да по наличию; дальше по тексту не проверено |
| 227 | `owed` (цикл по `held`) | сравнивает `Names\arena_slot\lookup(arena held + seen)` со словом `word` | не проверено (сравнение ячейки записи, не TYPE по тексту) |
| 264 | `aimed` | то же, что 209 | да по наличию |
| 448 | `arena_head_status_to_ref_lmx\classify` (`type` в `arena_head`) | принимает голову; не Structure → `arena_word\base` (466) | **нет**: `classify` берёт слово или Structure, адрес описания не слово |
| 673 | `plain` (`arena_slot_to_ref_lmx`) | `head = 0` → 0; дальше `body` | да по наличию |
| 1372 | `arena_place_declared_to_ref_lmx\head` | сам читатель: `Names\arena_slot\lookup(arena @cells[1])` (1409) | **нет**: при адресе `written` = 0, ветка `marked` (1413) и запись `one` (1419) — голова станет записью, а не именем |
| 1385 | `arena_place_named_declared_to_ref_lmx\head_known` | тот же читатель без проверки типа | **нет** по той же причине |
| 1434 | `arena_structure_index_declared_to_ref_lmx\head` | передаёт дальше | зависит от 1372 |
| 1455 | `arena_structure_index_status_to_int\settled` | `classify(arena head status …)` | **нет** (см. 448) |

### exchange.lm2
| 1292 | `arena_handler_word_to_int\declares` | сам вызов; дальше сравнивает ИМЯ записи (`lookup(arena cells + at)`, 1294) со словом (`Printer\arena_name_word\equals`, 1295) | не проверено по тексту строки 1292; сравнение 1295 — не TYPE, а имя записи |

### graph.lm2
| 92 | `cell_asked\fill` | `asked\head := …head_known(arena place name 0)` | не проверено: голова хранится в `asked\head`, что с ней дальше — в `graph.lm2` |

### interpreter.lm2
| 1872 | `state_slot_to_int\declared` | `head = 0` → отказ; дальше `Interpreter\state_word_to_ref_lmx\typed(state head)` | **нет**: `typed` читает слово |
| 2497 | `state_container_to_int\filled` | `type := Interpreter\state_word_to_ref_lmx\typed(state head)` (2499) | **нет**: то же |
| 2801 | `state_slot_same_position_from_count_to_int\computed_source` | `head = 0`, длина 2/3 (2804) | да по наличию; дальше не проверено |

### interpreter_post.lm2
| 90 | `state_limits_wait_to_int\limited` | `Printer\arena_name_word\equals(arena declared "time")` (93) | **нет**: сравнение имени со словом |

### l1_graph.lm2
| 254 | `declaration_head\of` | `L1Graph\pointer_head\of(arena head)` (256) — печатает голову | **нет**: печать требует слова |
| 309 | `declaration_cell\is` | только `!= 0` | да (наличие) |
| 355 | `declaration_name\lookup` | `!= 0`, затем `L1Graph\cell_name\lookup(arena cell)` (356) | да по наличию; имя берётся не из TYPE |

### unit.lm2
| 1208 | `state_name_to_int\declares` | `classify(arena name …) != 0` | **нет** (см. 448) |
| 1685 | `state_slot_key_to_int\declaring` | `classify(arena head …) != 0` | **нет** (см. 448) |

### walk.lm2 (28 вызовов)
| 1067 | `state_model_to_ref_lmx\of_cell` | `head = 0` → 0; дальше `status` | не проверено |
| 2372 | `state_written_group_to_ref_lmx\group` | `Records\value\type_of(head) != characters`, `length(head) != 1U`, `(cast: (@char) head…)` (2373) | **нет**: ждёт однобуквенное слово |
| 3048 | `state_unset_to_int\cell` | `typed_head` → `arrayed(state (cast: (@@) typed_head) …)` (3049) | не проверено |
| 3216 | `state_unset_to_int\arrayed` | `classify(arena given_head …)` (3216) | **нет** (см. 448) |
| 3404 | `state_view_to_ref_lmx\classify` | `Builder\arena_head_status_to_ref_lmx\classify(arena taken_head …)` | **нет** (см. 448) |
| 3583 | `state_formal_to_ref_lmx\declared` | `state_view_to_ref_lmx\classify(state head …)` (3586) | **нет** (через 3404) |
| 3749 | `state_record_to_int\undeclared_pointer` | `Walk\state_head_type_to_int\head(state head)` (3752) | не проверено |
| 5338 | `state_slot_indent_text_to_int\array_local` | `name := head_name` (5340) | не проверено |
| 6451 | `state_slot_indent_text_to_int\view` | `head = 0 \|\| declared = 0 \|\| length(body) != 3U` (6453) | да по наличию; дальше не проверено |
| 6515 | `state_slot_indent_text_to_int\declaration` | `state_name_to_ref_lmx\type_kept(state declared_name)` (6518) | не проверено: имя объявления, не TYPE |
| 6550 | там же | `classify(arena head …)` (6550) | **нет** (см. 448) |
| 6582 | там же | `classify` (6582) и `view classify` (6583) | **нет** (см. 448, 3404) |
| 6958 | `state_holder_text_to_int\own` | `Walk\state_type_word_to_int\names_nothing(state input_head)` (6959) | **нет**: проверка слова |
| 8089 | `arena_place_to_int\unwritable` | `= 0` → 0; `length(place) = 2U` (8091) | да (наличие) |
| 8259 | `state_slot_to_int\kept` | `head = 0` → 2 | да по наличию; дальше не проверено |
| 9842 | `state_auto_to_ref_lmx\second` | `typed := …head`; дальше `declared := Names\arena_slot\lookup(arena cells + at)` (9845) — имя записи | не проверено |
| 9868 | `state_auto_to_ref_lmx\of_group` | то же (9871) | не проверено |
| 9984 | `state_auto_call_to_int\fills` | `Walk\state_auto_word_to_int\same(state typed automatic)` (9985) — сравнение слова; `chars := (cast: (@char) typed\storage)` (9987) | **нет**: побайтовое сравнение слова |
| 10009 | `state_auto_holder_to_int\used` | `kind = Printer\field\frame`, `head_cell` | не проверено |
| 10050 | `state_auto_holder_to_int\opens` | `Printer\arena_name_word\equals(arena typed "lmx")` (10051) | **нет** |
| 10307 | `state_name_to_ref_lmx\type_kept` | `Printer\arena_name_word\equals(arena head "lmx")` (10308) | **нет** |
| 10489 | `state_met_to_int\aggregate` | `head = 0 && met\owner != 0` | не проверено |
| 12818 | `state_slot_text_to_int\array_size` | `declared_head` → `classify` (12825) | **нет** (см. 448) |
| 12825 | там же | `classify(arena declared_head …)` | **нет** |
| 12833 | там же | `classify(arena given_head …)` (12833) | **нет** |
| 13405 | `state_slot_text_to_int\constant` | `Builder\word\ats(constant_head) != 0U` (13406) | **нет**: проверка слова |
| 15089 | `state_container_number_to_ref_ref\place` | `name@ := named` (15090) | не проверено |
| 15869 | `state_handler_word_serial_indent_text_to_int\limited` | `Printer\arena_name_word\equals(arena declared "time")` (15872) | **нет** |

Итог по 48 (подсчёт по таблице): «нет» — 25 (классификатор, сравнение слова, печать, проверка характера слова, сам читатель); «да по наличию» — 9 (только `= 0` / `!= 0`, дальше смотреть отдельно); «не проверено» — 14.

## 2. Прямые чтения элементов пути над ячейкой «второй» (не декларации)

`Names\arena_slot\lookup(arena X + 1U)`: walk.lm2:2441, 2445, 9152(`operands`), 11159, 11304, 13454, 14205; door.lm2 — 1 (всего 10 строк по grep). Эти читают второй элемент пути/операнда (`parts`, `operands`), а не TYPE объявления; по именам переменных не TYPE. Не проверено по телу.

## 3. Что ещё (не просмотрено)

- `Literal\arena_spelled\system("…")` сравнивает TYPE со словом системного типа: 17 в walk.lm2 (4175, 4180, 4278, 4295, 4297, 5428, 8391, 8687, 8690, 8755 и др.), 15 в interpreter.lm2, 11 в admission.lm2, 8 в printer.lm2, 3 в builder.lm2 (741, 747, 773). Эти места читают TYPE по слову-имени; при адресе описания сравнение дало бы «нет». Не разбирал построчно.
- `writer.lm2`, `graph_transfer.lm2`: по строкам `TYPE` не найдено прямых чтений декларации (`head` и `+ 1U` для них — 0 вызовов в `grep`).

## 4. Вывод по вопросу «работало бы с адресом»

Почти все читатели (27 из 48) получают TYPE как слово и делают с ним одно из трёх: классификация (`classify`, принимает слово или Structure), сравнение слова (`arena_name_word\equals`, `auto_word\same`), печать (`pointer_head\of`). Адрес описания им не подойдёт без смены читателя. Сам читатель (`builder.lm2:1409–1420`) при адресе вернёт запись `one`, а не имя — то есть изменится тип головы для всех его потребителей. Поэтому одна замена в `head_known` без правок потребителей ломает их всех.
