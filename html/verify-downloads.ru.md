# Проверка загрузок LMX

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](index.html?lang=ru)

<a id="commander"></a>
## Проверить архив LMX

Скачайте контрольные суммы для выбранной сборки. У списков одинаковое имя `SHA256SUMS`, поэтому сохраните каждый в отдельной папке рядом с соответствующими файлами.

- Windows NT x86 и FreeDOS, Full и Compact для графики и терминала — [контрольные суммы 233-r25](downloads/233-r25/SHA256SUMS).
- [Full и Compact](index.html?lang=ru#downloads) для Mac с Apple silicon (arm64) и Android, включая оба APK и четыре терминальных ZIP для Android — [контрольные суммы 233-r28](downloads/233-r28/SHA256SUMS).
- [Full и Compact](index.html?lang=ru#downloads) для Linux x86-64, Windows x64, macOS Intel и Linux RISC-V 64, кроме Preview — [контрольные суммы 233-r18](downloads/233-r18/SHA256SUMS).
- Preview для RISC-V, MIR и WASI — [контрольные суммы 233-r19](downloads/233-r19/SHA256SUMS).
- [SDK LMX Embedded](read.html?doc=language&lang=ru#compact-sdk) для macOS arm64 и Android — [контрольные суммы 233-abi1-r7](downloads/233-abi1-r7/SHA256SUMS).
- SDK для Linux x86-64, Linux RISC-V 64, Windows x64 и macOS Intel — [контрольные суммы 233-abi1-r6](downloads/233-abi1-r6/SHA256SUMS).

Проверяйте ZIP целиком до распаковки, в том числе для Android.

У ZIP нет отдельной подписи. APK Full и Compact подписаны одним ключом. Отпечаток сертификата SHA-256 — `963330939bd2082576d91b7a7c4023b73e94adcd4e9b1e717d2f65ac218ed57b`. Контрольная сумма позволяет проверить целостность загрузки. Личность издателя она не подтверждает.

**Linux** · В папке с архивом выполните команду и убедитесь, что рядом с именем вашего файла стоит `OK`.

```sh
sha256sum --check --ignore-missing SHA256SUMS
```

**macOS** · В папке с архивом выполните команду и убедитесь, что рядом с именем вашего файла стоит `OK`.

```sh
shasum -a 256 --ignore-missing -c SHA256SUMS
```

**Windows PowerShell** · В папке с архивом выполните команду и сравните значение `Hash` со строкой для того же файла в `SHA256SUMS`. Регистр букв не имеет значения.

```powershell
$archives = (Get-Content .\SHA256SUMS) -replace '^\S+\s+', ''
Get-ChildItem -File | Where-Object { $_.Name -in $archives } |
    Get-FileHash -Algorithm SHA256 | Format-List Path, Hash
```

Архив для FreeDOS проверьте до переноса на диск DOS, где длинное имя файла может сократиться. Распакуйте каждый ZIP целиком в отдельный каталог. Полный APK Android 233-r28 после проверки можно перенести на устройство и установить.

[Запуск полной сборки](commander-download.ru.md) · [Выбор компактной сборки](read.html?doc=language&lang=ru#compact)

<a id="abi1"></a>
## Compact для встраивания

В **Windows NT x86** подключите `lmx.dll` из Compact к 32-разрядной программе. См. `lmx.h`, `example.c`, `example.py`, `bindings/`, `pascal/` и `fortran/`. Проверьте библиотеку запуском `check.exe`. Для работы с модулями запустите `lmx.exe`.

В Compact входят библиотека языка LMX с ядром, загрузчиком модулей, libcurl и их зависимостями, заголовки, адаптеры и клиенты библиотеки. В отдельном архиве Compact откройте папку `LMX`. В [SDK LMX Embedded](read.html?doc=language&lang=ru#compact-sdk) откройте `LMX-Embedded`. Оконный клиент есть в графическом архиве и SDK.

- **Linux x86-64 и macOS arm64 или Intel.** Выполните `./check`, затем `./lmx-cli check`. Для отчёта в окне запустите `./lmx-gui`. В Linux библиотеке нужна glibc, для окна установите Zenity или xmessage. В macOS можно открыть `LMX-Compact.command`.
- **Windows x64.** В PowerShell выполните `.\check.exe`, затем `.\lmx-cli.exe check`. Чтобы увидеть результат в окне, запустите `.\lmx-gui.exe`.
- **Linux RISC-V 64 с musl.** Выполните `./check` и `./compact/lmx check`. Оба клиента используют одну `liblmx.so` для RV64GC с ABI LP64D. Для окна запустите `./lmx-gui` с установленным Zenity или xmessage. Перед сетевой установкой выполните `./compact/lmx install list --online --yes`.
- **Android.** Используйте отдельный APK Compact или подписанный файл из SDK `compact/LMX-Compact-233-r28-android.apk`. Для [проверки библиотеки через adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md) выберите `tests/arm64-v8a/check` или `tests/x86_64/check` и соответствующую библиотеку из `jniLibs/`.
- **Android Compact Terminal.** Выберите ZIP для arm64 или x86-64. [Подготовьте каталог и пути к библиотеке](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md), затем выполните `./lmx check`. Перед сетевой установкой обновите каталог командой `./lmx install list --online --yes`.

[Как подключить библиотеку](c-api.ru.md#availability) · [Примеры по языкам](read.html?doc=language&lang=ru#adapters)

<a id="commander-modules"></a>
## Установка Commander из Compact

В Linux x86-64, Windows x64 и macOS откройте `LMX` из Compact или `LMX-Embedded` из SDK и обновите локальную копию подписанного каталога командой `./lmx-cli install list --online --yes`. В PowerShell заменяйте `./lmx-cli` на `.\lmx-cli.exe`. Выберите модуль `lmx` для окна или `lmx-terminal` для терминала. Можно установить оба.

В команде `./lmx-cli install add lmx-terminal VERSION --online` замените `VERSION` версией из обновлённого списка. Проверьте план установки. Для установки повторите команду с `--yes` в конце. Клиент покажет путь к установленной программе. Запустите её отдельно.

В Android кнопка `install list` в Compact APK показывает список модулей. Чтобы открыть Commander, установите APK Full или скачайте [ZIP Full Terminal](commander-download.ru.md). Для команд загрузчика в терминале выберите [Compact Terminal](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md).

Текущие выпуски поддерживают подписанный каталог v2.

<a id="installer"></a>
## Как LMX сам устанавливает компиляторы и Python

[Компактная сборка LMX](read.html?doc=language&lang=ru#compact) включает **автоматический установщик**. Он работает и в полной сборке. Перед установкой он показывает, откуда и сколько предстоит скачать и куда попадут файлы. После подтверждения LMX скачивает и проверяет архив, распаковывает его в папку `data/modules` рядом с программой и выводит путь к программе. Системный `PATH` остаётся прежним. В прежних версиях, включая сборку 233-r2 для macOS, модули хранятся в `~/.lmx-modules`. [Перенос данных](commander-download.ru.md#data).

В Windows x64 и macOS доступны Python, TinyCC и Clang. В Windows x64 есть и GCC. Откройте `LMX` из Compact или `LMX-Embedded` из SDK. В macOS замените `.\lmx-cli.exe` на `./lmx-cli` в обеих командах. В полной сборке используйте `.\lmx.exe` или `./lmx` в папке запуска.

Сначала обновите локальную копию подписанного каталога. Если в списке есть Python версии `3.14.11+20261215`, второй командой посмотрите план установки.

```powershell
.\lmx-cli.exe install list --online --yes
.\lmx-cli.exe install add python 3.14.11+20261215 --online
```

Чтобы установить Python, повторите вторую команду с `--yes` в конце. Для компилятора подставьте его имя и версию из списка.

**Linux x86-64.** Обновите каталог командой `./lmx-cli install list --online --yes` в Compact или `./lmx install list --online --yes` в Full. При наличии загрузчика glibc для x86-64 доступны Python, GCC, Clang и TinyCC. В своей программе используйте [API загрузчика](c-api.ru.md#lmx_loader_apply).

С согласия пользователя вызовите `lmx_loader_apply("list", NULL, NULL, NULL, 1, 1)` для обновления каталога. После успешного обновления выберите версию из списка. Например, вызов `lmx_loader_apply("add", "python", "3.14.11+20261215", NULL, 1, 0)` покажет план установки Python без скачивания архива. После подтверждения замените последний аргумент на `1`.

**FreeDOS x86.** Команда `LMX check` в загрузчике проверяет подпись встроенного каталога. В обновлённом каталоге для FreeDOS доступны DJGPP GCC 9.3.0 и MicroPython 1.24.1. Для запуска Commander выберите [полную сборку](index.html?lang=ru#downloads).

В каждом ZIP Windows NT x86 и FreeDOS лежат два дерева исходников ядра. В `SRC/kernel/` находится рабочая версия, в `SRC/verified/` — исходники проверенной самосборки с рецептом и программой Tool. В `SRC/FILES.TSV` указаны исходные имена и SHA-256. В Compact адаптеры языков уже в архиве рядом с библиотекой.

Full также содержит Commander, переводчик в `TOOL/`, модули в `MODULES/` и архив `SOURCE.ZIP` с полными именами файлов и сценариями сборки. На Windows NT x86 загрузчик и комплект для встраивания находятся в `abi/`, на FreeDOS — в `COMPACT/` и `ABI/`.

**Установка по требованию в Full и Compact 233-r25.** На FreeDOS распакуйте ZIP в корень диска, например в `C:\LMX`. Из папки `LMX` запустите `GET GCC` для установки компилятора или `GET PYTHON` для установки Python. Пакеты загружаются отдельно. Загрузчик проверяет [подписанный каталог](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/modules.v2.lmx) и SHA-256 архива. На NT 4.0 он устанавливает MinGW GCC 4.7.2 и CPython 2.4.4, на FreeDOS — DJGPP GCC 9.3.0 и MicroPython 1.24.1. Команда `PYTEST` проверяет работу адаптера на документе LMX. Для ВМ без сети используйте [локальную папку с пакетами](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/TOOLS.md). Отдельно доступны [исходники и лицензии](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-x86-tool-sources-r1.zip).

В Full после установки GCC запустите `REBUILD` из `LMX`. На FreeDOS после каждой из двух перезагрузок вернитесь в `LMX` и повторите `REBUILD`. Перед запуском результата в FreeDOS перезагрузитесь и выполните `GCCENV`. Пересобранное ядро и его граф находятся в `OUT/`.

В Compact для NT 4.0 используйте `python24/` с CPython 2.4.4 x86. В FreeDOS для MicroPython 1.24.1 предназначен `ABI/MPY/`. Оба адаптера читают и изменяют целые поля документа. Интерпретаторы устанавливаются отдельно.

<a id="compiler"></a>
## Установка GCC в Linux x86-64

Для запуска LMX компилятор не требуется. Если в системе есть динамический загрузчик glibc, можно установить GCC 15.2.0-1 в папку LMX. Размер архива 172,16 МБ, лицензия GPL-3.0-or-later.

Откройте `LMX` из Compact или `LMX-Embedded` из SDK. В Full используйте `./lmx` вместо `./lmx-cli`. Обновите каталог, затем проверьте план установки, если в списке есть указанная версия GCC.

```sh
./lmx-cli install list --online --yes
./lmx-cli install add gcc 15.2.0-1 --online
```

Чтобы скачать и установить GCC, повторите вторую команду с `--yes`.
