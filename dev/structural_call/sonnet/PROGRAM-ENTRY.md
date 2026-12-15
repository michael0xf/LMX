# Какой командой собирать программу из `.lm2`

Sonnet, 29 ноября 2026, по поручению `OPUS-SONNET-PROGRAM-ENTRY-20261129-11`.
Только чтение; новых сборок не было. Строки даны по ревизии `f63cf5dd5`, пути —
от `selfbuild/`. Наблюдения запусков взяты из [ROUTE-B](ROUTE-B.md) и относятся
к принятой связке `coder-p0a2f02`.

## 1. `lmxtool suite` и `bld_program_k`

- Подкоманда `suite` вызывает `fixture_suite` (`tools/lmxtool_methods.lm2:1519-1526`).
- Строка вида `runs` имеет поля `SOURCE ENTRY MODES [PARTS]` (`tools/suite.lm2:245-261`).
- `suite_runs` выполняет режим `n` без ключа и режим `f` с ключом `--walk-methods` (`tools/suite.lm2:375-382`).
- `suite_runs` вызывает `bld_program_k` с ключами `-O2 -fstrict-aliasing` и одним объектом рантайма `prod` (`tools/suite.lm2:364-365`, `:385`).
- `bld_program_k` транслирует исходник фронтендом `fe`, а не графовым инструментом (`tools/build.lm2:231-248`).
- Слова запуска фронтенда берутся из `launch.txt` рядом с ним (`tools/build.lm2:89-115`).
- В принятой связке `launch.txt` содержит `0 entry 0 --`.
- К исходнику добавляются части строки, `src/l2src/convert.lm2` и `src/l2src/primitive.lm2` стадии (`tools/build.lm2:205-206`, `:237-246`).
- L1 переводит в C `l1trans.exe` рядом с фронтендом (`tools/build.lm2:204`, `:250-255`).
- Компиляция использует `bld_cflags` с `hooks = 1` и `observe_walk = 0` (`tools/build.lm2:256-268`).
- Линковка берёт объект программы, объект рантайма, `l2_libc.o` рядом с фронтендом, библиотеки строки и `-Wl,--strip-debug` (`tools/build.lm2:269-288`).
- Запуск имеет вид `exe 0 entry N`, с `walkroot 1` для второго корня (`tools/build.lm2:296-315`).
- Оба корня идут, если в `MODES` нет цифр (`tools/suite.lm2:366-374`, `:387-396`).
- Проверка проходит, когда драйвер вышел с кодом 0 (`tools/suite.lm2:391-392`).
- Драйвер выходит с 0, когда код запуска равен `N` из `entry N` (`src/l2src/l2_driver.lm2:3366-3367`, `:3423`).

## 2. Строка `graph-check` и переименования

- `bld_graph_check` запускает интерпретатор как `graph_exe 0 entry N -- run SOURCE runs [entry]` (`tools/build.lm2:3940`, `:3974-3987`).
- Для native и forced он вызывает `emit-check`, а не `emit` (`tools/build.lm2:4018`).
- Компиляция идёт с `-O0` и `hooks = 1` (`tools/build.lm2:4050`).
- Линковка берёт объект программы, `driver.o` рантайма и `l2_libc.o` (`tools/build.lm2:4063-4068`).
- Ожидаемый код запуска бинарника равен 0 или 1 (`tools/build.lm2:3969`).
- Переименования добавляет `bld_cflags` при `hooks != 0` (`tools/build.lm2:165-166`).
- Это `main`, `lmx_root_launch`, `lmx_root_launch_tapped`, `lmx_merge_owned`, `lmx_merge_profiles_owned`, `lmx_merge_used_owned` и `lmx_service_post`.
- `main` драйвера вызывает `l2_generated_main` со словами после `--` (`src/l2src/l2_driver.lm2:3275`, `:3416`).
- Запуск корня считает только `driver_launch_full` (`src/l2src/l2_driver.lm2:3157-3175`).
- В неё ведут `driver_root_launch` и `driver_root_launch_tapped`, видимые с префиксом `l2_` (`src/l2src/l2_driver.lm2:23-24`, `:3216-3222`).
- Она отмечает построитель программы, если он равен `l2_program_build` (`src/l2src/l2_driver.lm2:3174-3175`).
- Она запускает хост с обёрткой `l2_driver_program` (`src/l2src/l2_driver.lm2:3191`).
- Обёртка считает построения (`src/l2src/l2_driver.lm2:2801`, `:2838`).
- После возврата `main` драйвер проверяет число запусков, переданный построитель, число построений и закрытие хоста (`src/l2src/l2_driver.lm2:3417-3420`).
- Обычный `emit` печатает `main`, который вызывает `lmx_root_launch` (`src/l2src/l2_graph_tool.lm2:2692`).
- Без `-Dlmx_root_launch=…` этот вызов уходит в ядро того же `driver.o` мимо обёртки.
- Поэтому ни один из четырёх счётчиков не выставляется, и драйвер сообщает `4 failed of 37` с последним `the launch closed the host` (наблюдение).

Символы объектов принятой связки, по `nm -g`:

- Объект программы из `emit` определяет `l2_generated_main`, `l2_program_build`, `l2_program_qualified_count`, `l2_program_qualified_at`, `lm_graph_root`, `lm_graph_body` и `lm_graph_file`.
- `driver.o` ждёт от программы ровно первые четыре из них.
- С переименованиями объект программы ждёт `l2_driver_root_launch`, без них — `lmx_root_launch`.
- Оба этих символа определяет `driver.o`.
- `driver.o` берёт из `l2_libc.o` символы `l1_stdout` и `l1_stderr`.
- `driver.o` содержит и `main`, и ядро.
- В каталоге рантайма стадии лежат только `driver.o` и `driver-observe.o`.

## 3. Существующие подкоманды `lmxtool`

- `suite` собирает программы только прежним путём фронтенда (раздел 1).
- `build-graph` строит сам графовый инструмент (`tools/lmxtool_methods.lm2:1568-1571`).
- `bld_graph` собирает `graph_trans` фронтендом как программу с `driver.o` (`tools/build.lm2:3678-3732`).
- `graph-check` проверяет одну строку тремя путями и сравнивает напечатанный граф с файлом ожиданий (`tools/lmxtool_methods.lm2:1580`, `tools/build.lm2:3940-4087`).
- Его бинарник строится из `emit-check`, у которого другой `main` и тестовый родитель (`src/l2src/l2_graph_tool.lm2:2624-2627`, `:2689-2690`).
- В исходниках `tools/*.lm2` единственный вызов эмиссии графового инструмента — `emit-check` на `tools/build.lm2:4018`.
- Значит, подкоманды, которая строит запускаемую программу из `.lm2` обычным `emit`, нет.
- Не хватает самой цепочки `emit` → `l1trans` → `gcc` → линковка в виде команды.
- Не хватает решения о рантайме: объекта без тестового драйвера стадия не строит.

## 4. Кто пользуется прежним путём программ (W5)

Сборка самих инструментов вызывает `bld_program_k` или `bld_program`:

- `bld_graph` — `graph_trans` (`tools/build.lm2:3724`);
- `bld_frontend_link` — `l2trans` (`tools/build.lm2:3826`);
- `bld_self` — `lmxtool` (`tools/build.lm2:4178`);
- `bld_child` — дочерний процесс самопроверки (`tools/build.lm2:620`);
- `os_walk_witness` (`tools/build.lm2:523`, `:525`).

Проверки:

- `suite_runs` (`tools/suite.lm2:385`);
- `suite_machine` — программа-владелец идёт через `suite_runs` (`tools/suite.lm2:443`);
- `suite_links` (`tools/suite.lm2:504`, `:521`);
- `suite_twins` (`tools/suite.lm2:629`);
- `suite_refuses` транслирует фронтендом и ждёт отказ (`tools/suite.lm2:537-568`);
- `gate` вызывает `fixture_suite` (`tools/suite.lm2:1191`);
- `build_generation` вызывает `fixture_suite` (`tools/suite.lm2:1463`);
- `bootstrap` вызывает `build_generation` (`tools/suite.lm2:1523`);
- `rebuild` запускает подкоманду `suite` дочерним процессом (`tools/suite.lm2:1619`).

Списки строк на `f63cf5dd5` (число строк по видам):

| Список | runs | machine | links | twins | refuses |
| --- | --- | --- | --- | --- | --- |
| `selfbuild/tests/full-suite.tsv` | 137 | 32 | 1 | 11 | 56 |
| `selfbuild/tests/smoke.tsv` | 7 | 0 | 1 | 0 | 1 |
| `selfbuild/tests/smoke-kernel225.tsv` | 7 | 0 | 1 | 0 | 1 |
| `tests/l2/suite.tsv` | 16 | 0 | 1 | 11 | 9 |
| `tests/l2/smoke.tsv` | 4 | 0 | 1 | 0 | 1 |
| `tests/l2/smoke-kernel225.tsv` | 7 | 0 | 1 | 0 | 1 |

Документы:

- `selfbuild/README.md:706-707` описывает фронтенд как программу с `driver.o` и префиксом `0 entry 0 --`.
- `to_fable2_fast_build.md:64` называет тот же префикс для hosted exe.

Не относятся к этому пути прикладные песочницы:

- `dev/application_sandboxes/check_coverage/README.md:52`, `sbcl_manifest/verify.py:63` и `dev/script_ports/sonnet/p01/port_build.py:58` транслируют машинным маршрутом `--library --machine main`.

Каталог `tools/l2/` держит отдельные копии исходников инструмента. Я не
проверял, кто их сегодня собирает.

## Предложение: наименьшая правка инструмента

Новая подкоманда
`graph-program REPO STAGE FRONTEND RUNTIME-DIR GRAPH-EXE SOURCE OUT`:

1. `GRAPH-EXE 0 entry 0 -- emit SOURCE OUT/p.lm1 native`;
2. `l1trans` рядом с `FRONTEND`, рабочий каталог `STAGE/src`;
3. `gcc -c` через `bld_cflags` с `hooks = 1`;
4. линковка `p.o`, `RUNTIME-DIR/driver.o`, `l2_libc.o` в `OUT/p-prod.exe`;
5. запись шагов и хешей в `OUT/record.txt` теми же `bld_step` и `bld_hash_note`.

Запуск остаётся отдельным: `p-prod.exe 0 entry N -- ARGS`.
`bld_graph_check` стоит перевести на те же шаги 2–4, чтобы проверки и программы
собирались одинаково.

Затрагиваемые файлы:

- `selfbuild/tools/build.lm2` — функция `bld_graph_program` рядом с `bld_graph_check`;
- `selfbuild/tools/lmxtool_methods.lm2` — разбор подкоманды и строка usage (`tools/lmxtool_methods.lm2:1629`);
- `selfbuild/inputs.sha256` — хеши изменённых файлов;
- `to_fable2_fast_build.md` — форма команды.

Графовый инструмент и ядро для самой команды не меняются.

Эта команда оставляет программу программой тестового драйвера. Три вещи она не
решает, их надо назвать в дизайне:

- Бинарник требует протокол `0 entry N` и считает несовпадение отказом.
- Программа без `send: exit` в бинарнике отказывает (`src/l2src/lmx_root.lm2:1029-1031`, пробы f2 и e4), а `run` на ней успешен.
- Обычный `emit` с именованным входом даёт бинарник, который вход не находит (проба g1; причина — гипотеза из сообщения `-07`, прогоном не проверена).

## Порядок сборки

- Правка `tools/build.lm2` требует сначала собрать новый инструмент через `build-self` (`to_fable2_fast_build.md:47-48`).
- `build-self REPO STAGE BASE FRONTEND RUNTIME-O OUT` берёт принятые фронтенд и `driver.o` (`tools/build.lm2:4092-4186`).
- Новую подкоманду исполняет уже новый `lmxtool-tool.exe`.
- Фронтенд, рантайм и графовый инструмент пересобирать не нужно, пока их исходники не менялись.
