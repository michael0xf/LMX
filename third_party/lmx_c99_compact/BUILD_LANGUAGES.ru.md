# Что нужно для сборки и запуска Tool, Commander и библиотек LMX

[Состав каталога](README_RU.md) · [Профили и импорты Commander](../../docs/com.mtk.map/http/network/kit/DEPENDENCIES.ru.md) · [Исходники](SOURCES.json)

Срез на 27 декабря 2026 года. В каталоге 40 папок расширений. Язык исходников, инструменты на машине сборки и зависимости готовой программы указаны раздельно. Условия распространения следует проверять отдельно, включая вложенные компоненты и выбранные файлы.

## Разработка в готовом LMX

Чтобы писать, проверять и запускать программы на LMX, устанавливать компилятор C не нужно. Интерпретатор выполняет программу непосредственно, а встроенный SLJIT генерирует машинный код на поддерживаемых процессорах.

[TinyCC, GCC, Clang и Python](../../lmx-dev/libraries/install/TOOLS.md) можно установить по выбору командой `lmx install`. Например, компилятор C пригодится для сборки собственного модуля C99. Команда `lmx install list` показывает доступные для данной платформы варианты.

### Что требуется при запуске

Терминальному комплекту нужны системный загрузчик и [библиотеки ОС](../../docs/com.mtk.map/http/network/kit/DEPENDENCIES.ru.md). Команды `lmx check` и `lmx --run файл.lmx` работают без установленного Tool, компилятора, Python и Perl. Для команд оболочки нужен `/bin/sh` или `cmd.exe`, для HTTPS — доверенные сертификаты. SQLite встроена в оба варианта Commander.

## Как пересобрать сам LMX и библиотеки из исходников

Эта таблица относится к подготовке дистрибутива.

| Что собираем | Инструменты сборки |
|---|---|
| [Tool из seed](../../tools/build_from_seed.sh) | Компилятор C (`CC`, по умолчанию tcc), sh и обычные утилиты, включая cmp. В [параметрах Linux](../../seed/linux/lmx.build) указаны pthread, m и atomic. Python и CMake для этого шага не требуются. |
| [Терминальный комплект](../../docs/com.mtk.map/http/network/kit/build.sh) с `LMX_DB_CLIENTS=0` | Tool 226 или новее с `lmx.c`, `lmx.lmx`, `lmx.build`, компилятор C99, sh, awk, sed, od, архиватор объектов. При сборке каталога приложения с нуля нужны patch и проверка SHA-256. В Windows серверные клиенты отключены. |
| Тот же комплект с `LMX_DB_CLIENTS=1` (по умолчанию в Linux и macOS) | GCC или Clang, CMake ≥ 3.26, GNU Make, nm, ar, ranlib. Для сборки libpq нужен Python ≥ 3.8 со стандартной библиотекой. В профиле со встроенным OpenSSL 3.5.10 внешний SDK OpenSSL и Perl не нужны. |
| Собрать окно Commander | SDL3 на Windows требует C++, на Apple использует Objective-C. Выбор шрифтов отдельно влияет на зависимости. |
| Весь [каталог](CMakeLists.txt) с `LMX_HEADLESS=ON` | GCC или Clang, CMake ≥ 3.26, одноконфигурационный генератор, Python ≥ 3.8, POSIX shell, GNU Make, nm, ar, ranlib, patch и проверка SHA-256. Научные форматы требуют MPI для C с mpicc, GNU m4 и iconv (в Linux с glibc входит в libc). Для графики по умолчанию нужен также SDK рендерера. |
| Отдельные [пакеты portable](portable/README.ru.md) | CMake ≥ 3.26 и компилятор C для самостоятельных целей. Выбор через `LMX_ONLY` позволяет обойтись без подготовки всего каталога. |

В Linux и macOS укажите в `TOOL` путь к готовому Tool. Из корня репозитория можно собрать оба варианта в разных папках и проверить список библиотек для второго варианта.

```sh
K=docs/com.mtk.map/http/network/kit
D=$(mktemp -d)
CC=cc LMX_DB_CLIENTS=0 sh "$K/build.sh" "$TOOL" "$D/sqlite"
CC=cc LMX_DB_CLIENTS=1 LMX_DB_BUILD="$D/db" sh "$K/build.sh" "$TOOL" "$D/clients"
cat "$D/db/libs"
```

Для [проверки воспроизводимости Tool](../../seed/README.md) в WSL Ubuntu служит `sh tools/build_from_seed.sh`. Если линкер не находит libatomic, путь к файлу задаёт `ATOMIC`. В [сценарии выпуска](../../docs/com.mtk.map/http/network/kit/release.sh) собственная [проба компоновки](../../docs/com.mtk.map/http/network/kit/portability/atomics.c) позволяет пропустить libatomic в Linux, когда компилятор уже обеспечивает нужные операции. Фактические зависимости ELF показывает `readelf -Wd "$D/clients/terminal/lmx_commander" | grep NEEDED`.

## Сборка без окон и аудиоустройств

| Выбор | [Commander](../../docs/com.mtk.map/http/network/kit/README.md) | [Полная коллекция](CMakeLists.txt) |
|---|---|---|
| `nographics` или `LMX_NO_GRAPHICS=1` | Только терминал. Выбор шрифтов и файла TTF пропускается | `-DLMX_NO_GRAPHICS=ON` исключает SDL3, зависящий от неё cute_sound, оконные диалоги и системные драйверы Sokol. Остаются программные кодеки и обработка изображений |
| `noaudio` или `LMX_NO_AUDIO=1` | Окно без плеера. Терминал по умолчанию не обращается к аудиоустройствам | `-DLMX_NO_AUDIO=ON` отключает драйверы устройств SDL и miniaudio и исключает cute_sound. Сохраняются WAV, MP3, FLAC, обработка сигнала и преобразование данных в памяти |

Ключи независимы. Для CMake переменные окружения задают начальные значения в новом каталоге. Старый режим `LMX_HEADLESS` сохраняет саму SDL и её невизуальные службы. Для сборки без SDL используйте именно `LMX_NO_GRAPHICS`. Затравочный Tool и сборка отдельных клиентов БД сами по себе не используют ни окно, ни аудиоустройства.

## Если нужны только пакеты исходников

[Пакеты portable](portable/README.ru.md) имеют [свой вход CMake](portable/CMakeLists.txt). Он читает реестр и собирает архивы по выбранным спискам. При подготовке пакетов llhttp и Dyad используются средства самого CMake, включая проверку хешей и подготовку копий. Для этой пары не требуется конфигурировать MPI, SDL, APR или запускать Python, Perl и patch. Отдельно сохраняются [наборы для HTTPS и проверки подписей](portable/https.cmake), которым нужны параметры сборки Commander. Наличие пакета в списке не гарантирует самостоятельной сборки каждого набора.

На Linux обе библиотеки собраны и прошли тесты CTest по этим командам.

```sh
P=$(mktemp -d)
CXX="$P/no-cxx" cmake -S third_party/lmx_c99_compact/portable -B "$P" \
  -D'LMX_ONLY=llhttp;dyad' -DCMAKE_DISABLE_FIND_PACKAGE_Python3=TRUE \
  -DCMAKE_DISABLE_FIND_PACKAGE_Perl=TRUE
cmake --build "$P" --parallel 1
ctest --test-dir "$P" --output-on-failure
```

## Где действительно есть второй язык

| Компонент | Когда появляется зависимость | Что остаётся у пользователя |
|---|---|---|
| [SDL3](vendor/sdl3/CMakeLists.txt) | Ветка `WINDOWS` вызывает `enable_language(CXX)`, добавляет [SDL_gameinput.cpp](vendor/sdl3/src/core/windows/SDL_gameinput.cpp) и другие файлы. Включается и компилятор ресурсов RC. На Apple код [файловой системы](vendor/sdl3/src/filesystem/cocoa/SDL_sysfilesystem.m), локали и части оконной системы компилируется с `-x objective-c`. Ветви Haiku и N-Gage также включают C++. | В окне Commander нужна собранная SDL3 и системные интерфейсы. Компиляторы на машине пользователя не требуются. Отключение видео через `LMX_HEADLESS` сохраняет саму SDL3, включая платформенную часть. |
| [ncfont для Windows](../../docs/com.mtk.map/lmx_commander/native/gui/font_win.sh) | Штатный порт [DirectWrite](../../docs/com.mtk.map/lmx_commander/native/gui/font_win.cpp) компилируется как C++14. Сценарий MinGW статически подключает libstdc++ и libgcc. | `ncfont.dll` и системный DirectWrite. Вариант с TTF рассмотрен ниже. |
| [ncfont для Linux](../../docs/com.mtk.map/lmx_commander/native/gui/build_font_linux.sh) | Порт написан на C99, через pkg-config получает Fontconfig, FreeType и HarfBuzz. При самостоятельной сборке [HarfBuzz](https://github.com/harfbuzz/harfbuzz/blob/main/meson.build) требуется C++. Порт может пользоваться готовым SDK. | Системные библиотеки шрифтов и сами шрифты. Наличие зависимости от libstdc++ проверяют у конкретных ELF. |
| [libsodium](cmake/Sodium.cmake) полного каталога | Внешняя сборка configure/make на проверенном Linux x86-64 включила отдельные исходники ассемблера [sandy2x](vendor/libsodium/src/libsodium/crypto_scalarmult/curve25519/sandy2x/) и [salsa20_xmm6-asm.S](vendor/libsodium/src/libsodium/crypto_stream/salsa20/xmm6/salsa20_xmm6-asm.S). Зависит от процессора и компилятора. Ключ `--disable-opt` их не исключил. | Эти объекты присутствуют в архиве. Какие из них войдут в исполняемый файл, решает компоновщик. В Commander действует свой список исходников. |
| [OpenSSL 3.5.10](vendor/openssl/CMakeLists.txt) | В Linux и macOS используются [исходники C](vendor/openssl/sources.cmake) и [готовые конфигурации](vendor/openssl/config/). Perl нужен при [повторной генерации файлов OpenSSL](https://github.com/openssl/openssl/blob/master/INSTALL.md), обычная сборка из дерева LMX обходится без него. | [Клиенты БД](../../lmx-dev/libraries/db/clients/CMakeLists.txt) статически подключают `libssl` и `libcrypto`. Устанавливать OpenSSL для запуска Commander не требуется. Загрузчик получает HTTPS через Mbed TLS. |
| [tinyfiledialogs](vendor/tinyfiledialogs/tinyfiledialogs.c) | Реализация C. При вызове диалога может искать внешнюю программу, включая AppleScript через osascript, kdialog, zenity, Python с Tk, D-Bus через Python или Perl и в отдельных функциях Windows PowerShell. | Это варианты для разных операций и платформ. Ни один интерпретатор из списка не обязателен для всех диалогов. В терминальном комплекте данной цели нет. |

**C11, Rust, Java и Fortran.** Для проверенного Linux-профиля обязательная компиляция на этих языках не выявлена. Поддержка атомарных операций, локальных данных потока или инструкций CPU может опираться на расширения компилятора. Даже принятые GCC флаги `-std=c99 -pedantic-errors` допускают `__asm__`, `__thread` и встроенные функции. Это существенно при переносе на TinyCC или иной компилятор.

### Что обнаруживает препроцессор

В Linux x86-64 проверены выбранные единицы трансляции с определениями и путями из `compile_commands.json`. Таблица показывает действующие ветви. Она не претендует на перечисление всех инструкций иных архитектур.

| Цель | Примеры, которые проходят через препроцессор GCC |
|---|---|
| Mbed TLS в каталоге | По умолчанию [MBEDTLS_HAVE_ASM](vendor/mbedtls/include/mbedtls/mbedtls_config.h) включён. В [aesni.c](vendor/mbedtls/library/aesni.c) и [bignum_core.c](vendor/mbedtls/library/bignum_core.c) есть ассемблерные вставки. [Профиль HTTPS Commander](../../lmx-dev/libraries/install/https/tls.h) и [его вариант Windows](../../lmx-dev/libraries/install/https/win/win_mbedtls.h) явно выключают ASM, AESNI, AESCE и PadLock. |
| OpenSSL для БД | В [профиле Linux x86-64](vendor/openssl/config/linux-x86_64/configuration.h) задан `OPENSSL_NO_ASM`. В режиме C99 с GCC [счётчики ссылок](vendor/openssl/include/internal/refcount.h) и [поддержка потоков](vendor/openssl/crypto/threads_pthread.c) используют встроенные функции `__atomic_*`. |
| Zstandard и LZMA SDK | В [zstd.c](extensions/archives/generated/zstd.c) даже при `ZSTD_DISABLE_ASM=1` остаётся встроенный `cpuid`. Аналогичная проверка есть в [CpuArch.c](vendor/lzma_sdk/C/CpuArch.c). Внешний ассемблерный файл компилировать для этих целей не нужно. |
| SLJIT и Liquid-DSP | В [SLJIT x86](vendor/sljit/sljit_src/sljitNativeX86_common.c) и [Liquid-DSP](vendor/liquid_dsp/src/core/src/runtime.c) активен `cpuid`. SLJIT также генерирует машинный код во время работы через собственный C API. |
| miniaudio, dr_flac, SDL3, gb | В [miniaudio](vendor/miniaudio/miniaudio.h) есть `cpuid` и `__atomic_*`, в [dr_flac](vendor/dr_libs/dr_flac.h) — `bsr`, в [SDL3](vendor/sdl3/src/cpuinfo/SDL_cpuinfo.c) — проверка CPU, в [gb](vendor/gb/gb.h) — `rep movsb`. Запрет SIMD в кодеке не исключает всех вставок. |
| WebP, stb, xxHash, заголовки curl | [WebP](vendor/libwebp/src/dsp/cpu.c) проверяет CPU через `cpuid`. В [stb_image_resize2](vendor/stb/stb_image_resize2.h), [xxHash](vendor/xxhash/xxhash.h) и [проверках типов curl](vendor/curl/include/curl/typecheck-gcc.h) встречается пустая строка `__asm__("")`. Даже без машинной инструкции нужен компилятор, понимающий это расширение, либо другая ветвь исходника. |
| SQLite и MongoDB | [SQLite](vendor/sqlite3/sqlite3.c) применяет `__atomic_load_n` и `__atomic_store_n`. Драйвер MongoDB использует [атомарные операции](vendor/mongo_c_driver/src/common/src/common-atomic-private.h) и [локальную переменную потока](vendor/mongo_c_driver/src/common/src/mlib/ckdint.h) с `__thread`. Возможность связать готовые объекты проверяется отдельно от выбора стандарта. |
| matio | В [safe-math.h](vendor/matio/src/safe-math.h) ветвь GNU с `__SIZEOF_INT128__` объявляет типы `__int128` и локально отключает предупреждение `-Wpedantic`. Эта ветвь подтверждена на ранее собранном профиле с HDF5. |
| Jansson, cute_net и TinyCBOR | При сборке Quiet заголовок [Jansson](vendor/jansson/src/jansson.h) раскрывает `__atomic_add_fetch` и `__atomic_sub_fetch`, а [cute_net](vendor/cute_headers/cute_net.h) использует `__thread`. В [TinyCBOR](vendor/tinycbor/src/cborpretty.c) исходник вызывает стандартный `fpclassify`. Появившийся при раскрытии этого макроса `_Generic` относится к системному math.h. |

## Шесть расширений с Python при конфигурации

Эти адаптеры запускают Python непосредственно через `execute_process`. Сгенерированные исходники и заголовки компилирует C-компилятор. Готовые библиотеки сами по себе не требуют Python для этих действий.

| Группа | Что именно делает Python и что выбирает CMake |
|---|---|
| [acoustic](extensions/acoustic/CMakeLists.txt) | [build_views.py](extensions/acoustic/cmake/build_views.py) готовит исходники Liquid-DSP и Quiet. Ещё нужны Jansson, libcorrect, C99 complex и pthreads. FFT встроена. |
| [geospatial](extensions/geospatial/CMakeLists.txt) | [H3](extensions/geospatial/cmake/h3_c99_view.py), [R-tree](extensions/geospatial/cmake/rtree_c99_view.py) и [minmea](extensions/geospatial/cmake/minmea_c99_view.py) получают адаптированные исходники. В R-tree выбран `RTREE_NOATOMICS`. Для geodesic и Shapelib берутся файлы C напрямую, без C++ утилит и тестов. |
| [media](extensions/media/CMakeLists.txt) | [generate_views.py](extensions/media/cmake/generate_views.py) готовит кодеки и заголовки, включая TinyMidiLoader и WebP. В [профиле WebP](extensions/media/cmake/WebP.cmake) отключены SIMD и генерация JS. Группа включает miniaudio, dr_libs, minimp3, TinySoundFont, pl_mpeg, jo_mpeg/gif/mp1, minih264, nestegg и h264bsd. |
| [network_extra](extensions/network_extra/CMakeLists.txt) | [prepare_libevent.py](extensions/network_extra/prepare_libevent.py) адаптирует libevent, OpenSSL у этой цели отключён. c-ares и mDNS используют C. При отдельном включении c-ares в клиентах БД адаптер libevent не вызывается. |
| [numeric_extra](extensions/numeric_extra/CMakeLists.txt) | Подготовка [LibBF](extensions/numeric_extra/prepare_libbf.py) и [LibTomFloat](extensions/numeric_extra/prepare_libtomfloat.py). В PCG выключены inline ASM и ветвь расширенной разрядности, в PFFFT отключён SIMD. SoftFloat, libfixmath, libfixmatrix, FP16, CMINPACK, imath и LibTomMath подключены как C. |
| [tensors](extensions/tensors/CMakeLists.txt) | [mint_view.py](extensions/tensors/scripts/mint_view.py) готовит заголовок Mint. Вариант Utensil для CPU готовит сам CMake. Обе цели заголовочные, отдельный архив, CUDA и OpenCL не нужны. |

## Серверные клиенты, научные форматы и платформы

[Сборка встроенного OpenSSL](cmake/BundledOpenSSL.cmake) запускается уже при настройке CMake, чтобы драйверы могли проверить компоновку. Заголовки и обе библиотеки попадают в `lmx-openssl/stage` внутри каталога сборки. В штатном профиле отключены Brotli, Zstd и zlib у самого OpenSSL. Для MongoDB zlib собирается отдельно из дерева LMX. Чтобы пропустить OpenSSL в общем каталоге, укажите одновременно `-DLMX_WITH_MYSQL=OFF -DLMX_DB_OPENSSL=OFF`.

| Группа | Выбранные цели, инструменты и исключения |
|---|---|
| [postgresql](extensions/postgresql/CMakeLists.txt) | CMake вызывает [build_libpq.py](extensions/postgresql/cmake/build_libpq.py) на шагах `configure` и `build`. Python ≥ 3.8 готовит копии исходников, запускает configure и GNU Make, проверяет флаги C99 и отбирает объектные файлы для статического архива POSIX. Нужны GCC или Clang, sh, nm, ar и ranlib. Интерпретатор в libpq не включается. На POSIX исключены серверный `tas.s` и требования Bison, Flex, Perl и m4. Для MinGW из исходников CMake требует Bison, Flex, Perl, m4 и windres. [Готовая DLL](extensions/postgresql/cmake/PrebuiltWindows.cmake) для совпадающей пары MinGW x64 и MSVCRT выбирается до поиска этих инструментов. Пользователю такого приложения нужна libpq.dll. |
| [mysql](extensions/mysql/CMakeLists.txt) | Десять файлов C библиотеки Trilogy, POSIX-сокеты и встроенный OpenSSL 3.5.10. Ruby, mysql и libmysqlclient не требуются. В каталоге `LMX_WITH_MYSQL=AUTO` выбирает нативные Linux и macOS, `OFF` исключает цель, `ON` требует её присутствия. В сборке клиентов Commander используется `ON`. |
| [databases](extensions/databases/CMakeLists.txt) | hiredis, libbson и libmongoc. [Адаптер MongoDB](extensions/databases/cmake/MongoC.cmake) отключает поиск C++, тесты, SASL, AWS и клиентское шифрование полей. В общем каталоге TLS для MongoDB и libpq по умолчанию выключен. При `LMX_DB_OPENSSL=ON` обе цели используют встроенный OpenSSL 3.5.10 вместе с Trilogy. В Commander этот профиль включён для трёх серверных клиентов. hiredis в их число не входит. |
| [scientific_hdf5](extensions/scientific_hdf5/CMakeLists.txt) | Дочерняя сборка CMake, HDF5 и HL, zlib, потоки, по умолчанию MPI C. [Подготовка копии](extensions/scientific_hdf5/prepare_view.cmake) заменяет исходное требование C11 на C99. `HAVE_STDATOMIC_H=0`, привязки C++, Fortran, Java и программы отключены. Отдельную цель можно собрать с `LMX_HDF5_PARALLEL=OFF`. |
| [scientific_pnetcdf](extensions/scientific_pnetcdf/CMakeLists.txt) | PnetCDF требует MPI C с mpicc, POSIX, sh, Make, GNU m4. В [configure](extensions/scientific_pnetcdf/configure_local.cmake) переданы `--disable-cxx --disable-fortran`. Для [сборки](extensions/scientific_pnetcdf/build_local.cmake) нужны только выбранные каталоги C и сгенерированные заголовки. |
| [scientific_netcdf](extensions/scientific_netcdf/CMakeLists.txt) | netCDF-C использует HDF5 HL, PnetCDF, libxml2, curl, zlib, MPI C. [Подготовка копии](extensions/scientific_netcdf/prepare_netcdf.cmake) удаляет CXX из объявления проекта. Для [libxml2](vendor/libxml2/CMakeLists.txt) стоит `LIBXML2_WITH_PYTHON=OFF`, а `LIBXML2_WITH_ICONV` по умолчанию включён. Вне системной libc для iconv нужна отдельная библиотека. Параллельные тесты используют mpiexec. |
| [platform_extra](extensions/platform_extra/CMakeLists.txt) | Статическая SDL3, по умолчанию ещё APR и APR-util. Для последних нужны POSIX, готовые configure, sh и Make. APR-util получает Expat и при соответствующей проверке libcrypt. Системные драйверы БД, LDAP и криптография APR-util выключены. Отдельный профиль SDL допускает `LMX_PLATFORM_BUILD_APR=OFF`. |
| [bundles_extra](extensions/bundles_extra/CMakeLists.txt) | gb, части cute_headers и EA libc компилируются как C. Для `cute_sound` по умолчанию используется доступная SDL3 со всеми её платформенными требованиями. Отдельно управляется через `LMX_BUNDLES_WITH_SOUND`. |
| [graphics](extensions/graphics/CMakeLists.txt) | QOI, LodePNG, libspng, tpng, TJpgDec, nanojpeg, gifdec, msf_gif, Olive, microui и Nuklear. Файл [lodepng.cpp](vendor/lodepng/lodepng.cpp) копируется как `lodepng.c` и компилируется в режиме C. Sokol выбирает GLCORE, GLES3 или Vulkan и соответствующий SDK. `LMX_HEADLESS=ON` исключает реализацию рендерера. |
| [knowledge_extra](extensions/knowledge_extra/CMakeLists.txt) | libLBFGS, libdmtx, PCRE2 8-bit без JIT, TIFF, XLS, MAT. [Интеграция форматов](extensions/knowledge_extra/Formats.cmake) заменяет `LANGUAGES C CXX` на C для TIFF, отключает tiff-cxx, не включает средства matio на C++ или Fortran. MAT73 использует HDF5, если эта цель доступна. |

В корневом проекте научные группы конфигурируются даже при последующем выборе одного `--target`. Отключить только параллельный HDF5 недостаточно для удаления MPI. При сборке всей коллекции нужны PnetCDF и netCDF-C. zlib, curl и Expat берутся из дерева. При самостоятельной настройке отдельных расширений их адаптеры могут искать системные пакеты, если соответствующие цели LMX ещё не созданы. Варианты MinGW отдельных компонентов не гарантируют сборку всей коллекции в Windows.

## Остальные расширения

Для перечисленных ниже реализаций используется C99. В правой колонке отмечены дополнительные условия конкретных целей, включая генераторы, которые можно пропустить при использовании готовых файлов.

| Группа | Состав и условия |
|---|---|
| [archives](extensions/archives/CMakeLists.txt) | kuba_zip, Zstd, C-часть LZMA SDK, CMP, MPack и Nanopb. Кодек Nanopb берёт три файла `pb_*.c`, включён `PB_C99_STATIC_ASSERT`. Генерация из новых схем protobuf в эту цель не входит. |
| [catalog_checks](extensions/catalog_checks/CMakeLists.txt) | Пять проверочных программ C, компонуются с `LMX::all` при `LMX_BUILD_CATALOG_CHECKS=ON`. Это проверки, без отдельного библиотечного API. |
| [channel_codes](extensions/channel_codes/CMakeLists.txt) | libcorrect и интерфейс FEC на C. |
| [control_extra](extensions/control_extra/CMakeLists.txt) | Fusion, fixkalman с fixmath/fixmatrix, PID, libcanard, nanoMODBUS, coreMQTT и ядро lwIP. |
| [core_helpers](extensions/core_helpers/CMakeLists.txt) | Ryu и TLSF. Выбраны готовые исходники C. |
| [documents](extensions/documents/CMakeLists.txt) | PDFGen, MD4C, Gumbo, yxml, ezxml, tomlc99, LibYAML, cgltf и fast_obj. Адаптированные копии и конфигурационные заголовки создаёт CMake. |
| [embeddings](extensions/embeddings/CMakeLists.txt) | Объединение векторов по идентификаторам токенов. Python, ggml и загрузка модели не требуются. |
| [extras](extensions/extras/CMakeLists.txt) | whereami, tiny-regex-c, qrcodegen, quirc, cglm, tinyfiledialogs. Для последней библиотеки см. варианты запуска диалогов выше. |
| [genann](extensions/genann/CMakeLists.txt), [kann](extensions/kann/CMakeLists.txt), [micro_mlp](extensions/micro_mlp/CMakeLists.txt) | Genann, графы KANN и чтение данных, Tinn и afan. Для KANN доступны потоки и zlib. Обучающий скрипт Python для компиляции целей не нужен. |
| [nnabla_c_runtime](extensions/nnabla_c_runtime/CMakeLists.txt), [nnom](extensions/nnom/CMakeLists.txt) | Исполнение моделей на CPU с готовыми заголовками. Не запускается Python для преобразования моделей, не собирается C++ фреймворк NNabla. Подготовка пользовательской модели — отдельный этап. |
| [http_parser](extensions/http_parser/CMakeLists.txt) | [Адаптер CMake](extensions/http_parser/cmake/prepare_view.cmake) обрабатывает готовые файлы llhttp на C. Цель обходится без Python, Node.js и TypeScript. |
| [netsurf_extra](extensions/netsurf_extra/CMakeLists.txt) | libwapcaplet, libparserutils, libhubbub, libdom, libcss, libnsbmp, libnsgif и libsvgtiny. Используются [готовые таблицы](extensions/netsurf_extra/generated/) и Expat из каталога либо внешний. Генератор css_property_parser_gen исключён. |
| [orbits](extensions/orbits/CMakeLists.txt) | SGP4 и обработка времени TLE реализованы на C. |
| [pdf_extra](extensions/pdf_extra/CMakeLists.txt) | PDFio с zlib. |
| [science_extra](extensions/science_extra/CMakeLists.txt) | liblsoda и ERFA. Для этих реализаций не нужен компилятор Fortran. |
| [sqlite_vec](extensions/sqlite_vec/CMakeLists.txt) | Расширение SQLite на C. По умолчанию SIMD=NONE, вариант AVX требует подходящих флагов и процессора x86. |
| [storage_extra](extensions/storage_extra/CMakeLists.txt) | littlefs, Heatshrink, QCBOR, TinyCBOR, FatFs, SPIFFS и FlashDB. Подготовку копий выполняет CMake. |
| [systems](extensions/systems/CMakeLists.txt) | [Подготовка Dyad](extensions/systems/prepare_dyad.sh) на POSIX использует sh, patch и проверку SHA-256. Для хеширования достаточно sha256sum, Perl не обязателен. Для libvterm таблицы уже сгенерированы. В группе также ENet, Monocypher, miniz, LZ4, microtar, cJSON, jsmn, tinydir, TinyCThread и libssh2. TinyCThread предоставляет API потоков в стиле C11. |
| [text_hash_extra](extensions/text_hash_extra/CMakeLists.txt) | divsufsort 32/64, libtess2, libccd, inih, isocline, libunibreak и xxHash. |
| [text_paths](extensions/text_paths/CMakeLists.txt) | cwalk и заголовки UTF-8. |
| [xlsxio](extensions/xlsxio/CMakeLists.txt) | XLSX I/O, MiniZip из zlib, Expat и потоки. Для [проверки ZIP/XML](extensions/xlsxio/cmake/Tests.cmake) указан Python. Профиль отключает тесты и [фаззеры Expat с C++17](vendor/expat/CMakeLists.txt). |

## Базовые библиотеки за пределами extensions

| Цели | Как они собираются |
|---|---|
| [curl и zlib](cmake/CURL_ZLIB.cmake), [Mbed TLS](cmake/MbedTLS.cmake), [libssh2](extensions/systems/cmake/LibSSH2.cmake) | Статические цели. Для curl выключены Rustls, OpenSSL, программа curl, документация и поиск Perl. Mbed TLS использует pthreads. `GEN_FILES=OFF`, тесты и примеры выключены, [обнаружение Python](vendor/mbedtls/CMakeLists.txt) для диагностики возможно. |
| [libsodium](cmake/Sodium.cmake), [SQLite](cmake/SQLite.cmake) | У первой собственные configure, Make, sh, ar, ranlib и выбор инструкций для процессора. У второй готовая амальгамация C. Сборка SQLite из исходной грамматики здесь не выполняется. |
| [decNumber и SLJIT](cmake/RuntimeExtras.cmake), [stb](cmake/STB.cmake), [STC](cmake/STC.cmake), [klib](cmake/KLIB.cmake) | Цели на C и заголовки. Для расширений klib могут потребоваться системные потоки, POSIX, zlib и curl. |
| [Точные вычисления](cmake/Precision.cmake) | LibTomMath, MPDecimal в режиме ANSI с отключёнными ассемблерными путями и переносимыми вариантами преобразования 128-битных чисел. |
| [Математика](cmake/Scientific.cmake) и [квадратуры](cmake/Quadrature.cmake) | linmath, KissFFT, TinySpline с Parson, wavelib, CMPFIT, генераторы, Cephes, CQuadpack, Stroud, Sparse Grid HW и Sobol. Используется C. Привязки SWIG и компиляторы C++ или Fortran не вызываются. |

## Что нужно непосредственно Commander

[Основной сценарий](../../docs/com.mtk.map/lmx_commander/native/build.sh) переводит модули LMX в C, собирает выбранные исходники и подключает библиотеки пакетов. Перечень зависимостей всего `LMX::all` к этому продукту неприменим.

| Вариант | Машина сборки | Машина пользователя |
|---|---|---|
| Терминал с `LMX_DB_CLIENTS=0` | [Каталог приложения](../../tools/lmx_dev/target_row.sh) при первом запуске собирается на хосте через [сценарий HTTP](../../docs/com.mtk.map/http/app/check/build.sh) с подготовкой Dyad. При кросс-сборке Windows на Linux компилятор хоста задаётся через `HOSTCC`, целевой — `CC=x86_64-win32-tcc`. На Mac обычно используется Clang. | Встроены SQLite, libvterm, decNumber, cJSON, miniz и код пакетов. Команда `--run` использует интерпретатор LMX в Commander. Для команд оболочки нужны /bin/sh или cmd.exe. Внешний Python для самого запуска и `lmx check` не требуется. |
| [HTTP](../../docs/com.mtk.map/http/app/http.sources), [crypto](../../lmx-dev/libraries/crypto/crypto.sources), [install](../../lmx-dev/libraries/install/install.sources) | Сборщик использует исходники llhttp, Dyad и файлы C из libsodium. На ARM64 для Argon2 имеется реализация с NEON. Отдельные `.S` полной libsodium сюда не включены. [HTTPS](../../lmx-dev/libraries/install/https/build.sh) собирает libcurl, Mbed TLS и часть zlib, на [Windows](../../lmx-dev/libraries/install/https/win.sh) дополнительно применяется слой совместимости. | Для HTTPS нужны доверенные сертификаты. Программы curl, openssl, unzip, компилятор и SDK не нужны для работы загрузчика. |
| [Клиенты серверных БД](../../lmx-dev/libraries/db/clients/README.md) | [Обработчик пакетов](../../tools/lmx_dev/packages.sh) запускает [сборку клиентов](../../lmx-dev/libraries/db/clients/build.sh), когда сгенерированный C подключает `lmx_clients.h`. Встроены OpenSSL 3.5.10 и zlib. При `LMX_DB_CARES=ON` (по умолчанию в Linux) используется c-ares из дерева. При `OFF` (по умолчанию в macOS) используется системный резолвер. | Встроены клиенты PostgreSQL, MySQL и MongoDB. Системные сервисы DNS, сети и потоков остаются нужны. В Linux при `LMX_DB_CARES=OFF` добавляется libresolv. Утилиты psql, mysql и mongosh не требуются. В полной сборке LMX для Windows все три клиента также встроены. |
| [Окно](../../docs/com.mtk.map/lmx_commander/native/gui/build_sdl.sh) с `NC_SDL=1` | Отдельная сборка разделяемой SDL3 с системным SDK. Применяются платформенные языки из таблицы выше. В Linux выбираются X11 и/или Wayland, на Mac — Metal. [Изображения](../../docs/com.mtk.map/lmx_commander/native/gui/build_image.sh) собираются как C99 со stb, miniz и WebP. | [В комплект окна](../../docs/com.mtk.map/http/network/kit/runtime.sh) входят SDL3, ncfont и nc_image. Нужны системные видеодрайверы. Для звука встроена [miniaudio](../../docs/com.mtk.map/lmx_commander/native/audio/enabled.lm2), которая может открывать драйверы динамически. |
| [Варианты ncfont](../../docs/com.mtk.map/lmx_commander/native/gui/FONTS.md) | Помимо стандартных Linux и Windows из таблицы выше, [порт macOS](../../docs/com.mtk.map/lmx_commander/native/gui/font_mac.sh) использует C99 и CoreText, CoreGraphics, CoreFoundation. При явном `NC_FONT_TTF` [вариант stb](../../docs/com.mtk.map/lmx_commander/native/gui/font_stb.sh) собирает C99 и встраивает предоставленный доверенный моноширинный TrueType. | Вариант stb снимает зависимости системного шрифтового порта, включая C++ для ncfont на Windows. Требования SDL3 сохраняются. Отдельно проверяются права на поставку шрифта и качество отображения. |
| [Выпуск](../../docs/com.mtk.map/http/network/kit/release.sh) и [проверки](../../docs/com.mtk.map/http/network/kit/check.sh) | Для ZIP нужны zip, unzip и [проверка SHA-256](../../docs/com.mtk.map/http/network/kit/digest.sh). Для Linux нужен readelf, для Windows — objdump, для macOS — otool и nm. В Linux x86-64 для выпуска используется musl-gcc либо `MUSL_CC`. Для окна нужен [комплект SDL](../../docs/com.mtk.map/lmx_commander/native/gui/prepare-musl.sh). Для `RELEASE_TARGET=win` на Linux нужен кросс-компилятор MinGW-w64. Тесты documents и keyboard используют Python-адаптер MCP. | Интерпретатор Python и компиляторы распространяются как [отдельно устанавливаемые инструменты](../../lmx-dev/libraries/install/TOOLS.md). |

## Как повторить проверку

Запускать из корня репозитория в Linux с установленными инструментами и SDK MPI для C. Указать путь к mpicc через `-DMPI_C_COMPILER=...`, если он вне PATH. Для проверки отсутствия обязательного C++ в верхней конфигурации намеренно задан несуществующий компилятор.

```sh
S=third_party/lmx_c99_compact
B=$(mktemp -d)
CXX="$B/no-cxx" cmake -S "$S" -B "$B" -G 'Unix Makefiles' \
  -DLMX_HEADLESS=ON -DLMX_BUILD_CATALOG_CHECKS=ON -DLMX_EXTERNAL_JOBS=1 \
  -DCMAKE_BUILD_TYPE=MinSizeRel -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
python3 - "$B" <<'PY'
from collections import Counter
from pathlib import Path
import json, re, sys
for db in Path(sys.argv[1]).rglob("compile_commands.json"):
    entries = json.loads(db.read_text())
    print(db, len(entries), Counter(Path(x["file"]).suffix for x in entries))
    for row in entries:
        flags = row["command"]
        if set(re.findall(r"-std=([^ ]+)", flags)) != {"c99"} or "-pedantic-errors" not in flags:
            print("check", row["file"], flags)
PY
cat "$B/extensions/catalog_checks/CMakeFiles/lmx_catalog_check_base.dir/link.txt"
cmake --build "$B" --target lmx_llhttp lmx_sodium_build --parallel 1
ar t "$B/libsodium-stage/lib/libsodium.a" | grep -E 'salsa20_xmm6-asm|libsodium_la-sandy2x'
```

Чтобы проверить конкретную ветвь препроцессора, берут строку из базы команд и заменяют вывод объектного файла на `-E`. Например, для Zstandard на Linux x86-64 можно увидеть строки с `cpuid`.

```sh
python3 - "$B/compile_commands.json" <<'PY'
import json, shlex, subprocess, sys
for row in json.load(open(sys.argv[1])):
    if row["file"].endswith("/archives/generated/zstd.c"):
        args = shlex.split(row["command"])
        args = args[:args.index("-o")] + ["-E", row["file"]]
        source = subprocess.check_output(args, cwd=row["directory"], text=True)
        print(*(line.strip() for line in source.splitlines() if "__asm__" in line and "cpuid" in line), sep="\n")
PY
```

**Пределы проверки.** До включения исходников OpenSSL верхняя база на Linux x86-64 с GCC 14 и CMake 3.31.10 содержала 3437 команд, все для файлов `.c` с `-std=c99 -pedantic-errors`. Отдельно проверены дочерние базы HDF5 (382), netCDF-C (178) и libxml2 (38), в них также только C99. В той конфигурации собраны цели `lmx_llhttp` и `lmx_sodium_build`. Базы научных библиотек создаются на этапе `cmake --build`.

У OpenSSL своя база команд. Её можно получить без сборки всего каталога командой `cmake -S "$S/vendor/openssl" -B "$B/ssl-check" -DBUILD_TESTING=OFF -DCMAKE_BUILD_TYPE=Release -DCMAKE_EXPORT_COMPILE_COMMANDS=ON`. В проверенной конфигурации Linux x86-64 получено 1016 команд C99 (965 для crypto и 51 для ssl). Этот профиль не задаёт `-pedantic-errors`, поэтому приведённая выше проверка флагов отметит его строки. Это результат конфигурации. Компоновку конечной программы проверяют отдельно.

Собственные вызовы configure/make у libsodium, libpq, PnetCDF, APR и APR-util в верхнюю базу не попадают. Для них нужно изучить параметры внешнего проекта и журнал соответствующей сборки. У libpq в POSIX журнал компиляции находится в `extensions/postgresql/no-tls/upstream-build/lmx-compile-audit.json`. При `LMX_DB_OPENSSL=ON` вместо `no-tls` используется подкаталог `openssl`. Для MinGW при сборке из исходников путь остаётся `extensions/postgresql/upstream-build/lmx-compile-audit.json`. У программ проверяют итоговые [таблицы импортов](../../docs/com.mtk.map/http/network/kit/portability/README.md). Динамическую загрузку по запросу проверяют дополнительно по коду соответствующей функции.
