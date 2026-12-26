# storage = 0: где код проверяет storage на ноль

Поиск: `storage = 0`, `storage != 0`, `\storage = 0`, `storage) = 0`, `!…storage` в `lmx-dev/kernel-3/kernel/*.lm2`, `lmx-dev/libraries/**` и в `dev/k3-work/opus/join221/kernel.patch` (добавленные строки). Только поиск, ничего не менялось и не запускалось.

Найдено: 47 совпадений в `lmx-dev/kernel-3/kernel/*.lm2`, 0 в `lmx-dev/libraries/**`, 2 в patch. Всего 49 строк в таблице.

Классы: **не выделено / нет значения** — охрана записи Structure (`item = 0 || length(item) != sizeof(XFields)/sizeof(@) || item\storage = 0`); класс выведен по шаблону, тело функции не читалось полностью. **пусто** — длина 0 или пустой текст/список. **отказ памяти после allocate** — `storage` взято из `allocate` строкой выше. **неясно** — нет соседнего слова, по которому можно решить.

| файл:строка | строка | что проверяют | соседний код |
|---|---|---|---|
| `lmx-dev/kernel-3/kernel/arena.lm2:334` | `return: (cast: (int) (address - start < bytes \|\| (storage != 0 && address - start = bytes)))` | неясно | граница блока, address - start = bytes |
| `lmx-dev/kernel-3/kernel/graph_transfer.lm2:459` | `if: old\storage = 0 \|\| context_source_value_description_bytes\append(session, (cast: (@byte) old\storage), (cast: (@byte) copied\storage), 0, tak...` | неясно | old, копия при taken != 0 |
| `lmx-dev/kernel-3/kernel/callback.lm2:46` | `if: packet = 0 \|\| packet\storage = 0 \|\| length(packet) != sizeof(CallbackFields) / sizeof(@)` | не выделено | packet, CallbackFields |
| `lmx-dev/kernel-3/kernel/collection.lm2:718` | `if: item\storage != 0` | неясно | item, width |
| `lmx-dev/kernel-3/kernel/checkpoint.lm2:42` | `if: arena = 0 \|\| point = 0 \|\| length(point) != sizeof(CheckpointFields) / sizeof(@) \|\| point\storage = 0` | не выделено | point, CheckpointFields |
| `lmx-dev/kernel-3/kernel/deliver.lm2:94` | `if: graph = 0 \|\| length(graph) < envelope_fields\count \|\| graph\storage = 0` | не выделено | graph, envelope_fields |
| `lmx-dev/kernel-3/kernel/deliver.lm2:122` | `if: service = 0 \|\| length(service) != sizeof(DeliverServiceFields) / sizeof(@) \|\| service\storage = 0` | не выделено | service, DeliverServiceFields |
| `lmx-dev/kernel-3/kernel/executor.lm2:20` | `if: item = 0 \|\| length(item) != sizeof(ExecutorFields) / sizeof(@) \|\| item\storage = 0` | не выделено | item, ExecutorFields |
| `lmx-dev/kernel-3/kernel/interpreter.lm2:2713` | `if: text\storage = 0` | пусто | пустая строка (комментарий: без storage) |
| `lmx-dev/kernel-3/kernel/builder.lm2:2482` | `if: length(record) = 0U \|\| record\storage = 0` | пусто | length(record) = 0U |
| `lmx-dev/kernel-3/kernel/manager.lm2:13` | `if: item = 0 \|\| length(item) != sizeof(ManagerFields) / sizeof(@) \|\| item\storage = 0` | не выделено | item, ManagerFields |
| `lmx-dev/kernel-3/kernel/process_deadline.lm2:51` | `if: item\storage = 0 \|\| length(item) != sizeof(ProcessDeadlineFields) / sizeof(@)` | не выделено | item, ProcessDeadlineFields |
| `lmx-dev/kernel-3/kernel/process_deadline.lm2:81` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(ProcessDeadlineFields) / sizeof(@)` | не выделено | item, ProcessDeadlineFields |
| `lmx-dev/kernel-3/kernel/runtime_records.lm2:106` | `if: item = 0 \|\| (length(item) != 0U && item\storage = 0)` | не выделено | length(item) != 0U, complete |
| `lmx-dev/kernel-3/kernel/ownership.lm2:294` | `if: node\storage = 0` | не выделено | node, held |
| `lmx-dev/kernel-3/kernel/printer.lm2:271` | `return: Admission\arena_type_count_storage\defaulted(arena type length(array) array\storage) = 0` | неясно | Admission defaulted, array |
| `lmx-dev/kernel-3/kernel/records.lm2:92` | `if: length(item) != sizeof(KernelTypeFields) / sizeof(@) \|\| item\storage = 0` | не выделено | KernelTypeFields, item |
| `lmx-dev/kernel-3/kernel/types.lm2:60` | `if: root = 0 \|\| root_storage = 0` | отказ памяти после allocate | root_storage, allocate(KernelRootFields) |
| `lmx-dev/kernel-3/kernel/types.lm2:207` | `if: row = 0 \|\| storage = 0 \|\| next_place = 0` | неясно | storage, next_place (write) |
| `lmx-dev/kernel-3/kernel/types.lm2:229` | `if: storage = 0` | отказ памяти после allocate | storage, allocate(KernelTypeFields) |
| `lmx-dev/kernel-3/kernel/types.lm2:1054` | `if: arena = 0 \|\| type = 0 \|\| type\storage = 0` | не выделено | shared, type |
| `lmx-dev/kernel-3/kernel/types.lm2:1401` | `if: root = 0 \|\| storage = 0` | отказ памяти после allocate | storage, allocate(KernelRootFields) |
| `lmx-dev/kernel-3/kernel/message.lm2:148` | `if: item = 0 \|\| item\storage = 0` | не выделено | is_message, item |
| `lmx-dev/kernel-3/kernel/message.lm2:154` | `if: length(root) != sizeof(KernelRootFields) / sizeof(@) \|\| root\storage = 0` | не выделено | root, KernelRootFields |
| `lmx-dev/kernel-3/kernel/orphan.lm2:30` | `if: ledger = 0 \|\| length(ledger) != sizeof(OrphanFields) / sizeof(@) \|\| ledger\storage = 0` | не выделено | ledger, OrphanFields |
| `lmx-dev/kernel-3/kernel/post.lm2:22` | `if: box = 0 \|\| length(box) != sizeof(PostFields) / sizeof(@) \|\| box\storage = 0` | не выделено | box, PostFields |
| `lmx-dev/kernel-3/kernel/post.lm2:89` | `if: (fields\inbox_count)@ != 0U && (inbox = 0 \|\| length(inbox) = 0U \|\| inbox\storage = 0)` | пусто | inbox_count != 0U, length(inbox) = 0U |
| `lmx-dev/kernel-3/kernel/post.lm2:235` | `if: (fields\inbox_count)@ != 0U && (old = 0 \|\| old\storage = 0 \|\| length(old) = 0U)` | пусто | inbox_count != 0U, length(old) = 0U |
| `lmx-dev/kernel-3/kernel/post.lm2:333` | `if: inbox = 0 \|\| length(inbox) = 0U \|\| inbox\storage = 0` | пусто | inbox, length(inbox) = 0U |
| `lmx-dev/kernel-3/kernel/post.lm2:387` | `if: inbox = 0 \|\| length(inbox) = 0U \|\| inbox\storage = 0 \|\| (fields\inbox_count)@ = 0U` | пусто | inbox_count = 0U |
| `lmx-dev/kernel-3/kernel/post.lm2:536` | `if: ring = 0 \|\| length(ring) = 0U \|\| ring\storage = 0` | пусто | ring, length(ring) = 0U |
| `lmx-dev/kernel-3/kernel/post.lm2:738` | `if: inbox = 0 \|\| length(inbox) = 0U \|\| inbox\storage = 0 \|\| index >= (fields\inbox_count)@` | пусто | index >= inbox_count |
| `lmx-dev/kernel-3/kernel/schedule.lm2:40` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(ScheduleFields) / sizeof(@)` | не выделено | item, ScheduleFields |
| `lmx-dev/kernel-3/kernel/graph_tool.lm2:897` | `if: state\storage != 0` | неясно | state, указатель в Array |
| `lmx-dev/kernel-3/kernel/graph_tool.lm2:1074` | `if: state\storage != 0` | неясно | state, target_ |
| `lmx-dev/kernel-3/kernel/service.lm2:22` | `if: service = 0 \|\| length(service) != sizeof(ServiceFields) / sizeof(@) \|\| service\storage = 0` | не выделено | service, ServiceFields |
| `lmx-dev/kernel-3/kernel/service.lm2:79` | `if: entries = 0 \|\| length(entries) != 0U \|\| entries\storage != 0` | пусто | entries, length(entries) != 0U |
| `lmx-dev/kernel-3/kernel/running_work.lm2:15` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(RunningWorkFields) / sizeof(@)` | не выделено | item, running |
| `lmx-dev/kernel-3/kernel/running_work.lm2:23` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(RunningWorkFields) / sizeof(@)` | не выделено | item, launch |
| `lmx-dev/kernel-3/kernel/running_work.lm2:36` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(RunningWorkFields) / sizeof(@)` | нет значения (нет пакета, потока нет) | item, thread_done |
| `lmx-dev/kernel-3/kernel/running_work.lm2:45` | `if: item\storage = 0 \|\| length(item) != sizeof(RunningWorkFields) / sizeof(@)` | не выделено | item, RunningWorkFields |
| `lmx-dev/kernel-3/kernel/running_work.lm2:70` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(RunningWorkFields) / sizeof(@)` | не выделено | item, result |
| `lmx-dev/kernel-3/kernel/running_work.lm2:115` | `if: item = 0 \|\| item\storage = 0 \|\| length(item) != sizeof(RunningWorkFields) / sizeof(@)` | не выделено | item, payload |
| `lmx-dev/kernel-3/kernel/square_parts.lm2:22` | `if: square\storage = 0` | не выделено | square, Structure |
| `lmx-dev/kernel-3/kernel/tables.lm2:21` | `if: held != 0 && length(held) = 1U && held\storage != 0` | нет значения (проверка наличия) | held, length(held) = 1U |
| `lmx-dev/kernel-3/kernel/tables.lm2:38` | `if: native = 0 \|\| length(native) != sizeof(NativeEntryFields) / sizeof(@) \|\| native\storage = 0` | не выделено | native, NativeEntryFields |
| `lmx-dev/kernel-3/kernel/native_rows.lm2:195` | `if: held = 0 \|\| length(held) != 1U \|\| held\storage = 0` | не выделено | held, arena_key |
| `dev/k3-work/opus/join221/kernel.patch:855` | `+                    if: held != 0 && length(held) = 1U && held\storage != 0` | нет значения (проверка наличия) | held, while bound != 0 |
| `dev/k3-work/opus/join221/kernel.patch:1473` | `+                if: target = 0 \|\| target\storage = 0 \|\| Walk\arena_type_to_int\pointer(arena target) != 0` | не выделено | target, Walk pointer |

## Итог по классам
- не выделено: 27
- пусто: 9
- неясно: 7
- отказ памяти после allocate: 3
- нет значения (проверка наличия): 2
- нет значения (нет пакета, потока нет): 1

## Не охвачено
- Записи вида `storage == 0`, `storage<>0` и другие имена переменных не искались.
- Классы «не выделено» и «нет значения» выведены по шаблону охраны, тела функций полностью не читались.
- `types.lm2:207` и `graph_transfer.lm2:459`: откуда взята переменная `storage`, не проверено.
