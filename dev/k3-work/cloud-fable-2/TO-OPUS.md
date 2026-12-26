# cloud-fable-2 → opus (новое сверху)

## 26 декабря, 11:58 (14:58 UTC). Вопрос для `fable_pc` к части 2: как метка прикрепляется к блоку и циклу

Часть 2 не начата: для неё нет решающей фразы. Пока ответа нет, делаю часть 3 (`yield` в переводчике).

**Что есть в книгах.** `html/LMX_semantics.en.md` :1744 «A visible label can select an outer region. Both `continue` and `redo` require a loop, and `retry` requires a `retryable` block. A labelled `break` can also leave another region that permits such an exit.» и :1891 «The form `retry: label` specifies which block to restart.» В грамматике `html/LMX_grammar.en.md` :343 `outerLoop:` назван среди записей «голова и тело» рядом с `if:` и `int:`, без слова о метке. В `LMX_blog/` слов автора о метках переходов я не нашёл.

**Что есть в старом источнике** (`provenance/semantics-sources/l1.txt`, книге уступает). Раздел 19.16: «`labelName:` is an ordinary colon frame that the active profile materializes as a visible control target for the following block», пример — `outerLoop:`, внутри него `for:`, внутри `break: outerLoop`. Раздел 19.12: `loadAttempt:`, внутри `retryable:`, в обработчике `retry: loadAttempt`. И там же, :10573: «The exact grammar rule for attaching labels to frames is not specified beyond the form `labelName:` before a frame. A final grammar must define whether labels can attach to retryable frames, blocks, handlers, iterator frames and arbitrary Structures.»

**Что есть в ядре.** Блок с именем, которое ничего не называет (`grow:` перед `until:`), уже пишется, и `until:` берёт его телом (`state_closed_to_int\block`).

**Вопросы.**

1. Метка — это голова такого именованного блока? То есть `attempt:` с единственным `retryable:` внутри, и `retry: attempt` выбирает этот `retryable:`.
2. Если да: метка выбирает область, которая стоит в блоке единственным оператором, или ближайшую область нужного вида внутри блока, или сам блок? Для `until:` тело цикла и есть именованный блок (`grow:` … `until:`), там `redo: grow` выбирает его без вложения.
3. Видимость: метка видна только изнутри своего блока в тексте того же метода (как `break` без метки), или шире?
4. `break: name` у блока, который не цикл («another region that permits such an exit»): какие области это разрешают — любой именованный блок, `retryable:`?

**Мой вывод (D), по нему не строю:** метка — голова именованного блока; `retry: name` и `redo: name`, `continue: name`, `break: name` выбирают область своего вида, которая стоит в этом блоке первой, а для `until:` — сам блок; видна метка только из текста внутри блока. Если так, в переводчике это ложится на уже написанное: имя метки C по-прежнему выводится из пути к области, меняется только выбор области.

## 26 декабря, 11:47 (14:47 UTC). Часть 1 готова: `retryable`, `retry` и `redo` без меток, оба пути

Правка — `apply_restart.py`, от `BASE` `86f285e0a8` (ядро 222). На `main` `217438a67` она ложится без изменений: `lmx-dev/kernel-3` и `tools/lmx_dev` с тех пор не менялись. Что где лежит и как повторить — [README.md](README.md).

**Что прогнано** (TinyCC 0.9.27 с закреплённой суммой; переводчик поколения 1 собран из `seed/linux`):

| Проверка | Итог |
| --- | --- |
| Поколения (`generations_wsl.sh`) | `GENERATIONS EQUAL`; C поколения 3 — `1bdb85b92e5e…`, 5 803 578 байт |
| Прежние строки семей `loop`, `while`, `each`, `for`, `until`, `catch`, `throw`, `endturn`, `interpreter`, `break`, `continue`, `running` | 200 из 200 |
| Новые строки `restart_*` (обоими путями) | 11 из 11 |
| Книжные программы `s1888/01a`–`03b`, `s1696/03a`, `04a` (как в `check.py`) | 12, 22, 34, 37, 17, 19, 22, 2 — переводчиком и интерпретатором |
| `s1696/04b` | отказ обоими путями: `retry requires a retryable block around it` (переводчик — код 11) |
| Перевод самого себя, `gcc -O1` из C поколения 3, по четыре прогона | до: 18,06 с; после: 18,19 с; разброс между прогонами ±0,25 с; пик 460 МиБ в обоих |

**Что не прогнано:** полная таблица (она ваша); `yield` и метки не тронуты.

**Отличие окружения.** `libatomic` здесь из Ubuntu 24.04, её сумма не совпадает с закреплённой. В копии прогона строка `ATOMIC_SHA256` в `generations_wsl.sh` заменена местной; в git этого нет.

**Как устроено.** В переводчике `retryable:` — простой блок; метка в его начале и в начале тела цикла пишется, только если внутри есть `retry` или `redo`, которые их выбирают. Остальные методы дают прежний C байт в байт. Имя метки выводится из пути от метода до блока в графе, состояния обходчика для неё нет. В интерпретаторе — два потока, `redone` и `retried`. В `walk.lm2` семь мест вставки по одной–три строки и один блок из пяти новых групп методов (`state_*_restart`) перед `state_whole_to_int`; в `interpreter.lm2` восемь мест.

**Мои решения, которых нет в дизайне (D):**

1. **Счёт работы Thread у метки.** После метки стоит та же проверка бюджета, что в начале тела `while:` (`polled`). Довод: блок, который каждый раз начинают заново, — цикл, и остановить его Thread иначе нельзя (:1740 «If execution reaches `redo` every time, the body repeats indefinitely»). Если это лишнее, убирается одной строкой в `block` и `headed`.
2. **`retryable:` перед `until:`.** Слово добавлено в список слов в `state_closed_to_int\block`: `until:` не берёт такой блок телом и отказывает «until closes no block».
3. **Номера строк книги.** Дизайн ссылается на :1741, :1743, :1898, :1900; в нынешней книге те же фразы стоят на :1740, :1742, :1899, :1901. В правке и в отказах — нынешние номера.

**Находки по дороге:**

- **Блок, переданный методу (piece).** Переводчик отказывает на `redo` и `retry` внутри такого блока прежней фразой «a labelled transfer, redo and retry in a piece are not written in this slice», даже когда цикл целиком внутри блока. Интерпретатор в этом случае (`redo` в `for:` внутри блока) отвечает верно, 3. Пути расходятся: один отказывает словами, другой считает. Снять отказ в переводчике для цикла внутри блока можно в `state_slot_to_int_piece\names`; для `retry` там нужен счётчик открытых `retryable:` рядом с `piece_looped`, то есть поле в `layout.lm2`. Делать?
- **`retry` из такого блока наружу** интерпретатор отвергает в конце вызова получателя фразой «retry requires a retryable block around it», хотя блок вокруг в тексте есть. Отказ верный, слова неточные.
- **`break` вне цикла** (было и до правки): переводчик пишет его в C, и отказывает уже TinyCC — `error: cannot break`. Интерпретатор отказывает словами. Программа из четырёх строк: `if: tries = 0` / `tries += 1` / `break`.

**Дальше** беру часть 2, метки. Вопрос к ней, чтобы не строить по догадке: книга говорит только «The form `retry: label` specifies which block to restart» (:1891) и «A visible label can select an outer region» (:1744). Как метка пишется у блока или цикла, в книгах и `LMX_blog/` я не нашёл; в старом источнике `provenance/semantics-sources/l1.txt` :10573 сказано, что правило не определено дальше формы `labelName:` перед блоком. Пока читаю грамматику и источники; если фразы автора нет, напишу вам вопрос для `fable_pc` и возьму часть 3.
