# Трассы S1: откуда вызов получает имя

Sonnet, 29 ноября 2026, по поручению `OPUS-SONNET-S1-TRACES-20261129-12`.
Изменений кода и сборок не было. Запускался принятый инструмент графа
`coder-p0a402-graph02/graph_trans-prod.exe`
(SHA-256 `d1da669cb08b35edc8e97f03ce56ad89bc0abc60ff3f8bce7d618417ea99d17c`)
под gdb 11.2 в слоте `lmx-dev sandbox-build`. Строки `lmx_graph_run.lm2` даны
по копии стадии, совпадающей с деревом.

## Как снимались трассы

- Сценарий [traces/s1_trace.py](traces/s1_trace.py) ставит точки на первой инструкции функций и на адресах возврата.
- У инструмента нет отладочной информации: аргументы читаются по соглашению x64, поля структур — по смещениям из заголовков стадии.
- Командные файлы: [traces/z2.gdb](traces/z2.gdb) (имя `Lone`) и [traces/fn_below.gdb](traces/fn_below.gdb) (имя `f`).
- Команда: `gdb -nx -batch -x ФАЙЛ.gdb --args graph_trans-prod.exe 0 entry N -- run ПРОГРАММА 1 [ВХОД]`.
- В стеках ниже убраны адреса инструкций; прочие строки вывода дословные, где не сказано «сводка».
- Полные трассы лежат в `build2/sonnet-traces-20261129/` (`z2.trace.txt`, `fn_below.trace.txt`).
- Журналы слота: `build2/lmx_dev/runs/sandbox-builds/20261129-132147-3fcc99aab640` (z2) и `…-132233-34cbc959a920` (fn_below).

## Трасса 1: `independent:` над `Lone`, `Lone()` из `Main`

Программа [traces/z2_independent_empty.lm2](traces/z2_independent_empty.lm2), вход `Main`, `entry 0`:

```lmx
# z2_independent_empty: Observed\seen is 5 by the norm.
Observed:
    int: seen 0
end: Observed
independent:
    Lone:
        int: a 2
        int: b 3
        out := a + b
    end: Lone
Main:
    int: out 0
    int: a 9
    Lone()
    Observed\seen := out
```

Запуск прошёл, в графе после запуска `Observed\seen` равно 5.

Входы и строка кадра:

```text
input_next #1 returns 1: data 0x21980315890 | holder 0x2198031a6f0 at 0 slot 1 ordinal 0 formal 1 name "Lone" | declared 0x21980316d00 kind 4 head "Lone"
open_row #1 entry: from lmx_graph_work_open_parts <- lmx_graph_invoke_data_value <- lmx_graph_launch_value
open_row #1 returns 0: ROW name "Lone" | value (raw) 0x21980316d00 kind 4 head "Lone" | row\cell 0x21980316d00 row\declared 0x2198031a6f0 | frame 0xd5853fb8f0 data 0x21980315890 body 0x2198031c810 index 1 supply 1 ordinal 1
input_next #2 returns 0: data 0x21980315890
```

- `0x21980315890` — корень файла (`L2`), он же DATA запуска `Main`.
- `0x2198031a6f0` — запись `independent`.
- За весь прогон открыта одна строка кадра: `Lone`.
- Её значение — сама написанная Structure `0x21980316d00`, вид 4.
- `row\declared` указывает на запись `independent`, то есть на поле 1 DATA.
- Строку открывает `lmx_graph_work_open_parts` на `lmx_graph_run.lm2:1513`, передавая `input\formal` (1) как порядковый номер.
- `lmx_graph_input_next` даёт `Lone` входом с порядковым номером 0.

Разрешение имени при вызове:

```text
lmx_graph_select_binding #2 entry: name "Lone" scope 0x2198031c810 kind 4 head "Main"
    #1 lmx_graph_resolve_binding_context
    #2 lmx_graph_operand_read
    #3 lmx_graph_application_head
    #4 lmx_graph_eval_application_value
lmx_graph_input_row #1 entry: name "Lone" activation 0xd5853fba30 dynamic 0
lmx_graph_input_row #1 returns 0x219803387c0 (row name "Lone", row\cell 0x21980316d00)
lmx_graph_select_binding #2 returns 0x21980316d00 selected row 0x219803387c0 (row name "Lone") kind 4 head "Lone"
```

- **Имя `Lone` вызову даёт строка кадра:** `lmx_graph_input_row` из `lmx_graph_select_binding` (`lmx_graph_run.lm2:2728`).
- `lmx_graph_space_binding` для имени `Lone` не вызывался ни разу.
- `lmx_graph_space_find` для имени `Lone` каждый раз отвечал 0.
- Эти обращения к `space_find` идут из построения графа и из `lmx_graph_binding_name` при назывании полей (стеки #4, #25, #34), а не из разрешения вызываемого имени.
- `lmx_graph_lexical_binding` вызывался в прогоне дважды, оба раза для других имён.

Счётчики:

```text
calls: lmx_graph_input_next 3, lmx_graph_input_row 8, lmx_graph_lexical_binding 2, lmx_graph_select_binding 7, lmx_graph_space_binding 3, lmx_graph_space_declarations_part 13, lmx_graph_space_find 46, lmx_graph_work_open_row 1
```

- Подготовка namespace (`space_declarations_part`) вызывалась 13 раз, а `lmx_graph_space_declare` — ни разу: имя `Lone`
  она не объявляет.

## Трасса 2: `fn` в коде R0 ниже вызова

Программа [traces/fn_below.lm2](traces/fn_below.lm2), вход не задан, `entry 5`:

```lmx
# fn_below: the root code calls f above the record that declares it; the program exits with 5.
int: out 0
out := f()
fn: f () int
    return: 5
end: f
send: exit(exit_code: out; stdout: ""; stderr: "")
return
```

- С `entry 5` драйвер проходит все 42 проверки.
- Отрицательный контроль с `entry 4` отвечает `exit 5, expected 4` и `1 failed of 42`.
- Значит, вызов выше объявления получает `f` и возвращает 5.
- Корневой блок `Observed:` для наблюдения не годится: с ним тот же запуск отвечает `graph: run answered 3`.

Подготовка имени (`lmx_graph_space_declare` вызывался четыре раза для одной записи `fn`; сводка стеков):

```text
space_declare #1 <- space_declarations_part <- lmx_graph_construct <- lm_graph_build_root
space_declare #2 <- space_declarations_part <- lmx_graph_preflight_body <- lmx_graph_preflight_scope <- lmx_graph_preflight <- lm_graph_build_root
space_declare #3 <- space_declarations_part <- lmx_graph_space_open <- lmx_graph_call <- lm_graph_run_file
space_declare #4 <- space_declarations_part <- lmx_graph_work_open_parts <- lmx_graph_work_open_data <- lmx_graph_run <- lmx_graph_call
```

- Первые два вызова идут при построении, третий и четвёртый — при запуске.

Разрешение имени, первое обращение:

```text
lmx_graph_select_binding #1 entry: name "f" scope 0x20fa2c84870 kind 4 head "L2"
    #1 lmx_graph_work_capture_context
    #2 lmx_graph_input_take
    #3 lmx_graph_operand_read
    #4 lmx_graph_application_head
lmx_graph_input_row #1 returns 0x0
lmx_graph_space_binding #2 entry: name "f" scope 0x0 kind - head 0
lmx_graph_space_binding #2 returns 0x0
lmx_graph_space_binding #3 entry: name "f" scope 0x20fa2c84870 kind 4 head "L2"
    #1 lmx_graph_work_method_scope
    #2 lmx_graph_select_binding
lmx_graph_space_find #21 returns 0x20fa2ca8d60 kind 4 head "f"
lmx_graph_select_binding #1 returns 0x20fa2ca8d60 selected row 0x0 kind 4 head "f"
```

- **Имя `f` вызову даёт подготовленный namespace блока:** `lmx_graph_select_binding` → `lmx_graph_work_method_scope` (`:2809`) → `lmx_graph_space_binding` (`:691`) → `lmx_graph_space_find` (`:657`).
- Fable ожидал путь через `space_declarations` и `space_find`/`space_binding`; трасса идёт через `space_binding`.
- `space_find` из лексического поиска (`:2886`) в этом разрешении не участвует.
- Перед этим `space_binding` с DATA, равной 0 (у R0 данных нет), отвечает 0.
- **`lmx_graph_lexical_binding` в этом прогоне не вызывался ни разу**, поэтому условие `current != launched` (`:2871`) для кода R0 здесь не достигается.

Второе обращение того же вызова:

```text
lmx_graph_select_binding #2 entry: name "f" scope 0x20fa2c84870 kind 4 head "L2"
    #1 lmx_graph_resolve_binding_context
lmx_graph_input_row #2 returns 0x20fa2c969e8 (row name "f", row\cell 0x20fa2ca8d60)
lmx_graph_select_binding #2 returns 0x20fa2ca8d60 selected row 0x20fa2c969e8 (row name "f")
```

- После первого выбора `lmx_graph_work_capture_context` создаёт строку кадра с именем `f`.
- Второе обращение берёт имя уже из этой строки.
- `lmx_graph_work_open_row` в этом прогоне не вызывался: строка `f` создана захватом, а не открытием входов.

Счётчики:

```text
calls: lmx_graph_input_next 1, lmx_graph_input_row 3, lmx_graph_select_binding 3, lmx_graph_space_binding 3, lmx_graph_space_declarations_part 23, lmx_graph_space_declare 4, lmx_graph_space_find 22
```

## Две трассы рядом

| | `Lone` под `independent:` | `fn: f` ниже вызова |
| --- | --- | --- |
| Кто объявляет имя | проход входов DATA (`input_next` → `open_row`) | подготовка namespace (`space_declarations` → `space_declare`) |
| Кто отдаёт имя вызову | строка кадра (`input_row`) | namespace блока (`work_method_scope` → `space_binding` → `space_find`) |
| `lexical_binding` для этого имени | не вызывался | не вызывался |
