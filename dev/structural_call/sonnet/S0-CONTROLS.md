# S0: контроли одного селектора пути и границ аргументов `call`

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S0-CONTROLS-20261129-14`.
Дизайн: [раздел 3](../opus/DESIGN-STRUCTURAL-CALL.md). Кода не менял.

## Связка

| Что | Путь | SHA-256 (начало) |
| --- | --- | --- |
| инструмент графа (`run`, `check`) | `build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-graph02/graph_trans-prod.exe` | `d1da669c` |
| новый инструмент (`graph-program`, `graph-check`) | `build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe` | `00e52004` |
| стадия | `build2/opus-s3/stage-s3-01` | |
| frontend, runtime | `stage-p0a4-02/coder-p0a402-feh01`, `coder-p0a402-rt02` | |

Программы — [s0/](s0/) (их пишет `s0/make_sources.py`). Тексты `d_*` читаются
как описание со входом `Main`; тексты `r_*` исполняют те же вызовы в коде корня
и заканчиваются `send: exit`. Корневые Structure в `r_*` записаны группой
`@: Имя (…)`, потому что запись `Имя:` в коде корня сегодня вызывает голову.

## Ожидания (записаны до прогонов)

| № | Проверка | Ожидание |
| --- | --- | --- |
| 1 | узел селектора в `Step\add()` и в `call(Step\add)` | один и тот же вид: три поля `Step`, `\`, `add` |
| 2 | запись `call(Step\add)` и `call(Args Step\add)` | один фактический и два |
| 3a | `empty`: `Step\add()` | `Counter\steps` 5 |
| 3b | `call_one`: `call(Step\add)` | 5 |
| 3c | `call_two`: `call(Args Step\add)` | 2 |
| 3d | `all`: три вызова подряд | 12 |
| 3e | `d_*` через `graph-check`: interp, native, forced | три `PASS` |
| 3f | `r_*` через `run` и бинарник `graph-program` | `entry N` с N из 3a–3d проходит, N+1 не проходит |
| 4a | строка 13: `call(Pair)` | отказ до эффектов, `a` 0, `b` 0 |
| 4b | строка 14: `call(code := Pair)` | `a` 1, `b` 1 |

Замечание о 3a и 3b. В дизайне (раздел 5) и в поручении стоит «`Step\add()` → 12,
`call(Step\add)` → 12». В моих пробах 12 — это сумма трёх вызовов g03; каждая
форма отдельно даёт 5. Поэтому ожидания по формам: 5, 5, 2 и 12 для всех трёх.

## Дополнение до следующего прогона

В `d_row13` поля `Pair` — два оператора. Чтобы отказ не зависел от того, принимает
ли чтение E оператор в `args`, добавляю два варианта с тем же ожиданием:

- `d_row13b`: поля `Pair` — Structure `Args` и оператор `Counter\b := 1`: отказ до
  эффектов, `b` 0.
- `d_row13c`: поля `Pair` — Structure `First` с `int: x 2` и Structure `Second` с
  `Counter\a := 1`: отказ до эффектов, `a` 0.

Для проверки 1 по узлам (печать выводит голову и аргумент разными способами):
gdb на `lmx_graph_read_received_value` с контрактом 2 в прогоне `d_all`; ожидание —
каждый раз узел из трёх полей `Step`, `\`, `add`.

## Команды

```text
python -I -B s0/make_sources.py
python -I -B s0/run_s0.py run      # run, check, r_* — в слоте lmx-dev sandbox-build
python -I -B s0/run_s0.py build    # graph-check и graph-program под machine.lock.d
graph_trans-prod.exe 0 entry 0 -- run s0/d_X.lm2 1 Main
graph_trans-prod.exe 0 entry 0 -- check s0/X.lm2
graph_trans-prod.exe 0 entry N -- run s0/r_X.lm2 1
lmxtool-tool.exe 0 entry 0 -- graph-check R S B FE RT GRAPH OUT s0/d_X.lm2 RUN-AFTER (0 1 0 | 1 1 3) Main
lmxtool-tool.exe 0 entry 0 -- graph-program R S B FE RT GRAPH s0/r_X.lm2 OUT
OUT/p-prod.exe 0 entry N
```

Выходы: `build2/sonnet-s0/` (`run02`, `build01`, `extra03`). Прогонов — `run02`;
`run01` и `extra01`, `extra02` — промежуточные (в `extra01` два текста были
испорчены моим сценарием, переписаны). `machine.lock.d` после сборок снят.

## Итог по строкам

| № | Наблюдение | Совпадает |
| --- | --- | --- |
| 1 | во всех позициях узел из трёх полей `Step`, `\`, `add` | да |
| 2 | в печати `call: (Step \ add)` — один фактический, `call: Args (Step \ add)` — два | да |
| 3a | `Counter\steps` 5 | да |
| 3b | 5 | да |
| 3c | 2 | да |
| 3d | 12 | да |
| 3e | `graph-check`: все девять `d_*` — interp, native, forced `PASS` (отказные строки — с ожидаемым выходом 1 и ответом 3) | да, пути согласны между собой |
| 3f | `r_*`: `run` и бинарник проходят с `entry N`, с N+1 отвечают `exit N, expected N+1` | да |
| 4a | `d_row13`: отказа нет, исполнена вся `Pair`; проба неверна (поля-присваивания к `[args, code]` не привязываются), см. [S0-ROW13](S0-ROW13.md) | да по прогону [S0-ROW13](S0-ROW13.md): `row13/d_row13d` отвечает 3 до эффектов |
| 4a | `d_row13b`, `d_row13c`: ответ 3 — имя головы вложенной записи не найдено | не отказ неоднозначности |
| 4b | `d_row14`: `a` 1, `b` 1 | да |

**Исправление.** Первая редакция говорила «строка 13 не выполняется»; это было неверно.
Разбор и трассы — [S0-ROW13](S0-ROW13.md): `call(Pair)` с двумя полями-группами
отвечает 3 до эффектов, а ответ 3 в `13b`, `13c`, `14b` даёт
`lmx_graph_operand_read` на голове `Args`/`First` при исполнении `Pair`.

## Проверка 1: печать

`check` для `d_all` (так же для `r_all`):

```text
    Main:
        Step\add()
        call: (Step \ add)
        call: Args (Step \ add)
    end: Main
```

Голова и аргумент печатаются разными функциями (`lmx_graph_dump_head` и
`lmx_graph_dump_token`), поэтому вид строк разный. Слово `Step\add` печаталось
бы в обратных кавычках, так что и голова — узел.

## Проверка 1: узлы по gdb

`s0/selector.gdb`, прогон `d_all` (steps 12, выход 0):

```text
1 lmx_graph_application_head from lm_graph_call_entry: head_name Main | head_expr -
2 lmx_graph_application_head from lmx_graph_eval_application_value: head_name - | head_expr node 0x2d3f326ea20 head -, 3 fields [word Step; word \; word add]
3 lmx_graph_eval_value from lmx_graph_application_head: raw node 0x2d3f326ea20 head -, 3 fields [word Step; word \; word add]
4 lmx_graph_eval_value from lmx_graph_call_record_reading: raw node 0x2d3f326da40 head -, 3 fields [word Step; word \; word add]
5 lmx_graph_eval_value from lmx_graph_eval_explicit_call_value: raw node 0x2d3f326da40 head -, 3 fields [word Step; word \; word add]
6 lmx_graph_eval_value from lmx_graph_eval_explicit_call_value: raw node 0x2d3f326e690 head -, 3 fields [word Step; word \; word add]
reads: 6 | exit 0
```

- Узлы трёх вызовов — разные объекты одного вида: три поля, те же слова.
- Все чтения идут через `lmx_graph_eval_value`.
- `lmx_graph_read_received_value` и `lmx_graph_launch_operand`, названные в
  разделе 3 дизайна, в этом прогоне как отдельные функции не входились:
  ядро связки собрано с `-O2 -fstrict-aliasing`, они, по всей видимости,
  встроены в вызывающие.
- `call(Step\add)` читает операнд дважды (`lmx_graph_call_record_reading`, затем
  `lmx_graph_eval_explicit_call_value`), `call(Args Step\add)` — один раз.

## SHA-256 программ и сценариев

| Файл в `s0/` | SHA-256 |
| --- | --- |
| `d_all.lm2` | `4b44baffe61f122a8651e8a45bc96f508b1148b6382fd97eb25148cea6720482` |
| `d_call_one.lm2` | `25f64bf969de4fbaec9b0a40ba672eb5e840962b6165ff52abab6eb9030e3bce` |
| `d_call_two.lm2` | `92664adf5f56eea6d56e02fb259d69a56208eff052acf7b0d4bd2d1e295127ea` |
| `d_empty.lm2` | `cae2323f56ac6b2fe553a729553a0810a051160c98e05c48f986644f14cbfebc` |
| `d_row13.lm2` | `c2c88de3f59c391aeecdc57f735413b4d3f50dfcd90f536c9b19a60fd1f2e617` |
| `d_row13b.lm2` | `8c978f5d4826031dbc57d5b64a18c0bb7475114a7aacefb4f94b3c6d1cf5aa2f` |
| `d_row13c.lm2` | `12245d749b5f0c11c007cd9340548200e47b847948ec0a6d47e01003876c8ba3` |
| `d_row14.lm2` | `2ce40087782c1f4e6a12b4aac8bbbdf0175ab62f953820292c9b859fb4157160` |
| `d_row14b.lm2` | `fa3ac8ad2a6817aa6f9a5de9d537ec9b69113d3f7916ed9f680f7e798fd5bcfc` |
| `make_sources.py` | `d162f8382e38302be8cef19b907bed0b0a93df7090d5f937ce82c6c0dccbf29a` |
| `r_all.lm2` | `a0a66e6c73d1559ff1d7f4df59e11c57c401e37805376e1ebe29a11744574659` |
| `r_call_one.lm2` | `946b0a6c093982797fe78a9e76c3d3dda1907d8ef196f1fcb18dfe9c3ce75108` |
| `r_call_two.lm2` | `3e66d3c01ea6dc43b442b17aca159db74380596007a823c4e5bebe88ee745949` |
| `r_empty.lm2` | `16b65629cea3f55a9c189a26c0d1aa5ecaf90c6d4b62cba2a360fc575b7504e5` |
| `run_s0.py` | `a4d31551af2c20a133ba2867d58bd46559b10cbb152a27865d0b90455dccf7a1` |
| `selector.gdb` | `154260ad64fa44aaca796b31f60f605f14f7e8f1bf616dd80358aa57bb920128` |
| `selector_trace.py` | `68c314b815185b320eab8e1ef10a01125f74d14ab982515fa307deccb51012ae` |
