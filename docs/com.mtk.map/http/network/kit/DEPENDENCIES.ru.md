# Что требуется Commander на каждой платформе

[Сборка](README.md) · [Измерения](INVENTORY.md) · [Проверка импортов](portability/README.md) · [Все пакеты LMX](../../../../../dev/k3-work/astra-web/portability/PACKAGES.md) · [Библиотеки каталога](../../../../../dev/k3-work/astra-web/portability/VENDORS.md)

В [выпуске 233-r2 для Linux x86-64](README.md#linux-x86-64) терминал
и сетевые службы скомпонованы статически. Окно использует загрузчик musl
и библиотеки в папке `window`. [Проверка ELF](check-musl.sh) исключает
зависимость от установленной glibc.

## Откуда взялись системные DLL Windows в LMX 233-r2

Оба комплекта x64 собраны в Debian 13 кросс-компилятором `x86_64-w64-mingw32-gcc`
из пакета GCC 14.2 для MinGW-w64. Для запуска компилятор не нужен.
Три готовые библиотеки окна `SDL3.dll`, `ncfont.dll`, `nc_image.dll` взяты из 233-r1.
У EXE проверены таблицы импорта, у объектных файлов и статических библиотек
проверены ссылки на функции. Часть вызовов LMX получает через `GetProcAddress`
во время работы. В таблице импорта таких имён нет.

### Прямые обращения из кода проекта

| Программа | DLL | Для чего нужна |
| --- | --- | --- |
| Оба комплекта | KERNEL32, msvcrt | Файлы, каталоги профиля, преобразование путей, запуск процессов и стандартные функции Си. В [порту загрузчика](../../../../../lmx-dev/libraries/install/port_install_files.h) это, например, `CreateDirectoryW`, `MoveFileExW`, `CreateProcessW`, `malloc` и `fread`. Стартовый код MinGW-w64 тоже использует обе DLL. |
| Загрузчик | ntdll | `RtlGetVersion` для выбора совместимых модулей. Наличие файла `ucrtbase.dll` проверяется отдельно, загрузчику он не нужен для старта. |
| Полный LMX | WS2_32 | [Пускатель](mix.c) вызывает `WSAStartup` до разбора команды и `WSACleanup` при выходе. [Разбор адреса](../../../../../lmx-dev/libraries/wwm/port_wwm_addr.h) вызывает `inet_pton`. Это не открывает соединение при запуске окна. |
| Клава | USER32, ntdll | [Список раскладок, скан-коды и перевод клавиш в Unicode](../../../lmx_commander/native/gui/key_win.h). От версии Windows зависит обработка диакритики. |
| Панели и консоль | KERNEL32, ntdll, SHELL32, ole32 | [Файловые операции](../../../lmx_commander/native/win/port_files.h), [псевдоконсоли](../../../lmx_commander/native/win/port_sessions.h) и [системные папки](../../../lmx_commander/native/win/port_roots.h). После `SHGetKnownFolderPath` память освобождает `CoTaskMemFree`. |
| Commander | ADVAPI32, bcrypt | [Ограничение доступа к именованному каналу](../../../lmx_commander/native/win/port_api.h), [временные имена](../../../lmx_commander/native/port_local.h) и случайные идентификаторы для [общих документов](../../../lmx_commander/native/win/shared_child.lm2) и [канала отладчика](../../../lmx_commander/native/port_ide_debug.h). |
| Сетевые программы | WS2_32, ADVAPI32, ntdll, CRYPT32 | Сокеты, проверка прав, открытие файлов и [защита ключей](../win/port_tree_keys.h) через `CryptProtectData` и `CryptUnprotectData`. |

### Вызовы из библиотек

В компактном загрузчике libcurl использует WS2_32 и вызывает `if_nametoindex`
из IPHLPAPI для IPv6. libcurl и Mbed TLS запрашивают случайные байты через
`bcrypt!BCryptGenRandom`. Для проверки подписи списка и хешей архивов
подключена libsodium. Её модуль случайных чисел импортирует `ADVAPI32!SystemFunction036`.

В полном комплекте MongoDB добавляет DNSAPI, libpq использует Secur32 и SHELL32,
MongoDB и OpenSSL обращаются к хранилищу сертификатов через CRYPT32.
В терминальной программе обращения к USER32 идут из OpenSSL для сообщений об ошибках.
В окне `ncfont.dll` вызывает DirectWrite, `nc_image.dll` использует PDFio с ADVAPI32.
SDL3 для окна, ввода, устройств, реестра, оболочки и таймеров обращается
к USER32, GDI32, IMM32, ole32, SETUPAPI, ADVAPI32, SHELL32, VERSION и WINMM.

## Прежние измерения

Срез для ядра 226, 27 декабря 2026 года. Список разделяет то, что приходится устанавливать разработчику, и то, что понадобится на компьютере пользователя. Одна запись в таблице импортов часто означает одну функцию уже загруженной библиотеки. Например, `htonl` и `htons` меняют порядок байтов в числах. В Linux обе предоставляет libc, в Windows — Winsock. Отдельные пакеты для них не нужны.

[Сборка без графики](README.md#графика-и-звук) исключает окно вместе с SDL и шрифтами. Звук относится к платформе только при работе с устройством. В окне за него отвечает miniaudio. Ключ `noaudio` убирает воспроизведение, сохраняя интерфейс окна. Редактор звука читает WAV и MP3 через dr_libs, вычисляет спектр через KissFFT. В обычной терминальной сборке из miniaudio включён преобразователь частоты и числа каналов. С ключом `noaudio` преобразователь исключён. Для чтения и анализа записей аудиоустройство не требуется.

## Какие зависимости можно встроить

[Компактные пакеты исходников](../../../../../third_party/lmx_c99_compact/portable/README.ru.md) · [Другие языки](../../../../../third_party/lmx_c99_compact/BUILD_LANGUAGES.ru.md) · [Условия распространения](../../../../../third_party/lmx_c99_compact/LICENSES.ru.md)

| Зависимость | Что делает Commander | Граница применения |
|---|---|---|
| OpenSSL 3, статические `libssl` и `libcrypto` | [Trilogy, libpq и libmongoc](../../../../../lmx-dev/libraries/db/clients/README.md) используют [исходники 3.5.10](../../../../../third_party/lmx_c99_compact/vendor/openssl/README.md) и подготовленные заголовки. Perl, команда openssl и системный SDK OpenSSL для этой сборки не нужны. | HTTPS загрузчика использует Mbed TLS. Для проверки сервера нужны доверенные сертификаты. |
| Fontconfig и FreeType | Если при сборке задан `NC_FONT_TTF`, [порт C99](../../../lmx_commander/native/gui/FONTS.md) встраивает доверенный моноширинный шрифт и растеризует его через stb_truetype. | Для одного известного шрифта. Файл шрифта и право на его распространение выбирает сборщик. Системный поиск и запасные шрифты остаются в исходном порте. |
| HarfBuzz, DirectWrite, Core Text | Тот же порт C99 выводит простые знаки и комбинацию с одним диакритическим знаком без этих библиотек. | Для сложных письменностей, лигатур и автоматической подстановки шрифта нужен полноценный механизм формирования глифов. Исходные порты доступны по умолчанию. |
| `libresolv.so.2` в Linux | Запросы `mongodb+srv` по умолчанию обрабатывает [статическая c-ares](../../../../../third_party/lmx_c99_compact/extensions/databases/cmake/mongoc_cares.h). Проверены SRV, TXT, TTL, UDP, переход на TCP и ошибки DNS на локальном сервере. | Системный путь выбирается через `LMX_DB_CARES=OFF`. На macOS он сохранён по умолчанию. Заголовок Apple в c-ares имеет отдельную лицензию APSL 2.0. |

При сборке тестовой программы с драйверами GCC добавление c-ares увеличило размер на 234 504 байта. [Импорты Linux](portability/README.md) проверены на полном комплекте. Внешний сервер БД в этой проверке не участвовал.

## Что загружается при запуске терминальной версии

В комплекте шесть программ. В таблице `Commander` означает `terminal/lmx`. Остальные пять — `lmx`, `client/lmx`, `tree/lmx`, `pair/lmx-pair` и `check/lmx`. Графы `.lmx` лежат рядом с программами, которым они нужны.

| Система и профиль | Прямые зависимости | Доказательство и оговорки |
|---|---|---|
| Linux x86-64, TinyCC 0.9.28rc, без серверных БД | Загрузчик `ld-linux-x86-64.so.2` и `libc.so.6`. У пяти программ, кроме `lmx`, ещё `libm.so.6` и `libmvec.so.1` | Таблицы ELF распакованного ZIP. SQLite остаётся встроенной. Другим версиям компилятора может понадобиться `libatomic.so.1`. Нужность определяет [проба](portability/atomics.c) при выпуске. |
| Linux x86-64, GCC 14, с тремя клиентами БД | Загрузчик и libc. У Commander дополнительно `libm.so.6`. С `LMX_DB_CARES=OFF` добавляется `libresolv.so.2` | Проверены все шесть ELF. Статические библиотеки клиентов собраны с заголовками и SDK Debian 12. На Debian 13 системные заголовки и статические архивы дали пять запрещённых вызовов glibc 2.38. [Подробности](portability/README.md#комплект-с-клиентами-баз-данных-в-linux). |
| Linux, статический вариант musl | По условию выпуска нет динамического загрузчика и импортов библиотек | [Правило проверки](portability/static.json). Для сборки нужен musl-gcc. Ранее проверен вариант без серверных БД. Для 226 в этом срезе проверены динамические варианты. |
| Windows x64, TinyCC 0.9.27, без серверных БД | У всех `kernel32.dll` и `msvcrt.dll`. У всех, кроме `check/lmx.exe`, ещё `ws2_32.dll` и `advapi32.dll`. У Commander также `bcrypt.dll` | Проверены шесть PE из ZIP. Для защиты ключей через DPAPI программы знакомства, дерева и клиента обращаются к [crypt32.dll](../win/port_tree_keys.h). Для системных папок Commander обращается к [shell32.dll и ole32.dll](../../../lmx_commander/native/win/port_roots.h). В отдельных файловых операциях используется ntdll.dll. Это штатные DLL Windows. |
| macOS, терминальная версия без серверных БД | `libSystem.B.dylib`. Дополнительно для Commander системные CoreFoundation и SystemConfiguration | По [замерам с M1](../../../../../dev/k3-work/mac/kit-symbols/README.md) и [коду сборки](../../../../../lmx-dev/libraries/install/https/build.sh). Они нужны [инициализации IPv6 в libcurl](../../../../../third_party/lmx_c99_compact/vendor/curl/lib/macos.c). Окончательную сборку с клиентами надо сверить на самом Mac. |

Команды файловой оболочки используют `/bin/sh` или `cmd.exe`. Для запуска местного файла LMX Commander вызывает свой исполняемый файл с аргументом `--run`. Для HTTPS нужны доверенные корневые сертификаты. Их можно включить при сборке через `INSTALL_CA_FILE` или указать при запуске через `SSL_CERT_FILE`. Сертификаты — обновляемые данные. Источник случайных чисел, хранилище ключей, доступ к файлам, сокетам и потокам остаются обязанностями ОС.

## Окно, шрифты и звук

Эта часть нужна [оконной версии](WINDOW.md). Терминальный ZIP обходится без неё.

| Слой | Поставляется с программой | На машине пользователя |
|---|---|---|
| [Окно](../../../lmx_commander/native/gui/SDL.md) | SDL3 из исходников проекта, рядом с программой | В Linux дисплей X11 или Wayland и подходящий видеодрайвер. На Mac оконная система и Metal, в Windows интерфейсы Windows. |
| [Шрифты](../../../lmx_commander/native/gui/FONTS.md) | Библиотека `ncfont` с общим интерфейсом | При `NC_FONT_TTF` выбранный файл уже в библиотеке. По умолчанию нужны шрифты и набор платформы. В Linux Fontconfig, FreeType и HarfBuzz. В macOS Core Text, Core Graphics и Core Foundation. В Windows DirectWrite. Для сборки порта Windows нужен компилятор C++14. |
| [Изображения](../../../lmx_commander/native/gui/IMAGE.md) | `nc_image` со встроенными stb, miniz, libwebp, QOI, msf_gif, libtiff, zlib, PDFio и yxml | Извлечение одиночного растра из PDF и SVG не требует системных библиотек отрисовки. |
| [Звук](../../../lmx_commander/native/audio/enabled.lm2) | miniaudio и декодер MP3 | При воспроизведении нужен доступный звуковой выход. В Linux возможны ALSA, PulseAudio или JACK. На Mac CoreAudio и AudioUnit. В Windows WASAPI, DirectSound или WinMM. Достаточно рабочего варианта. |

Динамическую загрузку драйвера видно в коде [miniaudio](../../../../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h). В таблице прямых импортов она может отсутствовать. Аналогично отдельно проверяются модули, открываемые библиотеками на ходу.

## Обработка треков

[GPS-треки](../../../lmx_commander/native/README.md#gps-треки) читают GPX через ту же Expat, что и Таблицы. Расстояние на эллипсоиде WGS 84 вычисляется функцией [geod_inverse](../../../../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h) из исходников проекта. Для этой части не требуется сетевой доступ.

## Что уже включено

* [Загрузчик](../../../../../lmx-dev/libraries/install/README.md) использует встроенные libcurl, Mbed TLS, zlib, libsodium и miniz. Программы curl, openssl, unzip и Python для установки из комплекта не требуются.
* [Клиенты](../../../../../lmx-dev/libraries/db/clients/CMakeLists.txt) используют Trilogy, libpq, libmongoc и libbson из дерева проекта. Внешние программы mysql, psql и mongosh не нужны. OpenSSL 3 входит статически без Zstandard.
* SQLite, libvterm, cJSON, decNumber и другие компоненты перечислены в [описи](INVENTORY.md). Лицензии различаются. В частности, у [Zstandard](../../../../../third_party/lmx_c99_compact/vendor/zstd/LICENSE) выбран вариант BSD, у [miniz](../../../../../third_party/lmx_c99_compact/vendor/miniz/LICENSE) — MIT. Сборщик [собирает тексты лицензий](licenses.sh) отдельно от исполняемого кода.

## Инструменты по выбору

Для разработки на LMX в готовом Commander доступны интерпретатор и встроенный генератор машинного кода SLJIT. Внешний компилятор C для этого не требуется. [TinyCC, GCC, Clang и Python](../../../../../lmx-dev/libraries/install/TOOLS.md) устанавливаются по запросу через `lmx install`. Список подходящих версий показывает `lmx install list`.

## Пересборка самого дистрибутива из исходников

| Этап | Инструменты |
|---|---|
| Программа из исходников | Tool из seed, подходящий компилятор C99, компоновщик, архиватор объектных файлов, POSIX shell и утилиты обработки текста. Для Linux с клиентами БД — GCC или Clang. Для кросс-сборки Windows — TinyCC для Windows. |
| Клиенты БД | CMake от 3.26, GNU Make, Python от 3.8, nm, ar и ranlib. Для [клиентской сборки libpq в Linux и macOS](../../../../../lmx-dev/libraries/db/clients/README.md) исключены Bison, Flex, M4 и Perl. |
| Окно | Компилятор и SDK платформы, CMake. В Linux ещё pkg-config. Заголовки системных библиотек шрифтов нужны только для исходного порта. |
| Выпуск и проверка архива | zip, unzip, sha256sum или CMake. Для ELF и PE используются readelf и objdump, для Mach-O — otool и nm. Адаптер stdio в двух сценариях разработчика использует Python. Пользовательская команда `lmx check` запускает встроенные программы. |

## Другие модули каталога

До подключения соответствующего модуля эти требования не относятся к Commander. Проверять нужно выбранные параметры CMake и конечный исполняемый файл.

* [Научные форматы](../../../../../third_party/lmx_c99_compact/extensions/scientific_netcdf/CMakeLists.txt) могут использовать MPI, HDF5, zlib и curl. [PnetCDF](../../../../../third_party/lmx_c99_compact/extensions/scientific_pnetcdf/CMakeLists.txt) требует MPI. В дереве есть HDF5, netCDF, zlib и curl. Сначала проверяется возможность выбрать уже имеющуюся библиотеку.
* [Графические расширения](../../../../../third_party/lmx_c99_compact/extensions/graphics/CMakeLists.txt) могут потребовать OpenGL, OpenGL ES или Vulkan и заголовки SDK. Видеодрайвер остаётся системным.
* Для [NetSurf](../../../../../third_party/lmx_c99_compact/extensions/netsurf_extra/CMakeLists.txt) и [платформенных расширений](../../../../../third_party/lmx_c99_compact/extensions/platform_extra/CMakeLists.txt) стоит сверить выбор Expat из дерева и системной версии. Для отдельных конфигураций APR-util проверяется также libcrypt.

## Как повторить инвентаризацию

После распаковки задайте `KIT` равным пути к папке `LMX`. Запускайте из корня проекта. Первая команда на Linux проверяет версии и имена по спискам разрешённых импортов всех шести программ. Вторая выводит непосредственно загружаемые библиотеки Commander. Третья проверяет работу комплекта без внешних программ в PATH.

```sh
K=docs/com.mtk.map/http/network/kit
sh "$K/portability/check.sh" "$TOOL" linux "$KIT"
readelf -Wd "$KIT/terminal/lmx" | grep NEEDED
env PATH='' "$KIT/lmx" check
```

Для Windows на машине сборки замените `linux` на `win`. Для macOS используйте `mac` на Mac. [Разбор форматов ELF, PE и Mach-O](portability/README.md) и [исходная опись портов](../../../../../dev/k3-work/astra-web/portability/README.md) дополняют эти измерения.
