# Проверки по передаче Fable — 6 декабря 2026

Исполнитель: Opus. Поручение `FABLE-OPUS-HANDOVER-20261206-01` от fable_pc: O1–O3 и добавленное O4. Это проверки, а не
работа по [рабочему плану](../../../work_plan.md). Выходы прогонов лежат в `build2/opus-probes/bootstrap-20261206/` и в git
не входят.

## O1. Проверки документов на HEAD 119c1bad4

| Проверка | Итог |
| --- | --- |
| `python tools/check_docs.py` | rc 0: `OK: 38 paired semantic chapters, 14 satisfies cases, both source snapshots; 33 paired grammar sections, 37 verbatim source excerpts, 615 imported files, links, exact semantic opening; line endings LF in the index for all 57944 tracked files` |
| `python tools/build_semantics.py --check` | rc 0: `Verified 38 paired semantic chapters, 14 satisfies cases and both verbatim source snapshots.` |
| `python docs/spec/tools/verify_documentation.py` | rc 0: `"status": "PASS"`, `error_count 0` (md 655, lmx_listings 2668, lm3 520, lmx 135) |
| `tools/lmx_dev/native/verify.py build2/lmx_dev/native/lmx-dev.exe` | rc 0: `Live config: 623 spec lookups, 100 catalogue rules matched Markdown; status with 18 closures.` `Isolated config: closed, busy, permitted, scoped, changed, expired and missing all match.` |

Два новых правила каталога прочитаны через MCP `get_spec_rule` на HEAD 119c1bad4. Текст ответа сверен с Markdown: SHA-256
строк раздела (с переводом строки в конце каждой) равен `sectionHash` ответа.

| Правило | Источник | Строки | `sectionHash` | Совпало |
| --- | --- | --- | --- | --- |
| `plan.author_answers` | `work_plan.md#author-answers-20261206` | 52–103 | `588de189…f218` | да |
| `kernel.base_bring_up` | `docs/spec/CORE.md#base-bring-up` | 146–169 | `d4797152…bdaa2` | да |

Первый прогон четырёх проверок шёл на 46dd570e8, пока в рабочее дерево приходил 119c1bad4. Сверка двух серверов в нём
остановилась на `get_spec_rule {"topic": "ссылка вперёд"}`: у ответов разный `specRevision` (`84d534f3…` у Python,
`e43db5a3…` у L2), раздел и `sectionHash` одинаковые. Повтор на 119c1bad4 при неизменном дереве — строка выше.

## O2. Повтор пробы затравки

Интерпретатор `build2/opus-lw/stage-win-s5-19/opus-win-s5-19-graph02/graph_trans-prod.exe` (SHA-256 `f0b01294f06d3563…`),
запуск из каталога стадии: `graph_trans-prod.exe 0 entry 0 -- run ФАЙЛ 1 'probe\run'`. Ответ — число в строке
`graph: run answered N` (нет строки — 0), значения — запись `Seen` в графе после прогона.

| Ступень | Ответ | `Seen` | По таблице отчёта |
| --- | --- | --- | --- |
| p01 | 0 | `sum 5`, `product 20`, `named 13` | совпало |
| p02 | 3 | `fits 3`, `full -1`, `later 0` | совпало |
| p03 | 0 | `inside 1521`, `outside 2` | совпало |
| p04 | 0 | `kept 120`, `shared 1` | совпало |
| p05 | 3 | `total 0` | совпало |
| p06 | 0 | `sum 100`, `last 41` | совпало |
| p07 | 4 | `length 0`, `letters 0` | совпало |
| p08 | 5 | `by_body 5`, `by_name 0` | совпало |
| p09 | 3 | `length 0` | совпало |
| p10 | 0 | `total 200000`, `calls 20000` | совпало |
| p11 | 0 | `read 1` | совпало |
| p12 | 0 | `frame 5`, `graph 1`, `written 8` | совпало |
| p13 | 0 | `value 14`, `ticks 1` | совпало |
| p14 | 0 | `result 2` | совпало |

Расхождений в ответах и значениях нет. Время p10 — 23,2 с против 15,5 с отчёта; в это время на машине шли проверки
документов O1, поэтому замер не чистый.

## O3. Ступени p01, p09, p10 через прежнюю цепочку

Цепочка та же, что у нативного режима широкого набора (`record.txt` его строк), на продуктах `win-s5-19`:

1. `graph_trans-prod.exe 0 entry 0 -- emit ФАЙЛ p.lm1 native 1 'probe\run'`;
2. `opus-win-s5-19-feh01/l1trans.exe p.lm1 p.c` из `stage-win-s5-19/src` (SHA-256 `5e0933b483cd44d9…`);
3. `gcc -std=c99 -O0 …` с флагами и `-D` широкого набора, `-I stage-win-s5-19/headers`;
4. компоновка с `opus-win-s5-19-rt02/driver.o` (`5013f61052b24faf…`) и `opus-win-s5-19-feh01/l2_libc.o` (`af9fdae33655f8e6…`);
5. запуск `p-prod.exe 0 entry 1` из каталога стадии.

Шаги шли под `machine.lock.d`, как части широкого набора; замок снят после сборки.

| Ступень | Собрана | Ответ процесса | Что напечатано | `Seen` | Время |
| --- | --- | --- | --- | --- | --- |
| p01 | да, все пять шагов rc 0 | 0 | граф до прогона; `graph: entry probe\run is not found or is not a Structure body`; `lmx: R0 was stopped: its turn failed` | граф после прогона не напечатан; до прогона `sum 0`, `product 0`, `named 0` | 75 мс |
| p09 | да | 0 | то же | до прогона `length 0` | 90 мс |
| p10 | да | 0 | то же | до прогона `total 0`, `calls 0` | 81 мс |

Собранные программы не исполнили ни одного метода. Вход `probe\run` они отвергают до исполнения, а код процесса при
этом 0. Сравнить время p10 с 15,5 с интерпретатора поэтому нельзя: 81 мс — это построение графа и отказ входа.

Утверждение отчёта о выпуске подтверждено по сгенерированному L1. В `p.lm1` всех трёх ступеней функции одни и те же:
`l2_program_qualified_count`, `l2_program_qualified_at`, `lm_graph_entry`, `lm_graph_root`, `lm_graph_body`,
`lm_graph_file`, `l2_program_build`, `main`. Методы групп лежат записями графа: `lmx_graph_name(…, "add", 3U)` и
`"mul"` в p01, `"spin"`, `"one"`, `"calls"` в p10. Дверь в p09 — имя графа `lmx_graph_name(l2_g, l2_gv15, "c.strlen", 8U)`.
Отказ входа выдаёт `lm_graph_entry` того же L1. Каждый из двух шагов пути, к `probe` и к `run`, ставит 3, если
`lmx_graph_application_head` не находит имя или `lmx_graph_method(l2_g, l2_ex) != 0`. Какой шаг отказал, по выводу не
видно; интерпретатор с тем же входом исполняет эти программы (O2).

## O4. Какие операции `lmx-dev` принимают формы первой сборки

Первая попытка (до полудня): **unavailable/notRun**, окно компилятора было закрыто, permit не открывался.

Повтор после правила автора об окне ([общие правила](../../../AGENT_RULES.md#compiler-window)). Окно открыто на
600 секунд с причиной `O4 handover: do the service checks accept the first-build forms (p01, p09: syntax, static,
translate)` для связок `accepted` и `hosted-static-21-7`; после шести проверок закрыто командой `close-window`.

| Файл | Операция | Связка | Итог | Сообщение отказа |
| --- | --- | --- | --- | --- |
| p01_group_call.lm2 | `check:syntax` | `accepted` | passed, `P0 syntax` | — |
| p09_c_door.lm2 | `check:syntax` | `accepted` | passed, `P0 syntax` | — |
| p01_group_call.lm2 | `check:translate` | `accepted` | rejected | 10:13 `return with a value in a callable that returns nothing` |
| p09_c_door.lm2 | `check:translate` | `accepted` | rejected | 8:17 `length is a word of the language: a program cannot bind it` |
| p01_group_call.lm2 | `check:static` | `hosted-static-21-7` | rejected | 10:13 `return with a value in a callable that returns nothing` |
| p09_c_door.lm2 | `check:static` | `hosted-static-21-7` | rejected | 8:17 `length is a word of the language: a program cannot bind it` |

Связки: `accepted` — `03cb584f…`, принятая ревизия `cb7a8798…`; `hosted-static-21-7` — `cf10a40d…`, ревизия
`d6341b65…`, стадия сверена по манифесту (336 файлов, без изменений). Расписки — `build2/lmx_dev/runs/20261206-0836*` и
`20261206-0837*`.

Что это значит, по фактам.

- Разбор P0 принимает обе программы в формах первой сборки.
- Перевод и статическая проверка отказывают p01 на строке 10, `return: int` в DATA группы `a_b`: принятый frontend
  считает её возвратом значения из вызываемого без результата. Действующая норма описывает результат в DATA
  ([L2, результат в DATA](../../../docs/spec/L2_spec_ru.md#return-in-data)).
- p09 отказ получает на строке 8, `size_t: length 0U`: принятый frontend не даёт программе связать имя `length`,
  слово языка (метод `length(S)`, [семантика](../../../docs/spec/LMX_semantics.en.md#parent-receiver)). Прежний
  интерпретатор (O2) это объявление принимает. То же имя поля стоит в p07. Вопрос к пробе, не к службе: называть ли
  поле наблюдения иначе.
