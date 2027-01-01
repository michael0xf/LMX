# Android Terminal · экспериментальный LMX Commander

Это консольный исполняемый файл для Android 11 (API 30) и новее.
Он запускается из уже открытого терминала. Установки APK и подписи
не требуется. Для работы нужен интерактивный PTY с ANSI и UTF-8,
каталог с правами на запись и исполнение и переменная `LMX_APP_DIR`
с абсолютным путём к этому каталогу.

В комплект входят Commander, интерпретатор LMX, загрузчик модулей и клиенты
SQLite, MySQL, PostgreSQL и MongoDB. Исполняемый файл загружает библиотеку
из `abi/full/`. Состав сборки для выбранной архитектуры записан в
`abi/full/inventory.json`. В терминале отсутствует SDL Activity со списком
приложений, воспроизведение звука недоступно. Для команд
оболочки используется `/system/bin/sh`. Список доступных файлов
и устройств зависит от разрешений запустившего процесс пользователя.

## Сборка на Ubuntu x86-64

Нужны GCC, binutils, Android NDK r28c, CMake от 3.26, Ninja, Python 3,
GNU Make, Autotools, m4, flex, bison, Perl и curl. Для генерации заголовков
OpenSSL сборщик скачивает архив с закреплённой контрольной суммой. Для
локальной сборки укажите путь к тому же архиву в `LMX_ANDROID_TLS_ARCHIVE`.
Для HTTPS используется список корневых сертификатов Mozilla. Путь
к локальной копии PEM можно передать через `LMX_CA_ARCHIVE`. Версия
и контрольная сумма указаны в `licenses/ca-roots.txt` готового комплекта.

В корне исходников LMX укажите архитектуру устройства и новый каталог результата.

```sh
export ANDROID_NDK="$ANDROID_HOME/ndk/28.2.13676358"
bash tools/embedded/android/terminal.sh arm64-v8a android-terminal
```

Для эмулятора x86-64 вместо `arm64-v8a` укажите `x86_64`. Сценарий
сверяет архитектуру ELF, системный загрузчик, выравнивание сегментов
и список динамических зависимостей. Сохраните каталог `abi/`, `lmx_commander.lmx`,
`lmx.sqlite` и `lmx_commander.sqlite` рядом с `lmx_commander`.

## Проверка с помощью adb

На устройстве с включённой отладкой подтвердите подключение компьютера.
Команда `adb shell getprop ro.product.cpu.abi` покажет нужную ABI.
Для сборки из исходников выполняйте команды в Bash из каталога,
содержащего `android-terminal`. Для архива GitHub Actions распакуйте ZIP,
перейдите в каталог с папкой `LMX` и укажите `app=LMX` вместо
`app=android-terminal`.

```bash
set -eu
app=android-terminal
dir=$(adb shell mktemp -d /data/local/tmp/lmx.XXXXXXXX | tr -d '\r')
[[ $dir =~ ^/data/local/tmp/lmx\.[A-Za-z0-9]+$ ]] || exit 1
adb push "$app/." "$dir/"
adb shell "cd '$dir' && chmod 755 lmx_commander && LMX_APP_DIR='$dir' ./lmx_commander about" | cmp "$app/licenses/LMX.txt" -
adb shell "cd '$dir' && LMX_APP_DIR='$dir' ./lmx_commander --db-clients"
adb shell "cd '$dir' && LMX_APP_DIR='$dir' ./lmx_commander --run help"
adb shell -tt "cd '$dir' && TERM=xterm-256color LMX_APP_DIR='$dir' ./lmx_commander"
```

Проверьте переключение панелей по Tab, просмотр текста по F3, команды
в дочернем терминале и выход по F10. Для повторного запуска сохраните
значение `$dir`. После выхода данные остаются в этом каталоге на
устройстве. Проверку выполняйте на каждой целевой архитектуре отдельно.
