# Отдельные статические библиотеки Linux Full

Инструмент на L2 готовит локальный каталог для [загрузчика](../../../lmx-dev/libraries/install/README.md).
Он берёт из ZIP Linux Full или из распакованной папки `abi/full`
только архивы из [списка сборки](../../full/archives.txt). Для 233-r34 это
198 файлов. `liblmx_sqlite3.a` получает имя `liblmx_sqlite3`, вид `c99`
и формат `file`. Загрузчик сохраняет файл целиком. Поле `needs: "-"`
означает, что для копирования архива не нужны другие модули. При линковке
программы могут понадобиться дополнительные библиотеки.

## Подготовка на Linux x86-64 GNU

Запустите из корня проекта. Укажите путь к LMX Tool со смежными `lmx.lmx`
и `lmx.build`. Для сборки нужны GCC и заголовки OpenSSL для SHA-256.
Исходники miniz и cJSON находятся в проекте.

```bash
set -euo pipefail
tool=/path/to/LMX-Tool/lmx
work=$(mktemp -d)
src=tools/platforms/library_modules
vendor=third_party/lmx_c99_compact/vendor
mkdir "$work/parts"
"$tool" "$src/recipe.lm2" "$src" "$src/program.lm2" "$work/parts"
gcc -std=c99 -D_GNU_SOURCE -pthread -Werror=implicit-function-declaration \
    -I"$vendor/cjson" -I"$vendor/miniz" "$work/parts/lmx.c" \
    "$vendor/cjson/cJSON.c" "$vendor/miniz/"*.c -lm -latomic -lcrypto \
    -o "$work/parts/lmx"
```

Сверьте исходный ZIP с контрольной суммой выпуска. В примере используется
заведомо недоступный адрес для проверки без сети. Версию, платформу, номер и
дату списка задаёт сборщик. Папка назначения должна быть новой.

```bash
export LMX_INPUT=/path/to/LMX-233-r34-linux-x86_64.zip
export LMX_OUTPUT="$work/media"
export LMX_PLATFORM=linux-x86_64-gnu LMX_VERSION=233-r34
export LMX_SERIAL=37 LMX_DATE=2027-01-02 LMX_BASE_URL=https://example.invalid
expected=$(awk '$2 == "LMX-233-r34-linux-x86_64.zip" {print $1}' html/downloads/233-r34/SHA256SUMS)
printf '%s  %s\n' "$expected" "$LMX_INPUT" | sha256sum --check
"$work/parts/lmx"
(cd "$LMX_OUTPUT" && sha256sum --check --quiet SHA256SUMS)
```

В `libraries/PLATFORM/VERSION/` лежат точные копии архивов. В `modules.rows`
находятся строки для включения в общий список, а в `modules.unsigned` весь
текст отдельного списка с заголовком. Подпись ставится на окончательный текст
списка один раз. При ошибке используйте новую папку для повторной сборки.

## Локальная проверка

Сравните оба варианта входа и подпишите результат одноразовым тестовым
ключом. Скрипт проекта создаёт закрытый ключ в памяти. Файлы рабочего
канала `modules.v2.lmx` и `modules.v2.pub` остаются без изменений.

```bash
unzip -q "$LMX_INPUT" 'LMX/abi/full/*' -d "$work/unpacked"
LMX_INPUT="$work/unpacked/LMX/abi/full" LMX_OUTPUT="$work/another" "$work/parts/lmx"
diff -qr "$LMX_OUTPUT" "$work/another"
mkdir "$work/sign"
cp "$LMX_OUTPUT/modules.unsigned" "$work/sign/body"
CC=gcc sh third_party/lmx_c99_compact/portable/sign_fixture.sh "$tool" "$work/sign"
cp "$work/sign/modules.lmx" "$LMX_OUTPUT/"
```

## Проверка API Compact

[Клиент на C](api_example.c) получает список из 198 модулей, устанавливает
zlib, затем одним запросом SQLite и LZ4. Повторный запрос проверяет уже
установленные файлы. Во всех вызовах `online = 0`. Клиент также проверяет
короткий буфер, отказ без согласия, неизвестное имя и повтор одного модуля.
Запускайте пример с тестовой библиотекой в новой папке.

```bash
CC=gcc INSTALL_LIST="$LMX_OUTPUT/modules.lmx" INSTALL_PUB="$work/sign/test.pub" \
    sh lmx-dev/libraries/install/build.sh "$tool" "$work/sdk" compact-sdk
client=$(mktemp -d "$work/client.XXXXXX")
cp "$work/sdk/product/"{liblmx.so,lmx_loader.h} "$client/"
gcc -std=c99 -Wall -Wextra -Werror -I"$client" "$src/api_example.c" \
    -L"$client" -Wl,-rpath,'$ORIGIN' -llmx -o "$client/api_example"
(
    cd "$client"
    export LMX_APP_DIR="$PWD"
    ./api_example "$LMX_OUTPUT"
    test "$(find data/modules -name '*.a' | wc -l)" -eq 3
    test ! -e data/modules/.busy
    for name in libz liblmx_sqlite3 liblmx_sys_lz4; do
        cmp "data/modules/$name@$LMX_VERSION/$name.a" \
            "$LMX_OUTPUT/libraries/$LMX_PLATFORM/$LMX_VERSION/$name.a"
    done
)
```

Этот каталог можно использовать только с тестовым загрузчиком, собранным с
соответствующим открытым ключом. Для публичного выпуска нужны действительные
адреса каждого файла, сопровождающие лицензии и подпись издателя. Инструмент
не отправляет файлы по сети.
