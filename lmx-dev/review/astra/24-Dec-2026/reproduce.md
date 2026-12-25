# Как воспроизвести

Прогоны на [0681d1bd0](https://github.com/michael0xf/LMX/commit/87421490d) с [обновлённым seed](https://github.com/michael0xf/LMX/commit/ff49d8e0c). Linux x86-64, Debian 13, GCC 14.2, `-O0`, Python 3.12. Команды из корня репозитория в Bash. Приватный рабочий каталог должен быть вне репозитория. Для запуска `replay.py` нужны оба соседних обзора. Достаточно применить патч к [d7ce35e25](https://github.com/michael0xf/LMX/commit/91920f044), входы те же.

## Один переход до Tool

```bash
set -eu
ulimit -c 0
export PYTHONDONTWRITEBYTECODE=1
export K=lmx-dev/kernel-3 R=lmx-dev/review/astra/24-Dec-2026
export D="$(mktemp -d)"
mkdir -p "$D"/{seed,tool}
. tools/lmx_dev/target_row.sh
cp seed/linux/lmx.{c,lmx,build} "$D/seed/"
lmx_target "$D/seed/lmx.build" ""
gcc $CFLAGS -O0 -o "$D/seed/lmx" "$D/seed/lmx.c" $LIBS
"$D/seed/lmx" "$PWD/$K/recipe.lm2" "$PWD/$K" "$PWD/$K/tool-program.lm2" "$D/tool"
lmx_target "$D/tool/lmx.build" ""
gcc $CFLAGS -O0 -o "$D/tool/lmx" "$D/tool/lmx.c" $LIBS
sha256sum "$D"/{seed,tool}/lmx.{c,lmx}
```

Полные отпечатки в [results.json](results.json). В `table` находятся имена 29 строк `tools/lmx_dev/acceptance_cases.tsv`, ожидания и три кода. Для этих строк использовались `LMX_CASE_WAY=short`, `prepare_case.sh`, файл и точка входа из таблицы. Для помеченных строк брались пакеты из начала примечания. Параметры C из `target_row.sh`, каталоги заголовков sljit, sqlite3 и decnumber, исходники из `LMX_CSOURCES`. Программы с файлами SQLite запускались в своих временных каталогах. Это локальная выборка. Штатный полный сценарий WSL с TinyCC здесь не запускался.

## Опыты из отчёта

```bash
python3 "$R/replay.py" "$D/tool/lmx" > "$D/application.json"
python3 "$R/replay.py" "$D/tool/lmx" --watch
python3 "$R/replay.py" "$D/tool/lmx" --trial pairG
python3 "$R/replay.py" "$D/tool/lmx" --trial fx_slice
python3 "$R/replay.py" "$D/tool/lmx" --trial oper_local
python3 "$R/replay.py" "$D/tool/lmx" --trial backup_busy
```

- Без флага выполняются B и C из [разбора каталогов](catalogue.md), проверки образца и запросы к базе реальной программы. `original`, `editAfter`, `editBefore` должны различаться в описанной последовательности на проверенной версии. `version_check` использует только одноразовые базы. Пути входят в строки, поэтому хеш всех строк может отличаться от запуска к запуску.
- `--watch` запускает опыт A через Linux inotify. Реакция на закрытие зависит от планирования процессов. Сначала проверить сам журнал событий. Один запуск без различия в числе узлов не исключает повторное открытие. Для обычного пути применял тот же `reopen` из [23 декабря](../23-Dec-2026/replay.py) с `prepare(kernel, folder, 'read')`, `LMX_CASE_WAY` поочерёдно `short` и `long`, именами режима `short-current` и `long-current`, действиями `same`, `plus`, `absent`. Так сохраняется сегодняшний рецепт. При буквальном имени `short` старый помощник сам заменяет рецепт.
- `--trial` принимает любое имя из `probes` или `trials`. В первом случае текст берётся из [вчерашних данных](../23-Dec-2026/results.json), точка входа `Probe\run`. В остальных случаях в `program.lm2` записывается `trials[name].program`. Для испытаний переноса файлы из `packages` копируются в `draft/<имя>.lm2`, рецепт называет `packages: draft`. Только в `db_ext_fixed` заменена строка включения в копии. Это позволяет проверить отдельное тело и полный пакет независимо. Штатные программы `sqlite_*` и `power_*` из таблицы запускались с их настоящими рецептами.
- Коды Tool, GCC и программы выводятся отдельно. Пустое поле JSON `null` означает, что стадия не запускалась. Для проб 3, 5, 7, 8 и другие ненулевые значения могут быть самим результатом метода. Скрипт показывает наблюдения, его собственный код завершения не служит вердиктом для будущих версий.

## Каталог API, хостовые проверки и C99

```bash
C=docs/core_catalog
S="$C/sqlite_catalog"
python3 "$S/tools/build_catalog_db.py" --catalog-root "$C" \
    --db "$D/adapters.sqlite" --table adapters --report "$D/adapters-report.json"
python3 -m unittest discover -s "$S/validation" -p test_store.py
python3 -m unittest tools.lmx_dev.tests.test_catalogue tools.lmx_dev.tests.test_catalogue_rows
mkdir -p "$D/copy/$C" "$D/copy/third_party/lmx_c99_compact/vendor"
cp -R "$S" "$C/bridge" "$D/copy/$C/"
cp -R third_party/lmx_c99_compact/vendor/sqlite3 "$D/copy/third_party/lmx_c99_compact/vendor/"
python3 "$D/copy/$S/validation/run_native_probe.py" --project "$D/copy" --report "$D/native.json"
```

База API занимает около 1,15 ГБ и в патч не входит. Для нативной проверки нужна копия, чтобы генератор заголовка не записывал его в рабочие исходники. Отдельно `python3 docs/core_catalog/sqlite_catalog/validation/test_import.py` в исходном состоянии завершается на `lmx_declarations`. Контроль в копии расширял список `paths` файлами `tools/*.py`, `types/type_table.lmx`, `bindings/method_help.ru.json` и запускался с доступом к корню проекта через `PYTHONPATH`. Это достаточный, возможно избыточный, набор. Результат контроля нельзя приписывать неизменённому тесту.

## Проверка чтения черновиков

```bash
f="$D/rows"
mkdir -p "$f/product"
LMX_CASE_WAY=short sh tools/lmx_dev/prepare_case.sh "$PWD/$K" "$f/sources" \
    "$PWD/$K/tests/catalogue_rows.lm2" 'CatalogueRows\run'
python3 -c 'from tools.lmx_dev import catalogue; print(catalogue.PROGRAM)' > "$f/sources/program.lm2"
"$D/tool/lmx" "$f/sources/recipe.lm2" "$f/sources" "$f/sources/program.lm2" "$f/product"
lmx_target "$D/tool/lmx.build" ""
gcc $CFLAGS -O0 -o "$f/product/lmx" "$f/product/lmx.c" $LIBS
"$f/product/lmx" docs/core_catalog/bindings/db.lm2 > "$D/db.rows"
```

`readers` содержит пути всех 103 файлов и результаты. Передавал пути группами, для каждого номера файла сверял код строки `F` и считал строки `N`. Все `F` с кодом 0. В `bindings` 26 файлов индекса и `standard.lm2`, вместе 1 697 781 узел. Исключены `*.help.lm2`. Кроме них прочитаны 10 файлов `core`, 46 исходников `LMX_Fn_Receivers` и сводный файл отдельно, три файла `sqlite_catalog/src`, шесть `runtime_server/src`, четыре материала сигнатур и планов SQLite, три действующих модуля библиотек и три старых примера. Сводный файл повторяет исходники. Количества узлов этих групп нельзя складывать для оценки объёма реализации.

## Граница проверки MCP

Вызовы через `tools/astra_mcp/entry.py` по stdio отработали с `astra-mcp-stdlib`, backend `tools.lmx_dev.worker`, `stale=false`. Для правил `types.admission`, `array.admission`, `program.root_startup`, `astra.declarations` совпали тексты и контрольные суммы выбранных строк. `check_file` в фазе syntax использует свой частичный JS-разбор. Для результата `catalogue_build` и `query_catalogue` см. `results.json → mcp`. Нативные строки и базу приложения проверял независимо от доступности подготовленного исполнителя общей базы.
