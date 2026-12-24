# Пробы пробелов передачи тела через `@:` (haiku, iterate, 24 декабря 2026)

`table.tsv` содержит восемь строк (gap1…gap4, варианты a и b). Все восемь получены на одной основе: seed-копия переводчика коммита c3282ae20 (раздел «Основа»).

## Итоги

- Базовые (a) все четыре работают сами по себе: перевод 0, сборка 0, код выхода 0. Ни одна базовая программа не падает.
- gap1-b: отказ переводчика `a form is not written yet: declaration item` (код 15), место `in Gap1B\run`.
- gap2-b: переводчик принял программу (0), но сгенерированный C не собирается: `'values' undeclared` в функции `l_Gap2B_lm_piece_1_p_50a13f1bf1b3d6a3` (строка C 8663 у seed-копии, 81698 у исходного переводчика). Это дефект генерации C, а не отказ переводчика.
- gap3-b: отказ `the call gives more actuals than the method has inputs 1` (код 11), затем L1Unit: `a cast TYPE that is not one system TYPE name is not written in this slice`, место `at the name cast`. Текст отказа не говорит о числе мест; см. оговорку ниже.
- gap4-b: отказ `a form is not written yet: a piece at a call that is no statement of its own, or more than four pieces at one call (slice 1) 1` (код 15), место `in Gap4B\run`.

## Основа: какой переводчик

1. Общий переводчик `/home/mtk/k3-tool/lmx` с COMMIT c3282ae20 до 10:00:38: sha256 (первые 16 символов) `0b3a39dcc81ca5d8` (лог job2 в 09:44:21; mtime файла 08:17). Строки gap1-a…gap3-b получены на нём (09:58 – 10:00:08).
2. В 10:00:38 файлы общего переводчика заменены сборкой COMMIT `4bc257d23` (sha `8eba3951b3cd77f9`). Кто заменил, не выяснено; в журнале комнаты за 10:00:36 есть запуск `mtk … step1/li.sh`.
3. gap4-a и gap4-b на общем переводчике не запускались: проверка COMMIT в `run_one.sh` остановила их в 10:02:42 и 10:03:04 (код 2, журнал комнаты).
4. Seed-копия: `build_seed_tool.sh` собирает `lmx` из `seed/linux/lmx.c` и `lmx.lmx` коммита c3282ae20 (флаги из `seed/linux/lmx.build`, libatomic файлом) в `/tmp/k3-haiku-iterate/seedtool-c3282ae20/`. sha256 `80c53e5cde7351e3`. Побайтно не равна исходному бинарнику.
5. Все восемь строк `table.tsv` взяты с seed-копии, чтобы основа была одна. Сверка с исходным прогоном ниже.

### Сверка исходов: исходный переводчик и seed-копия

| id | исходный переводчик | seed-копия |
| --- | --- | --- |
| gap1-a | 0 / 0 / 0 | 0 / 0 / 0 |
| gap1-b | 15, declaration item | то же |
| gap2-a | 0 / 0 / 0 | то же |
| gap2-b | 0, tcc `'values' undeclared`, lmx.c:81698 | то же, lmx.c:8663, та же функция |
| gap3-a | 0 / 0 / 0 | то же |
| gap3-b | 11, more actuals than the method has inputs 1 | то же |
| gap4-a | не запускалась (проверка COMMIT) | 0 / 0 / 0 |
| gap4-b | не запускалась (проверка COMMIT) | 15, piece at a call that is no statement |

Контроль `piece_call.lm2` из архива (строка приёмки, ожидаемый выход 0): исходный переводчик 0 / 0 / 0 (`logs/control-piece_call-095801`); seed-копия 0 / 0 / 0 (`logs/control-piece_call-102612`). Текст программы `lmx.lmx` у обоих одинаковый побайтно (4010911 байт); `tool.err` пустой в обоих.

## Оговорки

- Продукт C у seed-копии другой: `lmx.c` для piece_call 2303509 байт против 4307208 у исходного, различаются 75165 строк. Причина не найдена. В папке исходного переводчика рядом лежал его собственный C (4290233 байт, по `ls` в 09:46); у seed-копии рядом seed-C (4204939 байт). Сообщение переводчика `the kernel of the graph is not the program's own` выводит только seed-копия. Исходы совпали во всех восьми пробах и в контроле, но побайтное равенство продукта не доказано.
- gap4-строки получены только на seed-копии, поэтому предварительны. Их стоит перепрогнать на общем переводчике, когда он снова станет c3282ae20 (sha `0b3a39dcc81ca5d8`).
- gap3-b: `more actuals than the method has inputs 1` может значить, что блок из 16 операторов без скобок переводчик считает 16 фактическими аргументами при одном входе `piece`, а не лимит в 15 мест. Гипотеза не проверена. Проверка: вариант с одной скобочной группой `((p01 += 1, …, p16 += 1))`. Вне восьми проб, не запускалась.
- gap1-b: отказ о форме `declaration item` приходит раньше проверки числа мест, поэтому gap1 не говорит о лимите мест.

## Ошибки первых запусков (не результаты)

- Корень `PieceCall\run()` отказан: `the name is not declared PieceCall` (код 11), `logs/control-piece_call-095332`. При `packages: test` корень пишется через точку: `NAME.run()`.
- Без копии текста рядом с бинарником программа не стартует: код 70, `the program does not start` (`logs/control-piece_call-095730`). Исправлено: `prog.lmx` делается копией `lmx.lmx` до запуска (`run_one.sh`).
- Ни одна строка таблицы не получена на этих запусках.

## Команды

Все запуски через очередь WSL, по одной программе за раз; параллельных переводов не было.

- Проба: `wsl.exe -d Ubuntu --exec bash -c "[TOOLSET=seed] ROOM_WHO=haiku-iterate bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/iterate/run_one.sh <id>"`. `<id>`: gap1-a … gap4-b, либо `control-piece_call` с путём к `piece_call.lm2` из архива. Без `TOOLSET=seed` берётся общий переводчик, и проверка COMMIT его отклоняет, пока он не c3282ae20.
- Сборка seed-копии: тот же вызов очереди с `build_seed_tool.sh`. Копия C рядом: `seed_tool_own_c.sh`.
- Исходники: `timing/src-c3282ae20` из scratchpad haiku. Сверка с коммитом c3282ae20: 948 файлов `lmx-dev/kernel-3`, `seed`, `tools/lmx_dev`, расхождений 0 (blob-хэши git).
- `run_one.sh`: рецепт `components: kernel`, `packages: test`, `product: "lmx.c"`; корень `NAME.run()`; перевод с `ulimit -v 1241088` и таймаутом 900 с; сборка tcc с флагами из `mkprog` (`timing/job2.sh`); `prog.lmx` = копия `lmx.lmx`; запуск с таймаутом 60 с; ожидание, пока нагрузка меньше 14.

## Файлы

- `gap1-a.lm2 … gap4-b.lm2`: восемь проб (пара a/b на каждый пробел; a: строки на месте, b: тот же код через `@:`).
- `run_one.sh`, `build_seed_tool.sh`, `seed_tool_own_c.sh`: скрипты запусков.
- `table.tsv`: таблица.
- `logs/<id>-<время>/`: короткие выходы (tool.out, tool.err, cc.out, run.out, run.err, program.lm2). Продукты C лежат в `/tmp/k3-haiku-iterate/` в WSL и не копировались.

В папке уже были восемь файлов `iter_*.lm2` от 01:08. Их не трогал и не удалял. Ничего не закоммичено.
