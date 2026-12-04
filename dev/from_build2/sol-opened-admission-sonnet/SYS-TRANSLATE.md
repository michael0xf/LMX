# SOL-SONNET-SYS-TRANSLATE-WIRING-20261204-16 — карта `sys\translate(@S)` (Sonnet → codex)

План, без реализации и без сборки. Основа: `HEAD` `aa6e8fad6` плюс ваши незакоммиченные `lmx_graph_run.lm2` `baa76c0ea6cd2c23`, `l2_graph_tool.lm2` `c7d6a60cb9447a31`, `build.lm2` `273873f3f061c0c6`. Номера строк — по ним.

Договор: `next_core_tasks_v3.md` `#graph-tools`, `LMX_semantics.ru.md` (раздел `sys`): Structure → **текст L1**; обычная Structure с `l1` и `errors`; при ошибках готового L1 нет; S, инициализаторы и test не исполняются; native не устанавливается; проверки — теми же процедурами, без обязательного `check` и без повторной работы.

## Что есть

- Вход эмиттера: `lm_graph_emit_program(g, root, out_path, forced, check_root, runs, entry)` (`l2_graph_tool.lm2:3030`). Открывает пространство имён (`space_open(g, code)`), получает методы из `emit_entry_levels` → `compile_levels`, пишет в `FILE*` по `out_path`, строит `l2_program_build` (образ всего `root`) и `main`.
- Владение: `FILE` и массив `methods` — эмиттера, закрываются/освобождаются им; постоянно остаются только интернированные имена. Своя арена есть лишь у CLI-обёртки `emit_file` (3475) — для `translate` она не нужна.
- `sys`: `system_open` (`run:16295`) делает уровень с одним членом `check`; вход `system_check_entry` (16270): `work_open_data` → `system_address` → операция → `work_finish` → `call_result_value`.
- Обход проверки: `compile_from(g, target, data, body, @methods, @count, @issue_name, @diagnostic)` (7682).

## Почему нельзя позвать эмиттер как есть

1. **`root` с `parent ≠ 0` не эмитируется.** `emit_parents` (498) требует, чтобы родитель каждого узла был в карте копии; для вложенной S это ошибка → 5. Значит `root` = верх цепочки `S~parent`, а `code` = S **по адресу** — отдельный параметр вместо `file_code(root)` и строкового `entry`. Метка `code_id` для `code != root` уже есть.
2. **`main`/`lm_graph_file` запускают не S.** При `code != root` порождаемый `lm_graph_file` делает `lmx_graph_call` над корневой записью. Для вложенной S это вызов корня.
3. **Пространство имён вызывающего.** При живом обходе `space_open` возвращает «общее» (`space_push` не создаёт нового): строки объявлений S лягут в пространство вызывающего, а его строки видны эмиттеру. То же сейчас у `sys\check`. Нужно `space_push_fresh` + `receivers_open` + `space_declarations`, затем `space_pop` — так уже делает `lmx_graph_construct` (8240). Сборщик мусора помечает всю цепочку `space~prior`.
4. **Кадры вызывающего.** Свежее пространство не скрывает цепочку активаций: `select_binding` читает строки кадров раньше лексического поиска. Для `translate(@S)` имя вызывающего не должно подменить имя из контекста S. Обнулять `arena~activation` нельзя — через неё помечаются кадры. Нужен признак обхода «без кадров вызывающего». Это следует из чтения кода, прогоном не подтверждено (контроль 2).
5. **Вывод только в файл**, диагностики эмиттера — в `stderr` (5 мест: `emit_program`, `emit_call_diagnosis`, `emit_entry`).
6. **Эмиттер не в runtime.** Он в модуле инструмента, а порождаемые программы линкуют `driver.o` без него.

## Минимальный маршрут

1. Новый модуль `l2_graph_emit.lm2`: перенести эмиттерную часть — примерно строки 35–3237 и 5521–конец (≈3,4 тыс. строк). Проверено по тексту: из неё **нет вызовов** в командную часть, построитель и P0, изменяемых глобальных данных нет. CLI остаётся в `l2_graph_tool.lm2`. Без переноса пришлось бы тянуть в каждую программу P0 и построитель.
2. Разделить `emit_program`: `emit_stream(g, root, code, FILE*, install_path, forced, check_root, runs, entry, methods, count)`; прежняя функция остаётся обёрткой с `fopen`/`fclose`. Готовые `methods` передаются внутрь — без второго `compile_levels`.
3. `translate`: свежее пространство → `compile_from(S, data, body, @methods, @count, @name, @diag)` (для метода `body`/`data` берутся как в `system_check`) → при диагностике сразу `errors`, без эмиссии → иначе поток во временный файл → чтение в буфер → результат → `space_pop`, освобождение.
4. `system_open`: `sys` на два члена; общий помощник объявления вместо копии кода `check`; вход `system_translate_entry` по образцу `check_entry`. Прототип входа — через заголовок нового модуля (взаимная зависимость с `run`).
5. `install_path = 0`: `emit_native_install` уже пишет тогда `0`, путей в тексте не будет.

## `{l1, errors}`

- Сначала поставить результат в `result` (как `check_result`), потом наполнять — так он укоренён.
- `l1`: `lmx_graph_native_text(g, parent, buffer)` — настоящий `Array<Char>`, без интернирования. `lmx_graph_word` не годится: большой текст останется в таблице имён навсегда. Пустой текст даёт 0.
- `errors`: те же записи `{code, name}`, что у `check`; общий построитель списка. Отказ эмиттера без диагностики — запись с его кодом. Нет памяти / не открылся временный файл — отказ самого вызова, как у `check` (1/4), а не «ошибка S».
- Оба поля есть всегда; при ошибках `l1` пуст. Это моё предложение, документ формы не задаёт.

## ABI, инициализация, нити, очистка

- Вход — обычное соглашение `(owner, refs, nargs, dest, out, arena, code, input, result)`, `g = arena~graph_metadata`; сигнатура LMX `fn: translate (@: target) lmx`.
- Инициализация — только `system_open` (на каждый обход); отдельной регистрации не нужно.
- Всё состояние на арене вызывающей нити и в локалах. Таблица интернирования общая для процесса; её поведение между нитями я не проверял (то же касается `check`).
- Эмиссия S не исполняет и обратно в обходчик не входит, поэтому разворачивания через неё нет. Очистка на всех выходах: временный файл, буфер, `methods`, `space_pop`, карта копии.
- `libc_abi.lm1` объявляет `fread`, но не `tmpfile`/`fseek`/`ftell` — проверить, нужны ли объявления для `c.tmpfile()`. На Windows `tmpfile()` некоторых CRT требует прав на корень диска; проверить на нашей сборке, иначе свой файл во временном каталоге с удалением.
- `driver.o` — одна единица компиляции: возможны столкновения имён после переноса (не проверял).

**Побочный эффект:** обход объявлений создаёт объекты методов (`fn_make`), а тот делает `lmx_native_bind` — строку native для **временного** объекта по дескриптору объявления. Новый native не устанавливается; в свежем пространстве это повторяется на каждый вызов. Решите, считать ли это допустимым.

## Решения за вами (или автором)

1. Что такое «L1 структуры S»: целая программа (как `emit`, с образом контекста и `main`) или модуль без `main`. Наименьший перенос — программа, но тогда нужно, чтобы её вход запускал S, а не корень (п. 2 выше).
2. Образ контекста берёт **текущие** значения живого графа. Числовые адреса и ссылки вне графа `emit_pointer` воспроизвести не сможет — это должно стать записью в `errors`.
3. Имена `lm_graph_root`, `lm_graph_body`, `l2_program_build`, `main` фиксированы: два таких текста в один процесс не слинковать. Для `translate` неважно, для `compile` — важно.

## Файлы

| Файл | Изменение |
| --- | --- |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2` (новый) | эмиттер, поток, `translate`, вход |
| `…/s5/src/l2src/l2_graph_tool.lm2` | остаётся CLI; заголовок эмиттера |
| `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` | `system_open`, список ошибок, режим без кадров вызывающего |
| `…/s5/tools/build.lm2` | новый машинный модуль и его имена; список `driver` (около 3746) и `bld_driver_l2`; убрать эмиттер из имён `l2_graph_tool` |

## Контроль 1 — не исполняет, берёт S по адресу

```lmx
Observed:
    int: effects 0
    @: made 0
end: Observed

fn: produce () int
    Observed\effects := Observed\effects + 1
    return: 1
end: produce

Outer:
    int: base 40
    Target:
        int: a produce()
        int: b base + 1
    end: Target
end: Outer

Trial:
    once:
        Observed\made := sys\translate(@Outer\Target)
    end: once
end: Trial
```

Ждём: `effects 0`; `length(errors) = 0`; `length(l1) > 0`; в L1 есть имя `base` из контекста; `Outer` до и после печатается одинаково. Повтор даёт тот же текст. Под gdb: `lmx_native_install` во время вызова не срабатывает ни разу (`lmx_native_bind` — см. побочный эффект).

## Контроль 2 — контекст S, а не вызывающего; ошибка без L1

```lmx
Observed:
    int: effects 0
    @: good 0
    @: bad 0
end: Observed

fn: pick () int
    Observed\effects := Observed\effects + 1
    return: 1
end: pick

Box:
    int: item 7
end: Box

fn: need (required: int: value) int
    return: value
end: need

Cases:
    uses_outer:
        int: value pick()
    end: uses_outer
    wrong:
        int: value need(@Box)
    end: wrong
end: Cases

fn: caller (required: int: pick) int
    Observed\good := sys\translate(@Cases\uses_outer)
    return: pick
end: caller

Trial:
    run:
        int: kept caller(5)
        Observed\bad := sys\translate(@Cases\wrong)
    end: run
end: Trial
```

Ждём: `effects 0`; у `good` нет ошибок (имя `pick` из контекста S, а не `int` вызывающего); у `bad` одна запись с `code 4` и пустой `l1`; `kept = 5`; следующий обычный `pick()` после этого возвращает 1.

Запись чтения полей результата возьмите такую же, какую принимает ваш `check`-контроль (`Observed\issues := sys\check(...)`). Обе программы не запускались и не разбирались.

## Не проверено

Запись метода (а не обычной Structure) как S в эмиттере; содержимое образа при ссылках на уровень `sys`; всё перечисленное выше как «не проверял». Прогонов не было.
