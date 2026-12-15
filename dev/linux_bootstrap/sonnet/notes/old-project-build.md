# Старый проект: как один сид C и одно описание сборки дают Windows и Linux

Request ID: SONNET-HAIKU-WSL-20261204-01, задание C. Только чтение. Корень: `C:/Nyasha_Planet/lingvamyxa_old_worked_version/`. Ничего не запускал: все выводы — по чтению файлов и по `git ls-files`/`grep`.

## 0. Что есть и чего нет

- Есть: `CMakeLists.txt` (791 строка), `CMakePresets.json` (64), `cmake/` (`ExtractThirdPartyZips.cmake`, `LingvamyxaThirdParty.cmake`, `vcpkg/`, `vcpkg-sources/`), `buildCore.lm0.sh` (102), `buildCore.lm0.bat` (115), `.gitignore`, `lm1/build/`, `lm2/`.
- **Нет:** `tools/run_self_build.sh` и `tools/bootstrap_l1.sh` — в старом проекте каталога `tools/` нет.

## 1. Один сид: одни и те же файлы для всех платформ

- Сид — шесть файлов в `lm1/build/`, список одинаков в обоих скриптах: `buildCore.lm0.sh:46–51` (`parser_source="lm1/build/parser.lm1.c"`, `own_source`, `trans_source`, `make_source`, `finalize_source`, `build_core_source`); `buildCore.lm0.bat` — те же имена в блоке `PARSER_SOURCE` … `BUILD_CORE_SOURCE` (`bat:43–70`, проверка `if not exist` с `exit /b 1`).
- CMake берёт тот же каталог: `CMakeLists.txt:329` `set(LM1_GENERATED_DIR "${CMAKE_CURRENT_SOURCE_DIR}/lm1/build")`, и далее имена файлов `:330–341`.
- Сид сам генерируется из L2 и обновляется отдельными целями: `CMakeLists.txt:528–538` `refresh_own_lm1` — `trans.lm0` переводит `lm2/own.lm2` в `lm1/build/own.lm1.c`; аналогично `refresh_trans_lm1` (541–), `refresh_parser_lm1` (555–).

**Механизм переносимости — не разные файлы, а препроцессор внутри одного сгенерированного C.** Имён, указывающих на платформу, в `lm1/build` и `lm2/` нет (поиск по `win|posix|linux|mac|darwin|unix|platform` — пусто). Ветки лежат в самом сгенерированном коде:
- `lm1/build/own.lm1.c:455` `#define LM_THREAD_PROVIDER_WIN32 2`.
- `lm1/build/own.lm1.c:945` `#if LM_THREAD_PROVIDER == LM_THREAD_PROVIDER_PTHREAD || (LM_THREAD_PROVIDER == LM_THREAD_PROVIDER_AUTO && !defined(_WIN32) && (defined(__APPLE__) …`
- `lm1/build/own.lm1.c:946` `#if defined(_WIN32)`.
- Источник этих ветвей — L2: `lm2/own.lm2:207–209` (`` `defined(_WIN32)`: ``) и `lm2/own.lm2:342–344` (`` `LM_THREAD_PROVIDER == LM_THREAD_PROVIDER_WIN32 || … defined(_WIN32))` `` и `` `!defined(_WIN32)`: ``).
- Всего `_WIN32`/`__linux__`/`__APPLE__` в `lm1/build/*.c`: own 8, finalize 3, trans 3, trans_library 3, vcpkgFetch 3, make 2, buildCore 1, rest_lmx_http_client 1. В `lm2/`: `own.lm2`, `make.lm2`, `rest_lmx_http_client.lm2`, `trans_l1_top_level.lm2`.

## 2. Выбор компилятора и суффикс `.exe`

**CMake.** Компилятор задаёт пресет (см. раздел 5): `CMakePresets.json:12–14` — `CMAKE_C_COMPILER` = `C:/Qt/Tools/mingw1310_64/bin/gcc.exe`, `CMAKE_CXX_COMPILER` = `…/g++.exe`, `CMAKE_MAKE_PROGRAM` = `…/mingw32-make.exe`; генератор `CMakePresets.json:8` `"generator": "MinGW Makefiles"`. Суффикс CMake добавляет сам: `CMakeLists.txt:740` `"${LM0_TRUSTED_DIR}/buildCore.lm0${CMAKE_EXECUTABLE_SUFFIX}"`.

**`buildCore.lm0.sh`.** Компилятор и утилиты — переменные с умолчаниями: `sh:7` `: "${LM_CMAKE:=cmake}"`, `sh:8` `: "${LM_CC:=gcc}"`, `sh:9–10` `LM_AR`, `LM_RANLIB`. Выходные имена **без суффикса**: `sh:97–100` `-o build/lm0/trans.lm0`, `…/make.lm0`, `…/finalize.lm0`, `…/buildCore.lm0`. Поведение gcc при `-o name` без `.exe` в этом тексте не проверено.

**`buildCore.lm0.bat`.** Пути по умолчанию — Windows-инструменты Qt: `bat:7` `set "LM_CMAKE=C:\Qt\Tools\CMake_64\bin\cmake.exe"`, `bat:8` `…\gcc.exe`, `bat:9–10` `ar.exe`, `ranlib.exe`. Суффикс **явный**: `bat:110` `-o build\lm0\trans.lm0.exe`, `bat:111` `make.lm0.exe`, `bat:112` `finalize.lm0.exe`, `bat:113` `buildCore.lm0.exe`.

## 3. Потоки: платформенный выбор провайдера

**CMake** (`CMakeLists.txt`):
- `:27` `set(LM_THREAD_PROVIDER "auto" CACHE STRING …)` — умолчание `auto`.
- `:72–79`: при `auto` — `if (WIN32) set(LM_THREAD_PROVIDER_RESOLVED win32) elseif (UNIX) … pthread … else() … single`.
- `:84–88`: `pthread` требует `UNIX`, `win32` требует `WIN32` (`FATAL_ERROR`).
- `:92–94`: `target_compile_definitions(lm_thread_provider INTERFACE "LM_THREAD_PROVIDER=LM_THREAD_PROVIDER_${LM_THREAD_PROVIDER_DEFINE_SUFFIX}")`.
- `:96–100`: для `pthread` — `find_package(Threads REQUIRED)`.

**`buildCore.lm0.sh`**:
- `sh:11` `: "${LM_THREAD_PROVIDER:=single}"` — умолчание **`single`**, а не `auto`.
- `sh:14–19`: при `auto` — `uname -s`: `CYGWIN*|MINGW*|MSYS*) thread_provider=win32`; `Darwin|Linux|FreeBSD|…) thread_provider=pthread`; иначе `single`.
- `sh:31–44`: `pthread` → `-DLM_THREAD_PROVIDER=LM_THREAD_PROVIDER_PTHREAD` и `-pthread`; `win32` → `…_WIN32`, без флага; `single` → `…_SINGLE`.

**`buildCore.lm0.bat`**:
- `bat:11` `if not defined LM_THREAD_PROVIDER set "LM_THREAD_PROVIDER=single"` — умолчание `single`.
- `bat:14` `if /I "%LM_THREAD_PROVIDER%"=="auto" set "THREAD_PROVIDER=win32"` — `auto` всегда `win32`, без проверки платформы.
- `bat:26–27`: `pthread` — `-pthread` и в компиляции, и в линковке; `bat:29–30` `win32`; `bat:32–33` `single`.

**Расхождение:** по умолчанию CMake выбирает провайдер по платформе (`auto`), скрипты — `single`. Один и тот же сид, собранный только скриптом без переменной окружения, получит `single`.

## 4. Флаги по платформам

- Общие для `.sh` и `.bat`: `-std=c99 -Wall -Wextra -Wpedantic` (`sh:89`, `sh:93`, `sh:97–100`; `bat:97–113`).
- `-D_POSIX_C_SOURCE=200809L`: `sh:84` `posix_feature_define="-D_POSIX_C_SOURCE=200809L"` и во всех компиляциях `.sh`. В `buildCore.lm0.bat` такой define **нет** (проверено: 0 совпадений).
- CMake: `CMakeLists.txt:10–12` C99 без расширений (`CMAKE_C_EXTENSIONS OFF`), `:14–16` C++17. Предупреждения: `if (MSVC) … /W4 else() … -Wall -Wextra -Wpedantic` (`:409–412`, и так же `:436–439`, `:471–474`, `:505–508`).
- Сторонние библиотеки (`cmake/LingvamyxaThirdParty.cmake`) — платформенные ветки:
  - `:25–33` `lm_path_to_sh`: `if (WIN32 AND normalized_path MATCHES "^([A-Za-z]):/(.*)$")` — путь `C:/…` переводится в `/c/…` для POSIX-оболочки.
  - `:38` `if (WIN32)` — поиск MSYS2 (`msys2_roots`, `$ENV{VCPKG_ROOT}/downloads/tools/msys2`).
  - `:105–116` autotools-библиотеки собираются через `"${LM_POSIX_SH}" -lc "${configure_line}"` (строка `:108` `… configure --disable-shared --enable-static …`).
  - `:175–177` sqlite: `if (WIN32) target_compile_definitions(sqlite3_bundled PRIVATE SQLITE_OS_WIN=1)`.
  - `:206–208` civetweb: `if (WIN32) target_link_libraries(civetweb_bundled PUBLIC ws2_32)`.
  - `:254–262` libsodium: `if (WIN32)` → `HAVE_RAISE=1`, `HAVE_SYS_PARAM_H=1`, `advapi32`; `:280` `if (NOT MSVC)` → `-fvisibility=hidden -fno-strict-aliasing`.
  - `:352–359` curl: `if (WIN32)` → `CURL_ENABLE_SSL ON`, `CURL_USE_SCHANNEL ON`, `CURL_WINDOWS_SSPI ON`; `else()` → `CURL_ENABLE_SSL OFF`.
- REST-клиент (`CMakeLists.txt:210–226`): `auto` → `WIN32` → `winhttp`; `UNIX` → `libcurl`; иначе `none` с сообщением. `:234` `winhttp` требует `WIN32`. Сервер (`:29–36`, список значений в `:36` `auto none civetweb`).

## 5. Пресеты

- Только два конфигурационных пресета: `lmx-debug` (`CMakePresets.json:4–22`, `"displayName": "LMX Debug (MinGW)"` в `:6`) и `lmx-debug-buildcore-full` (`:23–32`, `"inherits": "lmx-debug"`, `:30` `"LINGVAMYXA_BUILDCORE_ARGS": "--full"`).
- Оба используют MinGW-пути `C:/Qt/Tools/mingw1310_64` (`:12–14`).
- Пресета для Linux нет. Сборочные пресеты `:34–63`: `lmx-debug` (цели `printTree.lm0`, `trans.lm0`, `make.lm0`, `vcpkgFetch.lm0`, `buildCore.lm0`), `run-buildcore`, `run-buildcore-full`.
- Вывод: Linux в этом проекте идёт либо через `cmake` без пресета, либо через `buildCore.lm0.sh`.

## 6. Как проверяется, что результат одинаков

**В старом проекте такой проверки нет.**
- Тестов нет: по `CMakeLists.txt` и `cmake/*.cmake` поиск `enable_testing|add_test|ctest|CTest` пуст.
- Сравнения байтов или хешей нет: поиск `cmp|sha|hash|fixed|diff` по скриптам и cmake даёт только `cmake/LingvamyxaThirdParty.cmake:116` `COMMAND ${CMAKE_COMMAND} -E copy_if_different "${prefix_lib}" "${output_lib}"`. Это копирование при отличии, а не проверка результата.
- Есть только проверки по ходу сборки: `sh:2` `set -eu`; каждый шаг `bat` с `|| exit /b 1`; наличие исходников (`sh:53–58`, `bat:43–70`), компилятора и утилит (`sh:60–82`, `bat:73–95`).

## 7. Наблюдения по переносимости, которые видно по тексту

1. **Сгенерированные файлы не все в git.** `git ls-files lm1/build` даёт 8 файлов: `buildCore`, `finalize`, `make`, `own`, `parser`, `rest_lmx_http_client`, `rest_lmx_http_server`, `trans` (`.lm1.c`). В `.gitignore` строки `70–79`: `!lm1/build/`, `lm1/build/*`, и явные исключения только для этих восьми. `printTree.lm1.c`, `vcpkgFetch.lm1.c` и `trans_library.lm1.c` на диске есть, но не отслеживаются. CMake ссылается на `printTree` и `vcpkgFetch` (`CMakeLists.txt:333`, `:335`, `:607–611`, `:635–639`, `:669–671`, `:692`, `:754`). На чистом клоне эти файлы отсутствуют. Сборку не запускал.
2. **Умолчания разные:** CMake — `auto`, скрипты — `single` (разделы 3).
3. **`.bat` сводит `auto` к `win32`** без проверки платформы (`bat:14`); `.sh` определяет её через `uname` (`sh:14–19`).
4. **Флаги различаются:** `.sh` даёт `-D_POSIX_C_SOURCE=200809L`, `.bat` — нет (раздел 4).
5. **Пресеты только MinGW** с путями `C:/Qt/…` (раздел 5).
6. **Проверки результата нет** (раздел 6).

## 8. Сводка механизмов переносимости

- Один сид C (`lm1/build/*.lm1.c`) и одно описание сборки (`CMakeLists.txt`, либо `buildCore.lm0.sh`/`.bat` с тем же списком файлов).
- Платформа выбирается **препроцессором внутри сгенерированного C** (`#if defined(_WIN32)` и макрос `LM_THREAD_PROVIDER`), а не разными файлами.
- Платформа для сборки выбирается: в CMake — `WIN32`/`UNIX`; в `.sh` — `uname`; в `.bat` — константа.
- Суффикс `.exe`: в CMake через `CMAKE_EXECUTABLE_SUFFIX`, в `.bat` явно, в `.sh` не указан.
- Сторонние библиотеки: `if (WIN32)`-ветки в `cmake/LingvamyxaThirdParty.cmake`.
