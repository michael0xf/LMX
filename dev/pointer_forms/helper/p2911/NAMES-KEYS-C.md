# NAMES-KEYS-C — головы: классификация точной (backquoted) головы (CODER-HELPER-S2-NAMES-KEYS-20261204-S2)

helper, 4 декабря 2026. Раздел C запроса CODER-HELPER-S2-NAMES-KEYS-20261204-S2. Прогоны — на кандидате
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` через
`dev/pointer_forms/coder/p2911/run_programs.py`; логи — `dev/pointer_forms/helper/p2911/names-cases/nc-*.log`,
пробы — `dev/pointer_forms/helper/p2911/probes/names/cases/nc_*.lm3`. Действующие копии проверены
`shadow_check.py` на `build2/opus-lw/strings-check/tree-win` и `tree-linux`: все пять источников ниже — SAME
(shadowed: 0) на обоих деревьях.

## Ответ на вопрос

**Классификация — по байтам ВМЕСТЕ с кавычками (как записано, без снятия).** `lm_p0_head_is_call` передаёт
голову как есть (диапазон токена; у точного токена обе внешние кавычки внутри диапазона), и
`lmx_language_call_word` сравнивает все n байт с списками слов. Три байта `` `if` `` (60 69 66 60) не равны
двум байтам `if` (69 66) ни по длине, ни по содержанию → не слово вызова. Простота головы определяется
`lm_p0_head_is_simple_word`: целый точный токен — kind 3, простой — значит тоже «simple word» → DECLARATION.

## Таблица фактов

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Голова передаётся как записано: `head_size := target\as\frame\head\length`, данные и длина токена без снятия кавычек | dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:595-603 (`lm_p0_head_is_call`; передача :599-602) | sonnet/src (SAME tree-win и tree-linux) | чтение + shadow_check |
| Точный токен — base: ветка `` text[i] = 96 && (i = 0 || text[i-1] = 92) `` → `lm_p0_skip_exact`; `exact := (i = 0)`; хвост после кавычки не словный | dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:548-555 (`lm_p0_split_base`) | sonnet/src | чтение |
| Целый точный токен → `kind := 3`; `lm_p0_head_is_simple_word` возвращает 1 при `count = 0 && (kind = 1 || kind = 3)` | dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:567-568, 583-589 | sonnet/src | чтение |
| Сравнение со словами языка — по всем n байтам: `if: at - start = n && c.memcmp(words + start, text, n) = 0` | dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2:38 (список :16 `lmx_language_receiver_words`; fn :22-66) | sonnet/s5 (SAME оба дерева) | чтение + shadow_check |
| Те же полнобайтовые сравнения для C-имён и имён примитивного профиля | dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2:49, :61 | sonnet/s5 | чтение |
| Строитель снимает кавычки: `` `x` `` → `lmx_graph_intern(bytes + 1, size - 2)`; без пары внутри — короткий путь; «`x` and x are one name» | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:1085-1116 (`lm_graph_name_bytes`; ветка :1093-1100, комментарий :1118, вход `lm_graph_p0_name_word` :1119-1123) | sonnet/s5 | чтение |
| Все имена строительства идут через `lm_graph_p0_name_word` (головы :1164, :1855, :1873; метки :359; цели `end` :1186) | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:359, 1051, 1164, 1186, 1268, 1345, 1826-1873 | sonnet/s5 | grep |
| Refusal головы, сводящейся к `node` (в том числе backquoted): `head := lm_graph_p0_name_word(head_text); if: head = state\w_node return: 0` — «node is bound by no form, in a quoted spelling too» | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:1164-1166 (комментарий :1141-1143, `lm_graph_frame_admitted` :1150-1192) | sonnet/s5 | чтение + прогон nc_node (build-2) |

## Прогоны (пробы nc_*, инструмент coder-ptrfix01; «P0 и run отвечают сегодня» — приёмочная строка 6)

Каждая проба объявляет запись с точной головой и читает её собственным ключом; маршрут `Case\run` (решающий)
и маршрут `--entry none` (по тексту запроса; на нём отказывает и контроль — см. «Непроверяемое»).

| проба | запись | ответ P0/строительства | ответ run | наблюдение |
| --- | --- | --- | --- | --- |
| nc_node.lm3 | `` `node`: `` в DATA Case + чтение `` `node`\probe `` | build-2 (оба маршрута; графа нет — строительство отказало) | — | nc_node.log; отказ = frame_admitted :1165 (кавычки сняты → `node`) |
| nc_cast.lm3 | `` `cast`: `` + чтение `` `cast`\probe `` | 0; ребёнок в графе как `cast: (int probe 7)` (кавычек нет) | run-3, seen 0 | nc_cast.log; чтение не находит имя: поле с головой-словом языка имени не даёт — lmx_graph_run.lm2:5042-5043 (`lmx_graph_binding_name`) |
| nc_if.lm3 | `` `if`: `` + чтение `` `if`\probe `` | 0; в графе `if: (int probe 7)` | run-3, seen 0 | nc_if.log; тот же механизм :5042-5043 |
| nc_plain.lm3 | контроль: `outer:` + чтение `outer\probe` | 0 | 0, seen 7 | nc_plain.log — форма пробы корректна |
| nc_node_code.lm3 | `` `node`: probe 7 `` как заявление в CODE | build-2 (оба маршрута) | — | nc_node_code.log |

Байты токена на входе P0 (что обе внешние кавычки внутри диапазона, внутренняя пара — два байта) — в выводах
рабочего A: `dev/pointer_forms/helper/p2911/names-cases/na-p0-*.txt`, `na-p0nodes-*.txt` (например
na-p0-na_exact_x.txt: atom "`x`" — токен с кавычками; na-p0-na_plain.txt: atom "x").

## Норма и расхождение

Норма: docs/spec/LMX_grammar.ru.md:123 «Токены `x` и `` `x` `` обозначают разные имена», :131 «Токен
`` `node` `` даёт отдельный ключ»; docs/spec/LMX_semantics.ru.md:323 (ключ `` `x` `` = `60 78 60`), :351
(«Токен `` `node` `` задаёт свой ключ в допустимой пользовательской позиции»); приёмочная строка 6
(projects/graph-input.md:29) — «Объявление `` `node` `` … читается по собственному ключу».

Наблюдаемое сегодня: P0 делит головы по полным байтам (шаг 1 корректен по норме), но строитель схлопывает
`` `x` `` и `x` в один канонический ключ (l2_graph_build.lm2:1093-1100), поэтому в чистом графе два ключа
неразличимы; запись `` `node` `` отказана вовсе (build-2); записи `` `cast` ``/`` `if` `` строятся, но не
читаются по имени (run-3), потому что после схлопывания поле неотличимо от слова языка и имени не даёт
(lmx_graph_run.lm2:5042-5043). Проверка 6 сегодня не выполняется ни в одной точке.

## Непроверяемое / оговорки

- Маршрут `--entry none` (как в тексте запроса) отвечает 3 даже на контроль nc_plain (nc_plain.log, раздел
  out-c): корневой запуск отказывает до присваивания. Решающие ответы сняты на штатном маршруте контроля
  `Case\run`; оба маршрута записаны в каждый nc-*.log.
- Внутренняя причина run-3 для `` `cast` ``/`` `if` `` названа по коду (lmx_graph_run.lm2:5042-5043 —
  `lmx_graph_language_word(state, head) != 0 || c.lmx_graph_language_receiver(head) != 0 → return 0` в
  `lmx_graph_binding_name`, имя поля не образуется); диагностического текста прогон не даёт — только код 3.
