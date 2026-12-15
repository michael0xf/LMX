# S3: подкоманда `graph-program`

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S3-GRAPH-PROGRAM-20261129-13`
(задание `dev/structural_call/opus/SONNET-S3-GRAPH-PROGRAM-TASK.md`, SHA-256
`171e2e6db32769224a9ccea810ebf9655aed51c6eafffbfbd7c6ccf67821fb1a`). Сухая
копия: ничего не собиралось и не запускалось, общий checkout не изменён.
Основа — HEAD `a03d204eb`.

## Что сделано

- `selfbuild/tools/build.lm2`: новая функция `bld_graph_program` сразу после
  `bld_graph_check`. Шаги: `emit … native` → `l1trans` (рабочий каталог
  `STAGE/src`) → `gcc -c` через `bld_cflags(…, "-O2 -fstrict-aliasing", 1, 1, 0)`
  → компоновка `p.o`, `RUNTIME-DIR/driver.o`, `l2_libc.o` с `-Wl,--strip-debug`
  в `OUT/p-prod.exe`. Шаги идут через `bld_step`/`bld_step_t`, хеши — через
  `bld_hash_note`. Бинарник не запускается.
- `selfbuild/tools/lmxtool_methods.lm2`: разбор `graph-program` (`n >= 10`,
  восемь аргументов) перед обращением к `child` и дополнение строки usage.
- `selfbuild/inputs.sha256`: две строки с новыми хэшами.
- `to_fable2_fast_build.md`: форма команды и три строки пояснения.

## Статические проверки

- `git apply --check` на `a03d204eb`: проходит.
- Патч трогает ровно четыре файла: `inputs.sha256` (2/2), `build.lm2` (+113),
  `lmxtool_methods.lm2` (+7/−1), `to_fable2_fast_build.md` (+5/−1).
- Текст `bld_graph_check` до и после побайтово равен.
- Обе строки `inputs.sha256` равны SHA-256 сухих копий; прежние строки
  совпадали с HEAD.
- Разбор и usage согласованы: `REPO STAGE BASE FRONTEND RUNTIME-DIR GRAPH-EXE
  SOURCE OUT`, `args[2]`…`args[9]`, `n >= 10`.
- Все файлы с окончаниями LF.

## SHA-256

| Файл в `s3/` | SHA-256 |
| --- | --- |
| `graph-program.patch` | `a0c2b1c226589886369202332540704141e0f90795935193daa3ac7f8df6c2bc` |
| `selfbuild/tools/build.lm2` | `5cf3c719eeaa3749fd0fd949235d6aec15dfffbc8230d2db8bbeb4302289fc12` |
| `selfbuild/tools/lmxtool_methods.lm2` | `11721d040c401ce4eb0ec9bb6510882c33f6d78a5d25115030d1dc73d6943219` |
| `selfbuild/inputs.sha256` | `847e0c00aebe336bcb5251efeec92719f586cb014e1408965d4415140f99c0d5` |
| `to_fable2_fast_build.md` | `d94a7b44509ba645851794d2e5e56ea788b71634d4676d4ecb15dd8e6f353fbb` |

## Решения сверх задания и открытые вопросы

1. Существующий `OUT/record.txt` команда отвергает («a new directory for every
   attempt»), как `build-graph` и `build-self`. Так после неудачной попытки
   прежний `p-prod.exe` не принимается за новый. Задание этого не требовало;
   если не нужно, убирается один `if`.
2. Отказ `bld_hash_note` считается отказом команды (соседние функции его
   результат не читают).
3. `SOURCE`, `GRAPH-EXE`, `RUNTIME-DIR`, `FRONTEND`, `STAGE` и `OUT` нужны
   абсолютными: шаги меняют рабочий каталог, `l1trans` работает в `STAGE/src`.
   У `graph-check` то же поведение; команда путей не преобразует. В документе
   названы `SOURCE` и `OUT`.
4. Коды выхода: 0 — бинарник собран, 1 — отказ шага или недостающий вход
   (сообщение `GRAPH-PROGRAM …` в stderr с фазой и журналом). Неполный набор
   аргументов уходит в общий usage с кодом 2.
5. Компиляция транслятором L2 не проверялась: это делает `build-self`.
