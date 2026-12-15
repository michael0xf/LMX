# SOL-SONNET-EMITTER-BUILD-20261204-17 — подключение `l2_graph_emit` в сборку s5 (Sonnet → codex)

База: `build.lm2` `273873f3f061c0c6` → `ae7eadd24d0690b1`. `build.patch` (SHA-256 `e5e62ef68236bc13`): `git apply --check` и `check_dedent` 0. **Ничего не собирал.** Отслеживаемые файлы не менял.

## Что делает патч (только `build.lm2`)

1. `bld_kernel_l2`: машинный модуль `l2_graph_emit` сразу после `lmx_graph_run`, 4 экспорта (`lm_graph_emit_program`, `lm_graph_translate_body`, `lm_graph_emit_quoted_bytes`, `lm_graph_dump_text`), **header 0**.
2. `decl_driver_carrier`: `predef: "l2src/l2_graph_emit.lm1"` после `lmx_source_names.lm1` — эмиттер попадает в `driver.o` и `driver-observe.o`.
3. `bld_graph`: у `l2_graph_tool` остаются `lm_graph_main` и `lm_graph_run_file` (было 3 имени, стало 2).

`graph_trans` и хостовый фронтенд уже линкуют `rt/driver.o` — отдельных объектов не нужно. `tools/graph_trans.lm2` **не должен** делать `predef` `l2_graph_emit.lm1`, иначе определения задвоятся при линковке.

## Что нужно от вас вместе с патчем

1. `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.h.lm1` — черновик `l2_graph_emit.h.lm1.proposed` (три существующих экспорта по вашим сигнатурам; не транслировался). Прототип `lm_graph_translate_body` добавить вместе с определением.
2. Две строки из `NEW-FILES.lines` дописать в `dev/pointer_forms/sonnet/s5/NEW-FILES.txt`. **Без этого `overlay_tree.py` отвергает новый файл** (`not in inputs.sha256`).
3. `lmx_graph_run.lm2`: `predef: "l2src/l2_graph_emit.h.lm1"`, если runtime зовёт `translate_body`. Без прототипа сборка драйвера остановится на `-Werror=implicit-function-declaration`.
4. `lm_graph_translate_body` должен быть определён до сборки: имя уже в списке экспортов (реакцию фронтенда на имя без определения я не проверял).

## Почему header 0 и ручной заголовок

`lmx_graph_run` транслируется раньше эмиттера, а заголовка нового модуля нет в базовой стадии — сгенерированный (header 1) появился бы слишком поздно. Переставить эмиттер вперёд тоже нельзя: он делает `predef` `lmx_graph_run.h.lm1`, и до трансляции run там старый заголовок из базовой стадии. Образец уже есть: `lmx_graph_copy_owned` — header 0, ручной `.h.lm1`, и сам модуль делает на него `predef`. Расхождение прототипа с определением даст ошибку компиляции драйвера (оба в одной единице).

## Одна единица компиляции драйвера

- Имена: 85 функций вашего `l2_graph_emit.lm2` сравнены с L1 21 модуля (16 модулей драйвера, `l2_driver`, построитель, retype, оба модуля фронтенда) из стадии `sol-selected-admission-20261203-200541` — **совпадений 0**, дублей с `l2_graph_tool` тоже нет. Стадия старше ваших последних правок runtime.
- Зависимости: `predef` эмиттера — arena, types, graph, graph_run, source_names, copy_owned, libc_abi. P0, построителя и retype нет; новых зависимостей фронтенд не получает, кроме самого кода в `driver.o`.
- Вызовы эмиттера из CLI в вашем снимке — ровно `emit_program`, `emit_quoted_bytes`, `dump_text`; обратных нет.
- Неэкспортированные функции `lmx_graph_run` из эмиттера в этой единице видны (в старой стадии они не `static`, прототипы стоят в `.lm1`) — поэтому эмиттер должен идти после `lmx_graph_run.lm1`. Для функций, которые `translate_body` берёт из run (`compile_from`, `receivers_open`, `check_result`, `system_address`; `native_text` из `lmx_graph`), в списках экспортов имён сейчас нет — если понадобится вызов не из `driver.o`, добавить.
- Эмиттер раньше собирался только с `-O0` в `graph_trans`; теперь ещё `-O2 -fstrict-aliasing`. Фатальны только прежние четыре `-Werror=…`.

## Сборка

Новый производственный файл и правка `build.lm2` — быстрый вариант не подойдёт: нужна полная сборка (`quick_s5.py` сам должен выбрать полную цепочку, это из чтения, не из прогона).
