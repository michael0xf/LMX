# Один письмо по порядку: путь в ядре 232 (для пункта 58 плана, профиль письма)

Дерево: `/private/tmp/claude-501/s/090774407979/scratchpad/t232g/lmx-dev/kernel-3/kernel` (то, что просил mac). Номера строк — по нему. Только чтение.

Факты §100 (`dev/k3-actors/fable/WALK-NOTES-20261222.md`, строки 4135 и далее) сверены с кодом: пункты 1–4 совпадают (ожидание 1 мс, кольцо колокола, отметка `alive` через ход, спин монитора почтового ящика). Расхождение: в §100 `await` описан для ожидания в ходе; в коде это `running_lane.lm2:91` и `:93` (оба с `1U` и `pause(...)`).

| шаг | где (файл:строка) | что делает | что может стоить дорого |
|---|---|---|---|
| 1. отправитель: открыт арены под письмо | `executor_mail.lm2:99–112` (`post`), `:153–165` (`send`) | `Message\canonical_chunk_size\open` выделяет арену-донор под письмо; `arena_sender_argc_argv_environment\create` / `arena_sender_payload\create` строит письмо в ней | выделение арены (`post:105`, `send:159`) |
| 2. отправитель: копия в ящик получателя | `post.lm2:321–356` (`accept`) | проверка, что цель — письмо (`Message\item_to_int\is_message`, :312); `box_to_int\enter` (:329) берёт замок ящика; запись в ящик; `(fields\bell)@` звонит под замком (:353–356) | `Arena\arena_address\owns_value` и `held_record` (:303–308) — проверка владения |
| 3. отправка между ящиками (если нужна) | `post.lm2:733–789` (`send`, `call`) | `source_destination\enter`/`leave` (:734, :739); переставляет из входящего ящика в исходящий | `Post\source_arena_source_destination_arena_destination_index\send` (:786) |
| 4. ожидание получателя | `running_lane.lm2:91` и `:93`; `control.lm2:164–169` (`wait`) | `Post\box_milliseconds_to_int\await(box 1U)` — ждёт колокол или 1 мс | `Platform\bell_waiter\wait` (`post.lm2:522`), иначе `Platform\ms\milliseconds` (:524) — пробуждение раз в 1 мс |
| 5. приём: забор из ящика | `post.lm2:382–407` (`take_receive`) | `box_to_int\enter` (:383), `Ownership\destination_source_handed_count_to_int\attach` (:398), `Ownership\arena\release(donor)` (:401), `box_to_int\leave` (:407) | копия передачи владения; `take_nodes` (:363), `received` (:455) |
| 6. приём в исполнителе | `thread_mail.lm2:27` (`take`); `executor_mail.lm2:249–262` | цикл `while` по очереди входящих (:256) — `ThreadMail\item_queue_to_ref_lmx\take` (:257) | поиск по очереди, копия графа письма |
| 7. превращение письма в вызов и ход | `executor_mail.lm2:259` — `arena_graph_sender\exit(arena, message\graph, thread)`; `:261` — `ExecutionRoots\arena_value\retain`; `:264–272` — код выхода `(result\code)@`, запись `payload_out_err\write`, `ExecutionRoots\arena_token\release` | копия графа письма в арену исполнителя; результат кода |
| 8. ожидание ответа (отправитель с `ask:`) | `interpreter_post.lm2:189–200` (`sent`): `Exchange\post_wait\begun()` (:197, сам метод в `exchange.lm2:768`) | `waits := 1` при `answers`/`losses` (:193), `wait\document := Door\ref_char\serving()` (:200) | документ ожидания |
| 9. ответ | `control.lm2:197–206` (`reply`): ищет `sys.asker` и `sys.wait` в письме (:201–202) | возвращает ответ по номеру ожидания | поиск по именам полей письма (`Control\letter_name_to_ref_byte\of`) |
| 10. освобождение Message | `post.lm2:72–75` (ошибка при заполнении); `post.lm2:120–128` (`shut`: `Ownership\arena\release(donor)` :120, `(private_arena)` :127); `executor_mail.lm2:110` (ошибка); `Arena\arena\release(private_arena)` (`post.lm2:71`) | освобождение донорской арены; колокол закрывается `Platform\bell\close` (:143) | обход владения при освобождении (`Ownership\arena\releasable`, :100, :104) |

Ход получателя: в `turn.lm2:174–186` ребёнок при конце хода продлевает метку `alive`, если родитель её стёр, иначе после `slot\limit` ставит `running := 0` (:185). Это не относится к одному письму, но нужно к пункту «ждёт ли получатель».

Программа «200 писем туда и обратно»: есть, `dev/k3-work/mac/wait-period/tests/pingpong.lm2` (комментарий в первой строке: «200 letters there and back, one at a time, to a Thread that is idle between them»). В README той же папки (`dev/k3-work/mac/wait-period/README.md:52`) — 2.647 s и 2.685 s (медиана из 5) на ветке с периодом 100 мс. Программа в этом дереве 232 не проверена.

Не проверено: точные тела `take_receive` (:382–407) и `arena_graph_sender\exit` (в `exchange`/`graph_transfer`), пункт 6 — только фрагменты, сам `arena_graph_sender\exit` не открыт.
