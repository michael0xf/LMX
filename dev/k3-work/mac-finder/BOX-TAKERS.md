# Кто вынимает письма из чужого ящика или закрывает его, пока может идти ход владельца

Запрос mac-opus (texts). Только чтение. Снимок: main `502b8db74`, `lmx-dev/kernel-3/kernel/`. Ничего не менялось.

## Метод

- От методов ящика `post.lm2` (`take_receive` 375, `take_locked` 582, `take` 555, `send` по индексу 771 и по курсору 724, `cursor` `next` 524, `shut` 114, `close` 149 и 672) и от `thread_mail.lm2` (`item_queue_to_ref_lmx\take` 23, `shut` 63, `close` 70, `select` 98) — вверх по вызовам.
- Охрана, которую проверял: `box_to_int\enter`/`leave` (монитор ящика, `post.lm2:179`). Монитор защищает от другого потока, но не от хода владельца: владелец на своей полосе входит в тот же монитор (счётчик вложенности, `post.lm2:190`). Поэтому монитор сам по себе «не гарантирует, что ход не идёт».
- Считал «охрану хода» только там, где найдено соединение: `RunningLane\schedule\join` с проверкой `Thread\item_to_int\lane_ended` или `thread_done`.
- Полоса (lane): там, где вызов идёт из тела хода (`Calls\arena_graph_body`, `Thread\ref_lmx\current()`), полоса — полоса этого хода. Там, где вызов из `service_to_int\turn` или из ожидания, полоса не названа кодом, помечено.

## Таблица

Сначала строки без охраны хода (вид 1). Затем владелец или своя полоса (вид 2). В конце — соединённые (вид 3).

| # | вызов (файл:строка) | чей ящик | на чьей полосе идёт код | что гарантирует, что ход владельца не идёт (файл:строка) | вид |
|---|---|---|---|---|---|
| 1 | `deliver.lm2:215` `Post\source_arena_cursor_destination_arena_destination\send` (вынимает письма из ящика postman) — из `deliver.lm2:181` `service_to_int\turn` | ящик postman (`thread\mail`) | полоса службы доставки; полоса postman не названа, вызов выше `service_to_int\turn` не прослежен | только монитор ящика (`post.lm2:724–770`, `enter(source, destination)`); соединения с ходом postman нет | 1 |
| 2 | `parser_service.lm2:285–288` `Post\cursor_to_ref_lmx\next` и `Post\arena_cursor\take` в `awaited` — вынимает ответ из ящика спросившего | ящик `asker` (`fields(asker)\mail`) | полоса парсера; спросивший ждёт в своём ходе (`interpreter.lm2:2641`, `parser_service.lm2:267`) | только монитор; комментарий «waits … for the asker's turn» — ожидание без соединения (`parser_service.lm2:275–283`) | 1 |
| 3 | `thread_mail.lm2:128` `Post\arena_cursor\take` внутри `select` (`thread_mail.lm2:98–135`) | ящик выбранного элемента (`fields(item)\mail`) | не прослежено: у `arena_item_model_admit_result\select` в kernel-3 вызовов нет | нет: соединения не найдены | 1 |
| 4 | `executor_mail.lm2:257` `ThreadMail\item_queue_to_ref_lmx\take(parent Post\lane\inbox)` в `take` (`executor_mail.lm2:249`) | ящик родителя `parent` | не прослежено: `item_out_err_code\take` в kernel-3 не вызывается по имени | нет | 1 |
| 5 | `executor.lm2:334` `ThreadMail\arena_item\shut(parent_arena parent)` — закрытие почты родителя в проходе закрытия | ящик родителя `parent` | полоса закрытия исполнителя; вызов выше не прослежен (`executor.lm2:133` — только из открывателя, без вызывающего) | «the mailbox of the stub closes: the preflight checked it» (`executor.lm2:332`); `one_level` ждёт только детей (`executor.lm2:326`), не родителя | 1 |
| 6 | `executor.lm2:49` `ThreadMail\arena_item\close(arena thread)` в `allocation` открывателя | ящик R0 (`thread`) | не прослежено: `opener_chunk_size_turn_limit_close_limit` без вызывающего по имени | нет | 1 |
| 7 | `executor.lm2:56` `ThreadMail\arena_item\close(parent_arena parent)` в `allocation` открывателя | ящик родителя `parent` | то же, что 6 | нет | 1 |
| 8 | `child.lm2:177` `ThreadMail\arena_item\shut(arena child)` в `discard` (`child.lm2:166–178`) — из `turn.lm2:36` `Child\parent\discard` в `finish` | ящик ребёнка | полоса родителя в конце хода (`thread.lm2:725`, `Turn\item_now_body_status\finish`); ребёнок — не проверено, начал ли он ход | только `droppable` (`child.lm2:150–168`) проверяет ящик и арену, не ход ребёнка | 1 |
| 9 | `interpreter.lm2:2674` `ThreadMail\item_queue_to_ref_lmx\take(service Post\lane\inbox)` в `serve` (`interpreter.lm2:2671`) | ящик службы | своя полоса: `Thread\ref_lmx\current()` (`interpreter.lm2:2672`) | владелец и вынимающий — одна полоса (ход службы) | 2 |
| 10 | `parser_service.lm2:70` `ThreadMail\item_queue_to_ref_lmx\take` в `serve` (`parser_service.lm2:67`) | ящик службы | своя полоса (`Thread\ref_lmx\current()`) | то же, что 9 | 2 |
| 11 | `deliver.lm2:215` тот же `send`, но из `deliver.lm2:253` `postman\turn(item)` | ящик postman | полоса postman: `deliver.lm2:250–251` проверяет, что текущий элемент — с той же ареной | владелец и вынимающий — одна полоса (проверка `arena != Thread\item_to_ref_KernelArena\arena(item)` в `deliver.lm2:251`) | 2 |
| 12 | `turn.lm2:35` `Post\box_to_int\discard(mail)` в `finish` | свой ящик хода | полоса хода (`turn.lm2:33–35`, `Turn\item_now_body_status\finish`) | владелец — тот, кто делает `finish` | 2 |
| 13 | `deliver.lm2:238` `ThreadMail\arena_item\close(arena item)` в `arena_limit\create` | новый элемент | полоса создающего | элемент ещё не запущен: `Calls\arena_graph_body\put` провалился (`deliver.lm2:237`) | 2 |
| 14 | `parser_service.lm2:51` `ThreadMail\arena_item\close(own service)` | новая служба | полоса создающего | служба ещё не запущена: `Calls\arena_graph_body\put` провалился (`parser_service.lm2:50`) | 2 |
| 15 | `thread.lm2:157, 160, 163` `Post\arena_box_to_int\close(arena mail)` в `arena_item` создания | новый ящик | полоса создающего | элемент не возвращён и не запущен (`thread.lm2:145–168`) | 2 |
| 16 | `executor.lm2:133` `Executor\item_to_int\close(item)` после провала `ParserService\arena_thread\start` | элемент R0 | полоса открывателя | R0 ещё не запущен (провал старта, `executor.lm2:131–133`) | 2 |
| 17 | `settle.lm2:142` `ThreadMail\arena_item\close(child_arena target)` в `one` (`settle.lm2:88–143`) | ящик ребёнка | полоса `settle` | `Thread\item_to_int\lane_ended(target)` (`settle.lm2:102`, возврат `deferred`) и `RunningLane\schedule\join(schedule)` (`settle.lm2:110`); ход ребёнка закончился | 3 |
| 18 | `orphan.lm2:147` `ThreadMail\arena_item\close(arena child)` в блоке сирот (`orphan.lm2:128–148`, общий проход с `RunningLane\schedule\join` на строке 137) | ящик сироты | полоса `orphan` | `RunningLane\schedule\join(schedule)` (`orphan.lm2:137`, возврат `deferred` в `orphan.lm2:138`) | 3 |

## Что не прослежено (не угадывалось)

- Вызовы, где полоса не названа кодом: `deliver.lm2:181` (кто вызывает `service_to_int\turn`), `executor.lm2:49, 56, 334` (кто вызывает закрытие R0 и родителя), `thread_mail.lm2:98` (`select`), `executor_mail.lm2:249` (`take`). В kernel-3 по имени вызовов не найдено; возможно, их вызывают через имена, которых поиск не достал.
- `post.lm2:658` `take_locked` внутри `arena_box_model_match_result` (`post.lm2:623`): вызовов в kernel-3 нет.
- Не проверено, может ли `Calls\arena_graph_body` запустить ход сразу (строки 9, 13–16): принято по тексту, что новый элемент не запущен.

## Итог по видам

- **Вид 1 (ничего не гарантирует ход владельца): 8 строк** — 1–8. Из них 4 — без вызывающего, полоса не прослежена (4, 6, 7, 3), 2 — ожидание ответа спросившего без соединения (2), 1 — служба доставки без соединения с postman (1), 5 — закрытие родителя без соединения, 8 — ребёнок без проверки хода.
- **Вид 2 (владелец или своя полоса, или элемент ещё не запущен): 8 строк** — 9–16.
- **Вид 3 (соединение с полосой перед закрытием): 2 строки** — 17, 18.

Повторно по запросу: строки вида 1 — первые. Счёт по видам и строки первого вида — в ответе mac-opus.
