# Строки и поля структур в Commander 234

Дополнение к [стопке 234](../README.md). Сначала соберите Tool с [расширением отладчика](COMPOUND.md). Затем соберите Commander с двумя патчами клиента. Linux и Windows используют одно и то же второе поколение Tool. Исходная точка для Commander — [выпуск 233](https://github.com/michael0xf/LMX/commit/d170326123a8a9b5d28598662812dbebb453311e).

## Отладчик и проверка

Из корня рабочей копии LMX на Linux x86-64 выполните команды в одном сеансе Bash.

~~~bash
set -eu
ulimit -s 65536
s=$PWD/lmx-dev/review/astra/stack234
out=$(mktemp -d)
bash "$s/prepare.sh" "$out/work"
bash "$s/ide/apply.sh" "$out/work"
bash "$s/build.sh" "$out/work" "$out/build"
TOOL=$out/build/g2/lmx
mapfile -t debug < <(grep '^debug_' "$out/work/selection")
JOBS=2 bash "$s/check.sh" "$out/work" "$TOOL" "$out/check" "${debug[@]}" \
    record_turn record_turn_letter interpreter_models_turn door_turns door_road
~~~

[apply.sh](apply.sh) кладёт [compound.patch](compound.patch) поверх уже подготовленного отладчика и добавляет отдельную проверку debug_compound в копию таблицы. Она сверяет 31 ответ, проводит сборку на границе хода, проверяет повторное чтение и прежнюю ссылку на строку. Таблица из репозитория остаётся прежней.

## Commander

Подготовьте отдельную полную копию выпуска и примените в ней оба патча. Для запуска из исходной копии с историей Git достаточно следующих команд.

~~~bash
git worktree add --detach "$out/client" d170326123a8a9b5d28598662812dbebb453311e
cd "$out/client"
git apply "$s/../debug/client.patch"
git apply "$s/ide/elements-client.patch"
~~~

- На Linux выполните [сборку и проверки клиента](CLIENT.md). Оба патча уже применены.
- Для Windows задайте TINYCC_GIT по [инструкции для Windows x64](WINDOWS.md) и выполните из каталога клиента команду ниже. Обёртка SQLite правится только в копии для сборки.

~~~bash
bash "$s/ide/build-win.sh" "$TINYCC_GIT" "$TOOL" "$out/windows"
~~~

[Сценарий проверки через канал](elements-client.patch) редактирует строку, число и строковое поле второй структуры. Ожидаемый результат 54. Клавиатурный сценарий дополнительно проверяет отмену и неизменность исходного файла. Обмен идёт через Exchange. Имена для прямого post в Walk остаются отдельной работой.
