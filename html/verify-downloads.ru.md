# Проверка загрузок LMX

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](index.html?lang=ru)

<a id="commander"></a>
## Проверить архив LMX

Скачайте контрольные суммы для выбранной сборки. У списков одинаковое имя `SHA256SUMS`, поэтому сохраните каждый в отдельной папке рядом с соответствующими файлами.

- Windows NT x86 и FreeDOS, Full и Compact для графики и терминала — [контрольные суммы 233-r24](downloads/233-r24/SHA256SUMS).
- [Полные сборки](index.html?lang=ru#downloads) 233-r17, включая отдельные ZIP Terminal, APK Android и архивы `LMX-Preview` для RISC-V, MIR и WASM — [контрольные суммы 233-r17](downloads/233-r17/SHA256SUMS).
- [Compact для встраивания в архивах LMX Embedded](read.html?doc=language&lang=ru#compact) — [контрольные суммы 233-abi1-r5](downloads/233-abi1-r5/SHA256SUMS). Проверяйте ZIP целиком до распаковки, в том числе для Android.

У ZIP нет отдельной подписи. Полный APK и APK Compact внутри Embedded подписаны одним ключом. Отпечаток сертификата SHA-256 — `963330939bd2082576d91b7a7c4023b73e94adcd4e9b1e717d2f65ac218ed57b`. Контрольная сумма позволяет проверить целостность загрузки. Личность издателя она не подтверждает.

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

Архив для FreeDOS проверьте до переноса на диск DOS, где длинное имя файла может сократиться. Распакуйте каждый ZIP целиком в отдельный каталог. Полный APK Android 233-r17 после проверки можно перенести на устройство и установить.

[Запуск полной сборки](commander-download.ru.md) · [Выбор компактной сборки](read.html?doc=language&lang=ru#compact)

<a id="abi1"></a>
## Compact для встраивания

В **Windows NT x86** подключите `lmx.dll` из Compact к 32-разрядной программе. См. `lmx.h`, `example.c`, `example.py`, `bindings/`, `pascal/` и `fortran/`. Проверьте библиотеку запуском `check.exe`. Для работы с модулями запустите `lmx.exe`.

[LMX Embedded](read.html?doc=language&lang=ru#embedded) 233-abi1-r5 содержит библиотеку ABI 1 и загрузчик в папке `compact/`. Сверьте ZIP со [списком Embedded](downloads/233-abi1-r5/SHA256SUMS) по [инструкции выше](#commander). Откройте папку `LMX-Embedded`.

- **Linux x86-64 и macOS arm64 или Intel.** В Linux для библиотеки нужна glibc, а загрузчик запускается и без неё. Проверьте библиотеку командой `./check`, затем Compact 233-r5 командой `./compact/lmx check`.
- **Windows x64.** В PowerShell выполните `.\check.exe`, затем `.\compact\lmx.exe check` для Compact 233-r5.
- **Linux RISC-V 64 с musl.** Выполните `./check` и `./compact/lmx check`. Библиотеке нужна musl в системе, загрузчик Compact 233-r5 собран статически.
- **Android.** Для установки Compact перенесите на устройство подписанный файл `compact/LMX-Compact-233-r17-android.apk`. Для [проверки библиотеки через adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md) выберите `tests/arm64-v8a/check` или `tests/x86_64/check` и соответствующую библиотеку из `jniLibs/`.

[Как подключить библиотеку](c-api.ru.md#availability) · [Примеры по языкам](read.html?doc=language&lang=ru#adapters)

<a id="commander-modules"></a>
## Выбор графики или терминала в Compact

В Linux x86-64, Windows x64 и macOS откройте папку `LMX-Embedded/compact`. Обновите подписанный список командой `./lmx install list --online --yes`. В Windows используйте `.\lmx.exe` вместо `./lmx`. Загрузчик покажет модули для вашей системы. На настольных системах `lmx` запускает Commander с окном, `lmx-terminal` работает без графического окружения. Можно установить оба модуля.

Для предварительного просмотра выполните `./lmx install add lmx-terminal 233-r17 --online`. Для установки добавьте `--yes`. Для запуска выполните `./lmx install run lmx-terminal 233-r17`. Для графической версии замените `lmx-terminal` на `lmx`.

В Android кнопка `install list` в Compact APK показывает доступные модули. Установки модулей через эту кнопку нет. Для графики установите полный APK, для терминала скачайте [отдельный ZIP](commander-download.ru.md).

Для каталога v2 нужен загрузчик из Embedded 233-abi1-r5 или полной сборки 233-r17. Старые загрузчики продолжают получать прежний список № 16.

<a id="installer"></a>
## Как LMX сам устанавливает компиляторы и Python

[Компактная сборка LMX](read.html?doc=language&lang=ru#compact) — это **автоматический установщик**. Он работает и в полной сборке. Перед установкой он показывает, откуда и сколько предстоит скачать и куда попадут файлы. После подтверждения LMX скачивает и проверяет архив, распаковывает его в папку `data/modules` рядом с программой и выводит путь к программе. Системный `PATH` остаётся прежним. В прежних версиях, включая сборку 233-r2 для macOS, модули хранятся в `~/.lmx-modules`. [Перенос данных](commander-download.ru.md#data).

В Windows x64 и macOS arm64 или Intel можно выбрать Python, TinyCC или Clang. В Windows x64 доступен и GCC. Для Compact откройте терминал в папке `LMX-Embedded/compact`. В полной настольной сборке откройте папку с основным файлом `lmx` или `lmx.exe`. Для просмотра списка выполните `.\lmx.exe install list` в Windows PowerShell или `./lmx install list` в macOS.

Например, если в списке есть Python версии `3.14.11+20261215`, в PowerShell запросите план установки.

```powershell
.\lmx.exe install add python 3.14.11+20261215 --online
```

Чтобы установить Python, повторите команду с `--yes` в конце. В macOS замените `.\lmx.exe` на `./lmx`. Так же можно выбрать компилятор, подставив его имя и версию из списка.

**Linux x86-64.** Выполните `./lmx install list` в папке `LMX` для полной сборки или `LMX-Embedded/compact` для Compact. Если в системе есть загрузчик GNU для x86-64, полная и компактная сборки предлагают Python, GCC, Clang и TinyCC. Сам LMX работает и без glibc. Пакеты для glibc можно установить и через [LMX Embedded](c-api.ru.md#lmx_loader_apply).

Например, вызов `lmx_loader_apply("add", "python", "3.14.11+20261215", NULL, 1, 0)` покажет план установки Python без скачивания архива. После подтверждения замените последний аргумент на `1`.

**FreeDOS x86.** Команда `LMX check` в загрузчике проверяет подпись встроенного каталога. Компиляторов Си и Python для FreeDOS в каталоге пока нет. Для запуска Commander выберите [полную сборку](index.html?lang=ru#downloads).

Для сборки ядра в гостевой ОС [подготовьте компилятор в WSL](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/native-tools.sh). Профиль `nt` использует MinGW GCC 4.7.2, профиль `dos` — DJGPP GCC 9.3.0. Сценарий сверяет SHA-256 архивов поставщиков. Созданные файлы предназначены для локальной ВМ.

В каждом ZIP Windows NT x86 и FreeDOS лежат два дерева исходников ядра. В `SRC/kernel/` находится рабочая версия, в `SRC/verified/` — исходники проверенной самосборки с рецептом и программой Tool. В `SRC/FILES.TSV` указаны исходные имена и SHA-256. В Compact адаптеры языков уже в архиве рядом с библиотекой.

Full содержит также Commander, `TOOL/` с готовым Tool, `MODULES/` и `SOURCE.ZIP` с исходными именами и сценариями сборки. В NT Full загрузчик и комплект для встраивания находятся в `abi/`, в FreeDOS Full — в `COMPACT/` и `ABI/`. Для пересборки рабочего ядра запустите `REBUILD` из папки `LMX` с отдельно установленным GCC. Для NT 4.0 нужен MinGW GCC 4.7.2, для FreeDOS — DJGPP GCC 9.3. Компилятор C и Python в ZIP не входят. Для этих двух платформ их пока нет в подписанном списке загрузчика.

В Compact для NT 4.0 используйте `python24/` с CPython 2.4.4 x86. В FreeDOS для MicroPython 1.24.1 предназначен `ABI/MPY/`. Оба адаптера читают и изменяют целые поля документа. Интерпретаторы устанавливаются отдельно.

<a id="compiler"></a>
## Установка GCC в Linux x86-64

Для запуска LMX компилятор не требуется. Если в системе есть динамический загрузчик glibc, можно установить GCC 15.2.0-1 в папку LMX. Размер архива 172,16 МБ, лицензия GPL-3.0-or-later.

В папке `LMX` или `LMX-Embedded/compact` обновите список и проверьте план установки.

```sh
./lmx install list --online --yes
./lmx install add gcc 15.2.0-1 --online
```

Чтобы скачать и установить GCC, повторите вторую команду с `--yes`.
