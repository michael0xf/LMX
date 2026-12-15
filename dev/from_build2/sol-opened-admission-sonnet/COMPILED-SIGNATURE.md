# SOL-SONNET-COMPILED-SIGNATURE-20261204-19 — пара entry + контракт (шаг 404; Sonnet → Codex)

Только чтение, без сборки и без правок общих файлов. `HEAD` `f918f8f16`. Номера строк: `lmx_graph_run` и `l2_graph_emit` — из `HEAD`; `lmx_call`, `lmx_walk_values`, `lmx_implements`, `lmx_graph`, старый фронтенд — из стадии `stage-s5-sys-translate-20261204-022546`.

## Что есть

- Дескриптор (`lmx_graph_native_descriptor`): D → V → X, у варианта слот 0 — signature, слот 1 — запись `LmxPrimitive {fn, signature, owner}`.
- **Signature сегодня не формирует никто:** все `lmx_native_install` передают 0 (в том числе `lm_graph_emit_native_install`, `emit:2855`, и старый фронтенд, `l2_frontend_emit:20386`).
- `lmx_native_entry` (`lmx_call:154`) возвращает только `fn`; ширину результата каждый вызывающий выводит отдельно из живого графа.
- Готовый образец — ветвь PRIM обходчика `lmx_walk_prim` (`walk_values:9386`): **одна запись** → `lmx_callable_headers_at(arena, record~signature, 0, 1)` → `lmx_callable_entry(returns, 0)` → `lmx_walk_result_dest(arena, witness)` → `record~fn`.

## Форма и reader

Signature — Structure `{args, returns}`; каждый заголовок — ряд записей из 2–4 полей `[declared, physical, …]`, `physical` — типизированная ячейка-свидетель. Читать **физически**: `headers_at(0, 1)` + `lmx_callable_entry`. Не `lmx_callable_headers` и не `lmx_callable_source_entry`: это SOURCE-проекция FN. Получателя в args не добавлять.

## Producer

`l2_graph_emit`: перед `lm_graph_emit_native_install` (из `emit_methods:2916` и прочих мест установки) порождать в `l2_program_build` построение signature из **того же метода, что транслируется** (`current`): по записи на физическое место формала, в returns 0 или 1 запись. Типы — константы трансляции (тем же `emit_type_reference`), а не чтение `code` во время исполнения. Заменить второй `0` в тексте установки. Где построить нечем (Structure-результат, модель) — оставить 0: это прежнее поведение, не «универсальная сигнатура».

## Где держать выбранную пару

- Новая `lmx_native_select(arena, code, @record, @descriptor)` в `lmx_call`: **одно** чтение таблицы и `variants[0]` (C9); `lmx_native_entry` остаётся обёрткой над ней.
- Держать `descriptor` в execution roots до конца вызова: `lmx_gc_mark_native` (`gc_graph:409`) удерживает только текущий дескриптор ключа, после перепривязки старый вариант с signature недостижим. Signature стоит и в слоте 0 варианта, поэтому достижима через дескриптор.
- Выбирать **до** связывания actual: в `eval_call_value` (`run:10403`) раньше `bind_call` и `read_actual_value`, а не в `invoke_selected`. Actual выполняют произвольный код.
- Дальше передавать `record` параметром: вариант `lmx_call_prim_values_origins`, принимающий выбранную запись.

## `place_spec`

- Статический `l2_cpt` дают только split-методы старого фронтенда: `lmx_source_places_set` (`l2_frontend_emit:7919`), строка по адресу `code`. У графового эмиттера его нет.
- Прикладывать к варианту при установке: поле записи `LmxPrimitive` (у PRIM обходчика остаётся 0) или отдельный слот варианта с типизированной ячейкой. Поле проще: читается той же записью. Все места, где `LmxPrimitive` берётся без обнуления, я не проверял.
- Передавать явным аргументом в `lmx_implements_call_places_open` (`implements:4880`; сейчас сам берёт `lmx_source_places(code)`) до допуска DATA. Для графового пути вызывающий — `lmx_call_launch` (`walk_values:11133`).
- `spec = 0` у выбранного native — пустые требования, **не** переход в `else` (сопоставление имён по живым полям) и не `source_places(code)`. Что тогда должно лежать в `root_slots`, из чтения не ясно.

## Где пара может разойтись

| Место | Что происходит |
| --- | --- |
| `invoke_selected` `run:10203` → `:10214` | `native_entry != 0` проверяется, затем `call_prim_values` ищет entry **ещё раз**; dest — по живому `result` |
| `lmx_graph_call` `run:11969` → `lmx_call0_mode` `call:593` | второй поиск; dest — фиксированный `int` |
| `lmx_walk_dispatch_values` `walk:7610` | `rtype` вычислен раньше вызывающим (`call_in` ~9139–9337, `launch_in` ~9130) из живого заголовка или контракта; entry ищется здесь |
| `lmx_call_launch` `walk:11089` | dest по witness **контракта места вызова** (`launch_result`), entry — по таблице: Consumer подменяет ABI callee |
| `lmx_call_prim_values_origins` `call:645` | всегда ищет сам |
| `lmx_graph_work_open_data` `run:2895`, зовётся из порождённого входа (`emit` ~2891, ~3157) | **сам вход** заново берёт слово результата из живого `method_return` / DATA: после изменения `return` тело приведёт значение к новому типу, даже если dest выбран по старой signature |
| `eval_call_value`, и в порождённом коде `emit_call_selected:577` | связывание и допуск по живым формалам до любого выбора |

Последние две строки в пункте плана не названы: без них перенос dest не закрывает «ABI не перечитывается из code».

## Минимальный вертикальный срез

Один случай: метод со скалярными формалами и скалярным результатом, установленный графовым producer, вызываемый из `eval_call_value`.

1. Эмиттер строит signature и передаёт в install; в порождённом входе кадр открывается словом результата, **зашитым при трансляции** (через `work_open_parts`), а не `work_open_data`.
2. `lmx_native_select` + удержание дескриптора.
3. `eval_call_value`: выбрать пару → при `signature != 0` число и типы мест взять из args → связать и допустить → dest по witness returns → вызвать `record~fn` без второго поиска → привести **значение** результата по живому приёму вызывающего.
4. `signature = 0` — весь прежний путь без изменений.

Следующими срезами: `dispatch_values`, `call_launch` (там же `spec`), `lmx_graph_call`/`call0`, известные C-вызовы порождённого кода. Снятие reset — только после них.

## Сверка

- **Структурный вызов с результатом.** `run:10203` пускает обычную Structure в native только без результата (`result = 0 && result_description = 0` или это метод). Не расширять в этом срезе.
- **FN/C9.** Выбирается один вариант `variants[0]`; SOURCE-проекция остаётся у FN-адаптера.
- **Существующий PRIM** читает запись из самой цели, а не из таблицы call — срез его не затрагивает (при новом поле записи: нулём).
- **Ширина записи.** Эпилог графового входа (`lmx_call_result_value`) пишет по типу пула dest, то есть ширину даёт тот, кто выделил dest. Фиксированная ширина из плана — свойство C-trampoline старого фронтенда; его я здесь не перечитывал.

## Приёмка

Скомпилировать `fn … size_t`, затем записать живой `return` → `int` без компиляции: старый вход получает dest ширины `size_t`, значение приходит вызывающему, соседние байты целы; под gdb — один поиск таблицы на вызов. После явной компиляции и `endturn` выбирается новый вариант; `endturn` без компиляции signature не меняет.
