# Как повторить наблюдения на Linux

[Обзор](README.md) · [Разбор](findings.md) · [Сырые результаты](results.json) · [Драйвер](replay.py)

Проверены Linux x86-64, Bash, Python 3, GCC 14.2 с libatomic и Git. Выполнять из корня LMX. Снимок `1643e648e` содержит ту же версию интегрированного ядра, что `38d663e45`. Если в рабочей копии уже другое ядро, повторный запуск сравнит с ним. Для точного повтора исходной версии можно извлечь каталог через `git archive` только во временное место. Команды ниже не переключают ветку. Для варианта coder нужна история с указанными коммитами.

## Один переход от затравки

```bash
set -eu
repo=$PWD
review="$repo/lmx-dev/review/astra/23-Dec-2026"
work=$(mktemp -d)
mkdir -p "$work"/{snapshot,seed,tool}
git archive 1643e648e lmx-dev/kernel-3 seed/linux tools/lmx_dev | tar -x -C "$work/snapshot"
cd "$work/snapshot"
kernel="$PWD/lmx-dev/kernel-3"
. tools/lmx_dev/target_row.sh
cp seed/linux/lmx.{c,lmx,build} "$work/seed/"
lmx_target "$work/seed/lmx.build" ""
gcc $CFLAGS -O0 -o "$work/seed/lmx" "$work/seed/lmx.c" $LIBS

make_review_tool() {
    source_dir=$1
    output_dir=$2
    mkdir -p "$output_dir"
    "$work/seed/lmx" "$source_dir/recipe.lm2" "$source_dir" \
        "$source_dir/tool-program.lm2" "$output_dir"
    lmx_target "$output_dir/lmx.build" ""
    gcc $CFLAGS -O0 -o "$output_dir/lmx" "$output_dir/lmx.c" $LIBS
    sha256sum "$output_dir/lmx.c" "$output_dir/lmx.lmx"
}
make_review_tool "$kernel" "$work/tool"
```

Оставить рядом с каждым инструментом исходный C, `.lmx` и `.build`. Сверить SHA-256 с `results.json → sha256`. Это локальная проверка одного перехода. Полный цикл и проверка равенства поколений выполняются по правилам проекта на WSL Ubuntu.

Для повторного прогона нового ядра использовать в команде `git archive` срез `fbbb0a84c` и новую временную папку. В этом срезе опубликованный seed ещё тот же. В JSON его новый продукт описан в `follow_up`. Сборку варианта coder ниже делать только с исходным срезом `1643e648e`.

## Выборочные пробы

```bash
python3 -B "$review/replay.py" --tool "$work/tool/lmx" runtime read short
python3 -B "$review/replay.py" --tool "$work/tool/lmx" \
    testpass testzero testtwo testnegative twoChecks \
    reqOne reqZero reqTwo reqNegative testoverride testoverrev
python3 -B "$review/replay.py" --tool "$work/tool/lmx" \
    pairS pairG pairOK pairREV shortSingle shortInput shortDecl \
    pairD dynamic_group growFromEmpty shrinkElements axis type typeBytes \
    double_same number_array wideFromScalar locals64 locals65 locals65ready
```

`runtime` собирает и запускает `places_graph`, затем повторяет пять запусков с изменением только временной копии текста. `read` и `short` запускают три трансляции каждый, используют Linux inotify и меняют только копию `program.lm2`. Момент подмены зависит от планирования ОС. Следует сверять события и заголовки. При слишком поздней подмене результат может совпасть с контрольным.

Остальные имена соответствуют `probes` в JSON. Драйвер записывает исходный текст пробы во временную папку, вызывает `prepare_case.sh` с входом `Probe\run` и по очереди печатает выход инструмента, GCC и программы. Значение `None` в выводе или `null` в JSON означает, что этап не запускался. Драйвер сообщает наблюдения, его собственный успешный выход означает завершение опыта. Он не считает прежнее поведение нормой.

## Тот же эксперимент с четырьмя файлами из рабочих каталогов

```bash
alt="$work/coder"
cp -R "$kernel" "$alt"
for unit in layout unit; do
    git -C "$repo" show "25c021c2e:dev/k3-work/texts/kernel-3/kernel/$unit.lm2" \
        > "$alt/kernel/$unit.lm2"
done
for unit in arrays walk; do
    git -C "$repo" show "1bc49a86d:dev/k3-work/coder/kernel-3/kernel/$unit.lm2" \
        > "$alt/kernel/$unit.lm2"
done
make_review_tool "$alt" "$work/variant"
python3 -B "$review/replay.py" --kernel "$alt" --tool "$work/variant/lmx" \
    pairS pairG pairD pairOK pairREV shortSingle shortDecl shortInput \
    dynamic_group growFromEmpty shrinkElements type typeBytes axis reqTwo \
    sixFlat sixOpen fiveOpen axesOpen inputThree inputTwo
cd "$repo"
```

`walk.lm2` уже содержит совмещённую работу. Без зависимостей `texts` изолированное наложение двух файлов coder останавливается на `FailureVisit`. В полученном варианте SHA-256 файла C начинается с `47e4fd51c1295068`. Патч не переносит рабочие файлы агентов в общее ядро.

## Как прочитать остальные данные

- `selected` содержит выбранные строки [таблицы](https://github.com/michael0xf/LMX/blob/0a093927c/tools/lmx_dev/acceptance_cases.tsv). Для каждой использованы файл из `lmx-dev/kernel-3/tests` и точное имя входа из таблицы. При отказе компиляция не запускалась. Для запусков в корне репозитория были заданы `LMX_KERNEL_TEST_ROOT`, `LMX_KERNEL_TEST_MODULES` (пути из `kernel/*.lm2` и `tests/*.lm2` через точку с запятой), `LMX_KERNEL_TEST_CASE` и `LMX_KERNEL_TEST_OUT`. В JSON отражены коды, сообщения об отказах и сводки Reader.
- `examples` содержит все имена файлов без расширения из [programs](https://github.com/michael0xf/LMX/blob/0a093927c/dev/k3-work/examples/programs). Имя группы — имя файла заглавными буквами, метод `run`. Использован тот же `prepare_case.sh` и собранный выше инструмент. [Сценарий авторов примеров](https://github.com/michael0xf/LMX/blob/0a093927c/dev/k3-work/examples/run_examples.sh) ориентирован на macOS и TinyCC. Здесь взят GCC под Linux. В `e106.retry` сохранён второй результат линковки. Для этой выборки нужен полный исходный репозиторий.
- `previous_51` сопоставляет номер, путь, режим и дамп с [прежним протоколом](../21-Dec-2026/parser-set-results.json). Заголовок записи в `parser-set-reference.txt` начинается с `==`, затем идут номер, два размера в байтах и остальные поля. Следом читаются ровно указанные байты пути и дампа. Сравнение по номеру и пути позволяет не склеить несколько режимов одного файла. `same_input` проверяет исходник по старому SHA-256, `equals_old_p0` сверяет нынешний эталон со старым фактическим результатом P0.
- `reopen` содержит последовательности открытий и закрытий, хеши и первые четыре строки C. В `absent` сравнивать полный хеш `c` с `c_rest` обычного случая. `runtime` хранит выходы пяти запусков неизменного бинарника.
- Проверка через MCP `tools/astra_mcp` использована для каталога правил. `check_file` в этой конфигурации отвечает через `lmx-dev/js-parser` с пометкой `partial`. Штатный `tools/lmx_dev/entry.py check … --phase syntax` сообщил `notRun` из-за отсутствия закреплённого TinyCC. Все результаты Reader и трансляции в отчёте получены прямым запуском собранного инструмента.
