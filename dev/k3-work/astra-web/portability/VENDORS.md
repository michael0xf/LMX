# Щ1. Зависимости библиотек third_party

[Ядро](KERNEL.md) · [Реестр исходников](../../../../third_party/lmx_c99_compact/SOURCES.json) · [Сборка коллекции](../../../../third_party/lmx_c99_compact/CMakeLists.txt) · [Комплект Commander](../../../../docs/com.mtk.map/http/network/kit/INVENTORY.md)

27 декабря 2026 года, срез `fceab2ba9`, ядро 225. В описи 181 запись исходного реестра, 170 каталогов `vendor`, отдельная копия SLJIT и обе поставляемые Windows DLL. Таблица сопоставляет исходники с рецептами сборки. Полная пересборка коллекции и запуск каждого компонента на всех платформах в эту проверку не входили.

## Что определяет требования

**Текстовый Commander.** Наличие SDL3 в дереве исходников само по себе не обязывает программу загружать графическую библиотеку. И наоборот, отсутствие звуковых библиотек в списке импортов не исключает обращения к ним через `dlopen`. В комплекте Ш2 реализация miniaudio входила в исполняемый файл Commander. Цель Щ3 — исключить сам код устройства и поиск звуковых служб. В архивной коллекции [`LMX_HEADLESS`](../../../../docs/c99_archive/HEADLESS_AND_RETENTION.ru.md) отключает графические реализации Sokol и видеочасть SDL3, оставляя аудио и потоки.

**Библиотеки LMX.** Для проверки действующих пакетов нужны [их параметры и списки исходников](../../../../tools/lmx_dev/packages.sh), включения из LMX и командные строки приложения. В частности, `db` использует [обёртку SQLite](../../../../third_party/lmx_c99_compact/vendor/sqlite3/lmx_sqlite3.c) с `SQLITE_THREADSAFE=2`, `SQLITE_OMIT_LOAD_EXTENSION=1` и `SQLITE_DISABLE_INTRINSIC=1`. [Рецепт коллекции](../../../../third_party/lmx_c99_compact/cmake/SQLite.cmake) выбирает `SQLITE_THREADSAFE=1` и допускает динамическую загрузку. Для [HTTP](../../../../docs/com.mtk.map/http/app/http.sources) важны [подготовка dyad](../../../../third_party/lmx_c99_compact/extensions/systems/prepare_dyad.sh) и [подстановка для TinyCC](../../../../docs/com.mtk.map/http/app/http.defines). Для [чисел](../../../../lmx-dev/libraries/number/number.defines) используются собственные единицы трансляции [decQuad](../../../../third_party/lmx_c99_compact/vendor/decnumber/lmx_decquad.c) и [LibBF](../../../../third_party/lmx_c99_compact/vendor/libbf/lmx_libbf.c). Нельзя собирать все файлы с расширением `.c` независимо друг от друга.

**Сборка полной коллекции.** В [CMakeLists.txt](../../../../third_party/lmx_c99_compact/CMakeLists.txt) задан C99 без расширений. Для ряда библиотек рецепты CMake и скрипты Python готовят копии исходников с поправками в каталоге сборки. Для некоторых отдельных проектов нужны также Make, m4, Perl, Flex, Bison или MPI SDK. Эти инструменты сборки не нужны для запуска готового архива. Точный набор единиц трансляции определяют цели CMake, их `compile_commands.json` и рецепты вложенных проектов. При сопоставлении с [реестром сохранённых файлов](../../../../docs/c99_archive/THIRD_PARTY_RETENTION_2026-11-30.json) учтены последующие изменения в `extensions/systems`, а также пять новых файлов `lmx_*.c` в decNumber, LibBF и SQLite. Файлы тестов, примеров и документации исключены из требований библиотек.

**Загрузка для установщика.** В коллекции есть [curl с Mbed TLS](../../../../third_party/lmx_c99_compact/cmake/CURL_ZLIB.cmake). Для GitHub нужны DNS, HTTPS, часы, источник энтропии и доверенные корневые сертификаты. Один HTTP-парсер `llhttp` этого не даёт. Подключение всей архивной сборки curl добавит и лишние для этой задачи протоколы. HTTPS следует вынести в порт. При отсутствии нужных служб установщик сможет сразу прочесть местную таблицу версий.

## Как читать таблицы

- **Компилятор** показывает расширение или условие выбора варианта. «А» обозначает атрибуты компилятора или экспорта DLL, например `__attribute__` и `__declspec`. Условные ветви применяются только при соответствующих настройках. SIMD — векторные инструкции, asm — вставки ассемблера.
- **ОС** указывает характерные заголовки и вызовы. «Сеть» означает сокеты Unix (`sys/socket.h`, `netdb.h`) или WinSock. **Связи и устройства** перечисляют также зависимости от соседних библиотек. Стандартные `stdio.h`, `math.h` и другие средства C99 отдельно не перечисляются, даже если для математических функций нужен флаг `-lm`. Прочерк означает, что для описанного варианта дополнительной зависимости в этой колонке не найдено.
- **libc**. Требуемые версии символов определяются по импортам конкретной сборки. «Исх.» означает исходный код без отдельного ELF-файла для измерения. «Ш2» означает, что данная реализация входила в комплект `225-test-preview`. У всех шести программ в Linux x86-64 максимальная версия символов glibc составила `GLIBC_2.34`. У пяти из них, кроме `mix`, есть также импорты до `LIBATOMIC_1.2`. Эти числа относятся к исполняемым файлам целиком. При другой компоновке её измеряют заново с `readelf --version-info` и `objdump -T`. Самая старая проверенная версия glibc — 2.35.
- В последней колонке дано решение для переносимого варианта. Часть решений уже применена в указанных рецептах.

## Системы, числа и базовые структуры

[cmake](../../../../third_party/lmx_c99_compact/cmake) · [CMakeLists.txt](../../../../third_party/lmx_c99_compact/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [curl](../../../../third_party/lmx_c99_compact/vendor/curl) | А, атомарные операции по платформе | Сеть, getaddrinfo, poll, часы, системные пути | Mbed TLS, zlib, для SCP/SFTP ещё libssh2, для HTTPS корни доверия | Исх. | Оставить сеть и сертификаты в порте загрузки. Не включать все протоколы ради HTTPS |
| [mbedtls](../../../../third_party/lmx_c99_compact/vendor/mbedtls) | Ускорение AES, asm и 128 бит условны | pthread.h, getrandom или системный источник энтропии, время, net_sockets опционален | mbedcrypto, mbedx509, части Everest и P-256 в дереве. Ввод и вывод через функции транспорта | Исх. | Отделить сокеты, часы и энтропию. Проверять цепочку доверия до установки |
| [zlib](../../../../third_party/lmx_c99_compact/vendor/zlib) | Ускорители CRC условны | В `gz*` используются fcntl.h, unistd.h, open/read или CRT Windows | — | Исх. | Для буферов достаточно Z_SOLO, файловый слой вынести |
| [sqlite3](../../../../third_party/lmx_c99_compact/vendor/sqlite3) | В исходнике есть asm, `__atomic` и встроенные функции. В db задан `SQLITE_DISABLE_INTRINSIC` | VFS, fcntl, mmap, pthread либо Win32. В варианте CMake также dlopen | CMake связывает Threads и dl. В db расширения отключены | Ш2 | Сохранить VFS и мьютексы порта. Исключить загрузчик расширений в комплекте |
| [stb](../../../../third_party/lmx_c99_compact/vendor/stb) | SIMD, `__thread`, typeof только в части заголовков | В файловых вариантах есть `_wfopen`, в декодерах из памяти ОС не нужна | Изображения и шрифты в буферах. Файл TTF нужен при выборе внешнего шрифта | Исх. | Брать только нужные заголовки, скалярные ветви и ввод из памяти |
| [klib](../../../../third_party/lmx_c99_compact/vendor/klib) | typeof, alloca и `__sync` в отдельных модулях | В расширениях getopt, сокеты, pthread и процессы | Сетевой ввод через curl, сжатие через zlib | Исх. | Отделить контейнеры от загрузчика, потоков и POSIX |
| [stc](../../../../third_party/lmx_c99_compact/vendor/stc) | `STC_HAS_TYPEOF=0`. Условные атомики и `_Generic` в заголовках | Утилиты времени используют gettimeofday или GetSystemTimeAsFileTime | — | Исх. | Включать только нужные шаблоны C99, таймер через порт |
| [decnumber](../../../../third_party/lmx_c99_compact/vendor/decnumber) | Целые заданной ширины и порядок байтов DECLITEND | — | Для number общая единица decContext и decQuad | Ш2 | Проверять порядок байтов при сборке и согласовать DECNUMDIGITS у сторон ABI |
| [libsodium](../../../../third_party/lmx_c99_compact/vendor/libsodium) | Отдельные реализации с asm, SIMD, локальной памятью потока и 128 битами | Энтропия ОС, pthread, sys/mman.h, mlock, mprotect либо Win32 | Для Windows advapi32, системный генератор. Процессорные ускорители необязательны | Ш2 | Брать выбранные crypto.sources, оставить в порте случайные байты и защиту памяти |
| [sljit](../../../../third_party/lmx_c99_compact/vendor/sljit) | Кодогенератор под ISA, asm, встроенные функции очистки кэша | Исполняемые страницы mmap/mprotect или VirtualAlloc, блокировки | Требуются поддерживаемые CPU, ABI и разрешение на исполнение | Исх. | Убрать генератор из переносимого минимума. Запускать интерпретатор без JIT |
| [linmath](../../../../third_party/lmx_c99_compact/vendor/linmath) | — | — | Векторы и матрицы без GPU | Исх. | Оставить математику C99 |
| [kissfft](../../../../third_party/lmx_c99_compact/vendor/kissfft) | По выбору SIMD и alloca | — | — | Исх. | Оставить скалярный FFT и выделение через malloc |
| [tinyspline](../../../../third_party/lmx_c99_compact/vendor/tinyspline) | А | — | Используется C API | Исх. | Убрать декораторы DLL для статической сборки |
| [wavelib](../../../../third_party/lmx_c99_compact/vendor/wavelib) | — | — | — | Исх. | Оставить C99 и math.h |
| [cephes](../../../../third_party/lmx_c99_compact/vendor/cephes) | Платформенные таблицы и представление чисел | — | — | Исх. | Выбирать переносимое представление констант и имена функций без конфликта с libm |
| [cmpfit](../../../../third_party/lmx_c99_compact/vendor/cmpfit) | — | — | Функцию модели задаёт вызывающий | Исх. | Оставить C99 |
| [xoshiro](../../../../third_party/lmx_c99_compact/vendor/xoshiro) | uint64_t, циклический сдвиг в C | — | Начальное состояние задаёт программа | Исх. | Оставить C99, получение начального состояния вне библиотеки |
| [libtommath](../../../../third_party/lmx_c99_compact/vendor/libtommath) | Выбран `MP_32BIT` | Для случайных чисел sys/random.h или чтение устройства, Windows CryptoAPI | advapi32 в Windows | Исх. | Отделить источник случайных байтов от целочисленных операций |
| [mpdecimal](../../../../third_party/lmx_c99_compact/vendor/mpdecimal) | ANSI, `CONFIG_32` или `CONFIG_64`. Есть альтернативы с asm и 128 битами | — | — | Исх. | Сохранить вариант ANSI и выбрать разрядность один раз для всей сборки |
| [cquadpack](../../../../third_party/lmx_c99_compact/vendor/cquadpack) | В части файлов встречается нестандартный malloc.h | — | sincos здесь параметр интегратора | Исх. | Заменить malloc.h на stdlib.h в нужной единице |
| [stroud_rule](../../../../third_party/lmx_c99_compact/vendor/stroud_rule) | — | — | — | Исх. | Оставить численные процедуры C99 |
| [sparse_grid_hw](../../../../third_party/lmx_c99_compact/vendor/sparse_grid_hw) | — | — | — | Исх. | Оставить C99, вывод примеров отделить от интегратора |
| [sobol](../../../../third_party/lmx_c99_compact/src/quadrature/sobol_c99.c) | Используется реализация sobol_c99.c | — | Таблицы в исходнике | Исх. | Сохранить C99. В vendor/sobol лежит декларация лицензии |

## Сокеты, HTTP и переносимые интерфейсы

[systems](../../../../third_party/lmx_c99_compact/extensions/systems/CMakeLists.txt) · [http_parser](../../../../third_party/lmx_c99_compact/extensions/http_parser/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [dyad](../../../../third_party/lmx_c99_compact/vendor/dyad) | — | Сеть, select, fcntl, gettimeofday или WinSock | В Windows ws2_32 | Ш2 | Изолировать ожидание сокетов и часы, брать подготовленный dyad.c |
| [enet](../../../../third_party/lmx_c99_compact/vendor/enet) | А | UDP, poll, ioctl, getaddrinfo или WinSock | В Windows ws2_32 и winmm | Исх. | Передавать дейтаграммы и время через порт |
| [libssh2](../../../../third_party/lmx_c99_compact/vendor/libssh2) | А, в части ветвей alloca | Сеть, poll/select, часы, чтение ключей | Профиль Mbed TLS и zlib | Исх. | Исключить из HTTP без SCP/SFTP, вынести сокеты и ключевые файлы |
| [monocypher](../../../../third_party/lmx_c99_compact/vendor/monocypher) | — | — | Входы и память даёт программа | Исх. | Оставить C99. Источник случайных байтов вне вычислений |
| [miniz](../../../../third_party/lmx_c99_compact/vendor/miniz) | Возможны 64-разрядные файловые смещения | ZIP использует stat, fseeko, ftello или CRT Windows | В Commander оставлено чтение архивов | Ш2 | Разделить inflate и файл, доступ к архиву через обратный вызов |
| [lz4](../../../../third_party/lmx_c99_compact/vendor/lz4) | А, builtins и ускорители условны | Ядро работает с буфером, lz4file с FILE | Частная копия xxHash | Исх. | Оставить блоки и кадры C99, не включать утилиту и её пул потоков |
| [microtar](../../../../third_party/lmx_c99_compact/vendor/microtar) | — | — | Поток через FILE или обратные вызовы | Исх. | Оставить C99 |
| [jsmn](../../../../third_party/lmx_c99_compact/vendor/jsmn) | — | — | Память под токены даёт программа | Исх. | Оставить C99 с единым `JSMN_STRICT` |
| [cjson](../../../../third_party/lmx_c99_compact/vendor/cjson) | А | — | Для чисел важна локаль CRT | Ш2 | Оставить C99, согласовать локаль и аллокатор на интерфейсе |
| [tinydir](../../../../third_party/lmx_c99_compact/vendor/tinydir) | А | dirent.h, opendir, stat или FindFirstFile | Каталог файлов | Исх. | Изолировать перечисление каталога |
| [tinycthread](../../../../third_party/lmx_c99_compact/vendor/tinycthread) | Локальные данные потока через `__thread` или `__declspec` | pthread.h, часы и ожидание или CreateThread, Sleep | Потоки ОС | Исх. | Свести к одному порту потоков. API подобен C11, реализации нужен планировщик |
| [libvterm](../../../../third_party/lmx_c99_compact/vendor/libvterm) | А | — | Разбирает байты терминала, PTY не открывает | Ш2 | Оставить эмулятор C99, отделить PTY и вывод |
| [llhttp](../../../../third_party/lmx_c99_compact/vendor/llhttp) | `__builtin_unreachable`, условные SSE и NEON | — | Парсер получает байты без сокетов | Ш2 | Сохранить подстановку для TinyCC и скалярный путь, сеть оставить dyad |

## Изображения и графика

[graphics](../../../../third_party/lmx_c99_compact/extensions/graphics/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [sokol](../../../../third_party/lmx_c99_compact/vendor/sokol) | А, расширения выбранной графической системы | Графический SDK, загрузка функций и контекст платформы | Для выбранной реализации нужны OpenGL, GLES3 или Vulkan и графический контекст | Исх. | Убрать реализацию из текстового профиля целиком |
| [nuklear](../../../../third_party/lmx_c99_compact/vendor/nuklear) | Подготовленная версия C99 | — | Команды рисования и встроенная растеризация шрифта в памяти | Исх. | Получать команды без GPU, рендерер только у окна |
| [microui](../../../../third_party/lmx_c99_compact/vendor/microui) | — | — | Измерение текста и отрисовка у приложения | Исх. | Выделить графический порт, оставить построитель команд |
| [olive](../../../../third_party/lmx_c99_compact/vendor/olive) | — | — | Буфер пикселей в памяти | Исх. | Оставить растеризацию C99 без дисплея |
| [qoi](../../../../third_party/lmx_c99_compact/vendor/qoi) | — | — | — | Исх. | Оставить буферный кодек C99 |
| [lodepng](../../../../third_party/lmx_c99_compact/vendor/lodepng) | Содержимое .cpp копируется в .c | — | Встроенный Deflate | Исх. | Собирать C-вариант без C++ и графической системы |
| [libspng](../../../../third_party/lmx_c99_compact/vendor/libspng) | Оптимизации отключены `SPNG_DISABLE_OPT` | — | zlib | Исх. | Оставить скалярный декодер, выделить зависимость от zlib |
| [tpng](../../../../third_party/lmx_c99_compact/vendor/tpng) | — | — | — | Исх. | Оставить декодер C99 |
| [tjpgdec](../../../../third_party/lmx_c99_compact/vendor/tjpgdec) | Сборка применяет поправку к копии tjpgd.c | — | Поток и буфер предоставляет приложение | Исх. | Оставить C99 и явные функции ввода |
| [nanojpeg](../../../../third_party/lmx_c99_compact/vendor/nanojpeg) | Обходы для отдельных компиляторов | — | Базовый декодер работает с памятью | Исх. | Оставить буферный интерфейс C99 |
| [gifdec](../../../../third_party/lmx_c99_compact/vendor/gifdec) | — | fcntl.h, unistd.h, open/read/lseek/close | Дескриптор файла | Исх. | Заменить чтение через POSIX на интерфейс потока C99 |
| [msf_gif](../../../../third_party/lmx_c99_compact/vendor/msf_gif) | В копии убран разделитель цифр, `MSF_GIF_NO_SSE2` | — | — | Исх. | Оставить скалярную запись GIF |

## Звук и видео

[media](../../../../third_party/lmx_c99_compact/extensions/media/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [miniaudio](../../../../third_party/lmx_c99_compact/vendor/miniaudio) | В исходнике атомики, asm, SIMD. В CMake SIMD отключён | Потоки, таймеры, dlopen, звуковые API ОС | ALSA, PulseAudio и другие по выбору, CoreAudio на Mac, звуковая карта для воспроизведения | Ш2 | Исключить из терминала само устройство и поиск звуковых библиотек, декодеры подключать отдельно |
| [dr_wav](../../../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h) | А, оптимизации по платформе | Вариант имён UTF-16 использует `_wfopen` в Windows | Файл или память, звуковая карта не требуется | Исх. | Оставить ввод из памяти и обычный FILE |
| [dr_mp3](../../../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h) | `DR_MP3_NO_SIMD` | В Windows есть `_wfopen` | Без устройства вывода | Исх. | Оставить скалярный декодер и поток C99 |
| [dr_flac](../../../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h) | `DR_FLAC_NO_SIMD` | В Windows есть `_wfopen` | Без устройства вывода | Исх. | Оставить скалярный декодер и поток C99 |
| [minimp3](../../../../third_party/lmx_c99_compact/vendor/minimp3) | `MINIMP3_NO_SIMD` | — | Без устройства вывода | Исх. | Оставить скалярный декодер |
| [TinySoundFont](../../../../third_party/lmx_c99_compact/vendor/tinysoundfont) | — | — | Для синтеза нужны данные SoundFont. TML читает MIDI без устройства | Исх. | Передавать банк звуков явно, отделить проигрыватель |
| [pl_mpeg](../../../../third_party/lmx_c99_compact/vendor/pl_mpeg) | — | — | CPU, буфер кадров и звука | Исх. | Оставить декодирование C99 без видеовывода |
| [jo_mpeg](../../../../third_party/lmx_c99_compact/vendor/jo_mpeg) | Собирается C-версия | — | FILE или буфер кадров | Исх. | Оставить кодировщик C99 |
| [jo_gif](../../../../third_party/lmx_c99_compact/vendor/jo_gif) | Собирается C-версия | — | — | Исх. | Оставить запись кадров в FILE |
| [jo_mp1](../../../../third_party/lmx_c99_compact/vendor/jo_mp1) | Собирается C-версия | — | Поток сэмплов в памяти | Исх. | Оставить C99 без драйвера воспроизведения |
| [minih264](../../../../third_party/lmx_c99_compact/vendor/minih264) | В подготовленной копии отключены SSE2 и NEON | Приложение может дать функцию запуска задач | CPU, потоки не открываются самим кодеком | Исх. | Сохранить скалярную обработку и вынести параллелизм в порт |
| [nestegg](../../../../third_party/lmx_c99_compact/vendor/nestegg) | — | — | Приложение даёт read/seek/tell | Исх. | Оставить C99 без платформенного ввода |
| [h264bsd](../../../../third_party/lmx_c99_compact/vendor/h264bsd) | — | — | CPU, кадры в памяти | Исх. | Оставить C-декодер, показ кадра в окне отдельно |
| [libwebp](../../../../third_party/lmx_c99_compact/vendor/libwebp) | `WEBP_ENABLE_SIMD`=OFF | `WEBP_USE_THREAD`=ON, pthread или CreateThread | SharpYUV, потоки ОС. Дисплей не требуется | Исх. | Отключить потоки в минимальном декодере либо изолировать пул |

## Документы и описания моделей

[documents](../../../../third_party/lmx_c99_compact/extensions/documents/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [pdfgen](../../../../third_party/lmx_c99_compact/vendor/pdfgen) | А, заголовки порядка байтов | fileno, stat, localtime_r, strcasecmp | — | Исх. | Отделить метаданные файла и дату, сравнение ASCII заменить на C99 |
| [md4c](../../../../third_party/lmx_c99_compact/vendor/md4c) | А, встроенные операции по платформе | Кодировка Windows только в отдельных режимах | Парсер и вывод через обратные вызовы | Исх. | Сохранить обработку UTF-8 без WinAPI |
| [gumbo](../../../../third_party/lmx_c99_compact/vendor/gumbo) | — | strings.h, strcasecmp/strncasecmp | — | Исх. | Сравнивать ключевые слова HTML по ASCII на C99 |
| [yxml](../../../../third_party/lmx_c99_compact/vendor/yxml) | — | — | Разбор входных байтов | Исх. | Оставить C99 |
| [ezxml](../../../../third_party/lmx_c99_compact/vendor/ezxml) | — | fcntl.h, sys/mman.h, mmap, madvise, read и strdup | — | Исх. | Оставить разбор строки, заменить копирование и вынести отображение файла |
| [tomlc99](../../../../third_party/lmx_c99_compact/vendor/tomlc99) | — | `_POSIX_C_SOURCE=200809L`, strnlen в STRNDUP | — | Исх. | Заменить ограниченный поиск конца строки циклом C99 |
| [libyaml](../../../../third_party/lmx_c99_compact/vendor/libyaml) | А | strdup в yaml_strdup | — | Исх. | Заменить копирование на malloc и memcpy |
| [cgltf](../../../../third_party/lmx_c99_compact/vendor/cgltf) | — | — | Для внешних ресурсов разрешение имён и чтение через приложение | Исх. | Оставить разбор из памяти, доступ к файлам через обратный вызов |
| [fast_obj](../../../../third_party/lmx_c99_compact/vendor/fast_obj) | — | — | OBJ и файлы материалов | Исх. | Оставить потоковый ввод и явный поиск материалов |

## Архивы и обмен данными

[archives](../../../../third_party/lmx_c99_compact/extensions/archives/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [kuba_zip](../../../../third_party/lmx_c99_compact/vendor/kuba_zip) | Собственная версия miniz, большие файловые смещения | sys/stat.h, fseeko, ftruncate, mkdir, операции со ссылками | Файловая система при распаковке на диск | Исх. | Изолировать создание файлов и проверку путей, оставить буферный API |
| [zstd](../../../../third_party/lmx_c99_compact/vendor/zstd) | Архивный zstd.c собирается без asm | Пул рабочих потоков в полном варианте | Threads, свои xxHash и divsufsort-lite | Исх. | Отключить многопоточность для однопоточного распаковщика |
| [lzma_sdk](../../../../third_party/lmx_c99_compact/vendor/lzma_sdk) | Условные встроенные функции CRC и опрос CPU | 7zFile, Win32 или POSIX, 64-разрядные смещения | Взяты `Z7_EXTRACT_ONLY` и PPMd | Исх. | Оставить скалярный декодер с интерфейсом потока |
| [cmp](../../../../third_party/lmx_c99_compact/vendor/cmp) | А | — | Чтение и запись через приложение | Исх. | Оставить C99 |
| [mpack](../../../../third_party/lmx_c99_compact/vendor/mpack) | Есть опциональные `_Generic` и `_Alignof` | — | `MPACK_DEBUG` меняет раскладку структур | Исх. | Задать один ABI и исключить расширения C11 |
| [nanopb](../../../../third_party/lmx_c99_compact/vendor/nanopb) | Выбран `PB_C99_STATIC_ASSERT` | — | Для готового сообщения нужны его таблицы, генератор работает при сборке | Исх. | Хранить таблицы вместе с программой, оставить C99 |

## Таблицы и базы данных

[xlsxio](../../../../third_party/lmx_c99_compact/extensions/xlsxio/CMakeLists.txt) · [databases](../../../../third_party/lmx_c99_compact/extensions/databases/CMakeLists.txt) · [postgresql](../../../../third_party/lmx_c99_compact/extensions/postgresql/CMakeLists.txt) · [sqlite_vec](../../../../third_party/lmx_c99_compact/extensions/sqlite_vec/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [xlsxio](../../../../third_party/lmx_c99_compact/vendor/xlsxio) | А | pthread или CreateThread, fdopen и временные файлы | MiniZip, Expat для чтения, Threads для записи | Исх. | Изолировать потоки записи и временные файлы |
| [expat](../../../../third_party/lmx_c99_compact/vendor/expat) | А | Случайная соль через getrandom, getentropy, устройство или API Windows | Источник энтропии | Исх. | Получать соль через системный порт |
| [minizip](../../../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip) | Большие смещения | fseeko, ftello или соответствующие функции CRT | zlib | Исх. | Сохранить ioapi и предоставить таблицу файловых операций |
| [hiredis](../../../../third_party/lmx_c99_compact/vendor/hiredis) | А, в числовом коде условные 128 бит и SIMD | Сеть, poll, ioctl, clock_gettime | В Windows ws2_32 и crypt32. Для запросов нужен Redis | Исх. | Выделить парсер RESP, транспорт и таймеры за пределами парсера |
| [mongo_c_driver](../../../../third_party/lmx_c99_compact/vendor/mongo_c_driver) | Атомики, выравнивание и локальная память потока зависят от компилятора | Сеть, DNS, потоки, таймеры | Встроенный libbson, zlib. В этом профиле нет SSL и SASL | Исх. | Изолировать клиент MongoDB от обработки BSON, не предполагать защищённый транспорт |
| [libpq](../../../../third_party/lmx_c99_compact/vendor/postgresql) | Настроенная сборка, ускорители CPU условны | Сокеты, poll, службы имён, файлы профиля, синхронизация | В POSIX libpq и Threads, в Windows см. DLL ниже | Исх. | Оставить libpq отдельным портом. Сам сервер в комплект не входит |
| [sqlite_vec_amalgamation](../../../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation) | Опциональные векторные инструкции | Через SQLite | Статическое расширение SQLite, вектора в памяти | Исх. | Использовать скалярный вариант, без загрузки внешнего модуля |

## Утилиты, распознавание и координаты

[extras](../../../../third_party/lmx_c99_compact/extensions/extras/CMakeLists.txt) · [geospatial](../../../../third_party/lmx_c99_compact/extensions/geospatial/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [tinyfiledialogs](../../../../third_party/lmx_c99_compact/vendor/tinyfiledialogs) | — | popen, system, isatty, внешние команды или диалоги Win32 | Средство диалогов, включая консольное, в Windows comdlg32, ole32, user32, shell32, gdi32 | Исх. | Исключить подбор средств GUI в терминале, спрашивать в интерфейсе Commander |
| [whereami](../../../../third_party/lmx_c99_compact/vendor/whereami) | А | readlink, /proc, dladdr или GetModuleFileName | В POSIX возможна libdl | Исх. | Перенести определение пути в общий порт запуска |
| [cglm](../../../../third_party/lmx_c99_compact/vendor/cglm) | А, SSE/AVX или NEON, условный `_Generic` | — | Для матриц GPU не нужен | Исх. | Оставить скалярные функции C99 |
| [quirc](../../../../third_party/lmx_c99_compact/vendor/quirc) | — | — | Матрица яркостей, камера необязательна | Исх. | Оставить декодер в памяти, захват вынести |
| [qrcodegen](../../../../third_party/lmx_c99_compact/vendor/qrcodegen) | — | — | Матрица модулей, дисплей необязателен | Исх. | Отделить генератор C99 от рисования |
| [tiny_regex_c](../../../../third_party/lmx_c99_compact/vendor/tiny_regex_c) | — | — | — | Исх. | Оставить ограниченный движок C99 без JIT |
| [geodesic](../../../../third_party/lmx_c99_compact/vendor/geodesic) | А | — | Координаты на входе, приёмник не требуется | Исх. | Оставить C99 и math.h |
| [h3](../../../../third_party/lmx_c99_compact/vendor/h3) | В сборке собственный h3_assert_c99.c | — | Таблицы и координаты в памяти | Исх. | Сохранить переносимый обработчик утверждений и явные типы |
| [rtree](../../../../third_party/lmx_c99_compact/vendor/rtree) | В исходнике stdatomic.h, выбран `RTREE_NOATOMICS=1` | — | Одновременный доступ регулирует владелец | Исх. | Оставить режим C99 с единственным владельцем |
| [shapelib](../../../../third_party/lmx_c99_compact/vendor/shapelib) | А | Варианты strcasecmp, `_wfopen` | Набор файлов SHP, SHX, DBF | Исх. | Оставить C-модули и вынести имена файлов в SAHooks |
| [minmea](../../../../third_party/lmx_c99_compact/vendor/minmea) | Именованные поля вместо анонимной структуры | timespec и timegm либо `_mkgmtime` | Строка NMEA, приёмник GPS необязателен | Исх. | Изолировать перевод UTC и ввод из порта устройства |

## Вычисления, нейронные сети и сигналы

[core_helpers](../../../../third_party/lmx_c99_compact/extensions/core_helpers/CMakeLists.txt) · [genann](../../../../third_party/lmx_c99_compact/extensions/genann/CMakeLists.txt) · [kann](../../../../third_party/lmx_c99_compact/extensions/kann/CMakeLists.txt) · [acoustic](../../../../third_party/lmx_c99_compact/extensions/acoustic/CMakeLists.txt) · [orbits](../../../../third_party/lmx_c99_compact/extensions/orbits/CMakeLists.txt) · [tensors](../../../../third_party/lmx_c99_compact/extensions/tensors/CMakeLists.txt) · [text_paths](../../../../third_party/lmx_c99_compact/extensions/text_paths/CMakeLists.txt) · [micro_mlp](../../../../third_party/lmx_c99_compact/extensions/micro_mlp/CMakeLists.txt) · [nnom](../../../../third_party/lmx_c99_compact/extensions/nnom/CMakeLists.txt) · [embeddings](../../../../third_party/lmx_c99_compact/extensions/embeddings/CMakeLists.txt) · [channel_codes](../../../../third_party/lmx_c99_compact/extensions/channel_codes/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [ryu](../../../../third_party/lmx_c99_compact/vendor/ryu) | Есть реализация с `__uint128_t` | — | Форматы IEEE 754 | Исх. | Выбрать переносимое умножение по частям |
| [tlsf](../../../../third_party/lmx_c99_compact/vendor/tlsf) | Встроенные операции поиска старшего бита или вариант C | — | Буфер задаёт вызывающий | Исх. | Оставить C99, проверять выравнивание пула |
| [genann](../../../../third_party/lmx_c99_compact/vendor/genann) | А и подсказки компилятору | — | CPU, память под веса | Исх. | Оставить скалярный вариант C99 |
| [kann](../../../../third_party/lmx_c99_compact/vendor/kann) | Векторные ветви условны | Возможен pthread, в загрузчике fileno и strdup | zlib для kann_data | Исх. | Выделить чтение набора данных и потоки, вычисления оставить на CPU |
| [liquid_dsp](../../../../third_party/lmx_c99_compact/vendor/liquid_dsp) | В профиле отключены SIMD | Потоки, в ряде ветвей таймеры и выровненная память | libcorrect через correct_fec, Threads. Внешний FFT не требуется | Исх. | Использовать скалярный DSP, изолировать синхронизацию и выделение памяти |
| [quiet](../../../../third_party/lmx_c99_compact/vendor/quiet) | Ветка `_Atomic` отключена `RING_ATOMIC=0` | pthread.h, pthread_once, mutex, cond и локальные ключи | Liquid DSP, Jansson, профиль JSON, в Windows POSIX-потоки. Достаточно PCM | Исх. | Отделить ожидания и профиль модема от аудиооборудования |
| [jansson](../../../../third_party/lmx_c99_compact/vendor/jansson) | Условные `__atomic`, `__sync` или Interlocked | Начальное значение хеша через системный источник случайности или время | — | Исх. | Получать начальное значение через порт, оставить счётчик для одного владельца |
| [sgp4](../../../../third_party/lmx_c99_compact/vendor/sgp4) | Подготовленный вариант C99 | — | Входные строки TLE, дата, время | Исх. | Сохранить переносимый перевод дат, часы передавать явно |
| [utensil](../../../../third_party/lmx_c99_compact/vendor/utensil) | Только `LMX_UTENSIL_CPU_ONLY` | — | CPU, веса и тензоры в памяти | Исх. | Сохранить C-профиль без GPU |
| [mint](../../../../third_party/lmx_c99_compact/vendor/mint) | В исходнике NEON и потоки, выбран `LMX_MINT_TENSORS_ONLY` | — | Подмножество тензоров CPU | Исх. | Оставить проверенные скалярные операции |
| [cwalk](../../../../third_party/lmx_c99_compact/vendor/cwalk) | А | — | Лексика путей Windows и Unix без обращения к ОС | Исх. | Оставить C99 |
| [utf8](../../../../third_party/lmx_c99_compact/vendor/utf8) | А | — | Байты UTF-8, шрифт не требуется | Исх. | Оставить кодировку в памяти |
| [tinn](../../../../third_party/lmx_c99_compact/vendor/tinn) | — | — | CPU, параметры сети | Исх. | Оставить C99 |
| [afan_neural_network](../../../../third_party/lmx_c99_compact/vendor/afan_neural_network) | — | — | CPU, данные модели | Исх. | Оставить C99, отделить демонстрационное чтение файлов |
| [nnom](../../../../third_party/lmx_c99_compact/vendor/nnom) | Возможны ускорители для микроконтроллеров | — | Скалярный профиль CPU, квантованные веса | Исх. | Исключить обязательный DSP SDK |
| [static_embeddings](../../../../third_party/lmx_c99_compact/extensions/embeddings/src) | — | — | Массивы токенов и векторов, без среды обучения | Исх. | Оставить C99, хранение словаря поручить приложению |
| [libcorrect](../../../../third_party/lmx_c99_compact/vendor/libcorrect) | Встроенный подсчёт битов по платформе | — | CPU, кодовые слова в памяти | Исх. | Оставить переносимый подсчёт битов, убрать специализированные пути из минимума |

## Числовые представления и алгоритмы

[numeric_extra](../../../../third_party/lmx_c99_compact/extensions/numeric_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [libbf](../../../../third_party/lmx_c99_compact/vendor/libbf) | Опциональный `__int128`, builtins, директивы push_macro в обёртке | — | От разрядности limb зависит ABI | Исх. | Согласовать представление, для чистого C99 выбрать 32-битные части и переносимые clz/ctz |
| [softfloat](../../../../third_party/lmx_c99_compact/vendor/softfloat) | Выбраны целочисленные примитивы C99 | — | Специализация 8086-SSE задаёт семантику вычислений | Исх. | Оставить программную арифметику без обязательного SSE |
| [libfixmath](../../../../third_party/lmx_c99_compact/vendor/libfixmath) | Есть asm и встроенные операции, кэш отключён | — | — | Исх. | Сохранить переносимые целочисленные ветви |
| [libfixmatrix](../../../../third_party/lmx_c99_compact/vendor/libfixmatrix) | Встроенные операции по платформе | — | libfixmath | Исх. | Использовать скалярную арифметику с фиксированной точкой |
| [fp16](../../../../third_party/lmx_c99_compact/vendor/fp16) | `FP16_USE_NATIVE_CONVERSION=0` | — | Собственные инструкции FP16 не требуются | Исх. | Оставить преобразование через целые числа |
| [cminpack](../../../../third_party/lmx_c99_compact/vendor/cminpack) | А | — | BLAS и LAPACK в этом профиле не нужны | Исх. | Оставить C99 с функцией вычисления невязки |
| [imath](../../../../third_party/lmx_c99_compact/vendor/imath) | — | — | — | Исх. | Оставить целочисленные операции C99 |
| [pffft](../../../../third_party/lmx_c99_compact/vendor/pffft) | `PFFFT_SIMD_DISABLE=1` | — | Буферы CPU | Исх. | Оставить скалярный FFT без привязки к набору команд |
| [pcg-c](../../../../third_party/lmx_c99_compact/vendor/pcg-c) | Вариант 128 бит и встроенный asm отключены при подготовке | — | Начальное состояние даёт программа | Исх. | Сохранить варианты 32 и 64 бит |
| [libtomfloat](../../../../third_party/lmx_c99_compact/vendor/libtomfloat) | — | — | LibTomMath с `MP_32BIT` | Исх. | Согласовать размер разряда с библиотекой целых чисел |

## Текст, геометрия и обнаружение узлов

[text_hash_extra](../../../../third_party/lmx_c99_compact/extensions/text_hash_extra/CMakeLists.txt) · [network_extra](../../../../third_party/lmx_c99_compact/extensions/network_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [libdivsufsort](../../../../third_party/lmx_c99_compact/vendor/libdivsufsort) | Явные ширины индексов, условный OpenMP | — | — | Исх. | Сохранить однопоточное построение и разделить варианты ширины |
| [libtess2](../../../../third_party/lmx_c99_compact/vendor/libtess2) | — | — | Координаты и сетка в памяти, без OpenGL | Исх. | Оставить C99 |
| [libccd](../../../../third_party/lmx_c99_compact/vendor/libccd) | А, встроенные операции. Выбран `CCD_DOUBLE` | — | — | Исх. | Оставить геометрию на CPU |
| [inih](../../../../third_party/lmx_c99_compact/vendor/inih) | А | — | Строка, поток или FILE | Исх. | Оставить парсер C99 |
| [isocline](../../../../third_party/lmx_c99_compact/vendor/isocline) | Пустые вариадические макросы GNU исключены выбором профиля | termios.h, ioctl, isatty, сигналы, каталог истории или консоль Windows | Для редактирования нужен интерактивный терминал | Исх. | Предусмотреть построчное чтение без редактора при TERM=dumb |
| [libunibreak](../../../../third_party/lmx_c99_compact/vendor/libunibreak) | — | — | Таблицы Unicode в дереве | Исх. | Оставить разбиение текста без шрифтовой системы |
| [xxhash](../../../../third_party/lmx_c99_compact/vendor/xxhash) | Есть XXH с `__uint128_t`, SSE, AVX и NEON | — | В сборке свой префикс `LMXC99_XXH_` | Исх. | Выбрать скалярный вариант с независимыми именами |
| [cares](../../../../third_party/lmx_c99_compact/vendor/cares) | А, встроенные операции зависят от ОС | DNS, системные настройки сети, события, потоки | `CARES_THREADS`=ON, для внешнего DNS нужен доступ к сети | Исх. | Оставить отдельным портом разрешения имён. В сборке curl `ENABLE_ARES` выключен |
| [libevent](../../../../third_party/lmx_c99_compact/vendor/libevent) | А, встроенные операции и typeof в части кода | epoll, kqueue, poll, select либо WinSock, таймеры | В профиле без OpenSSL | Исх. | Выбирать один механизм событий в порте ОС, протоколы отделить |
| [mdns](../../../../third_party/lmx_c99_compact/vendor/mdns) | — | sys/socket.h, UDP multicast, setsockopt, strncasecmp | Для обнаружения соседей нужен сетевой интерфейс с multicast | Исх. | Отделить разбор пакета от подключения к группе |

## Носители и двоичные форматы

[storage_extra](../../../../third_party/lmx_c99_compact/extensions/storage_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [littlefs](../../../../third_party/lmx_c99_compact/vendor/littlefs) | Встроенные операции над битами условны | Чтение, запись, стирание и синхронизацию задаёт приложение | Блочное устройство или модель в памяти | Исх. | Оставить файловую систему C99, вынести драйвер |
| [fatfs](../../../../third_party/lmx_c99_compact/vendor/fatfs) | Типы ширины и конфигурация ffconf.h | Функции diskio и время по конфигурации | Том FAT или образ. Windows.h в портах не требует Windows для алгоритма | Исх. | Вынести сектора и часы в порт устройства |
| [spiffs](../../../../third_party/lmx_c99_compact/vendor/spiffs) | А | Порт чтения, записи и стирания | SPI NOR либо модель | Исх. | Оставить C99 с функциями носителя |
| [heatshrink](../../../../third_party/lmx_c99_compact/vendor/heatshrink) | — | — | Размеры окна и буфера задаются в параметрах | Исх. | Оставить потоковый кодек C99 |
| [qcbor](../../../../third_party/lmx_c99_compact/vendor/qcbor) | Встроенные операции по платформе | — | Числа с плавающей точкой при выборе соответствующего профиля | Исх. | Оставить C99, фиксировать форматы на границе |
| [tinycbor](../../../../third_party/lmx_c99_compact/vendor/tinycbor) | Условные static_assert и SIMD | В отдельных утилитах open_memstream и strdup | В профиле программный binary16, конвертер JSON исключён | Исх. | Сохранить независимый кодек C99 |
| [flashdb](../../../../third_party/lmx_c99_compact/vendor/flashdb) | А | Выбран FILE, отдельно есть порт FAL и операции с дескрипторами | Файл или flash | Исх. | Вынести физическую запись и синхронизацию в порт, не требовать устройство при работе с файлом |

## Измерения и устройства

[control_extra](../../../../third_party/lmx_c99_compact/extensions/control_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [fusion](../../../../third_party/lmx_c99_compact/vendor/fusion) | В профиле `FUSION_USE_NORMAL_SQRT` и `FUSION_NO_INLINE` | — | Измерения гироскопа и акселерометра можно подать из массива | Исх. | Хранить данные датчиков вне вычислителя |
| [fixkalman](../../../../third_party/lmx_c99_compact/vendor/fixkalman) | А | — | libfixmatrix и libfixmath | Исх. | Оставить фильтр C99, получать измерения аргументами |
| [pid](../../../../third_party/lmx_c99_compact/vendor/pid) | — | — | Период шага задаёт программа, контроллер не требуется | Исх. | Оставить C99 без часов ОС |
| [libcanard](../../../../third_party/lmx_c99_compact/vendor/libcanard) | Проверки ширин и встроенные функции по компилятору | Передача кадров и таймеры у приложения | CAN или модель кадров | Исх. | Изолировать драйвер CAN и часы, один владелец состояния |
| [nanomodbus](../../../../third_party/lmx_c99_compact/vendor/nanomodbus) | — | Функции чтения, записи и ожидания даёт приложение | RTU или TCP, также возможен буфер | Исх. | Отделить последовательный порт и сеть от протокола |
| [coremqtt](../../../../third_party/lmx_c99_compact/vendor/coremqtt) | — | Обратные вызовы транспорта и времени | Сеанс MQTT требует брокера. TLS выбирает транспорт | Исх. | Оставить протокол C99 и отделить соединение |
| [lwip](../../../../third_party/lmx_c99_compact/vendor/lwip) | Настройки arch и lwipopts.h | `NO_SYS`, raw API, сетевой адаптер и таймеры у порта | Сетевая карта или программный канал | Исх. | Не включать платформенные примеры Unix и Windows. Вынести netif и время |

## Поиск, научные данные и форматы документов

[knowledge_extra](../../../../third_party/lmx_c99_compact/extensions/knowledge_extra/CMakeLists.txt) · [science_extra](../../../../third_party/lmx_c99_compact/extensions/science_extra/CMakeLists.txt) · [pdf_extra](../../../../third_party/lmx_c99_compact/extensions/pdf_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [pcre2](../../../../third_party/lmx_c99_compact/vendor/pcre2) | В профиле 8 бит, Unicode, без JIT. Длинные строки разбиты | Системные функции остаются в утилитах и опциональных ветвях | В выбранной библиотеке отсутствуют readline и архивные зависимости CLI | Исх. | Оставить интерпретатор C99 отдельной библиотекой |
| [liblbfgs](../../../../third_party/lmx_c99_compact/vendor/liblbfgs) | Варианты SSE и posix_memalign условны | Для скалярного пути специальных функций не требуется | Вычисление функции и градиента задаёт программа | Исх. | Оставить скалярный вариант с malloc |
| [libdmtx](../../../../third_party/lmx_c99_compact/vendor/libdmtx) | — | gettimeofday или GetSystemTimeAsFileTime для ограничения времени | Матрица пикселей, камера не нужна | Исх. | Изолировать часы, вводить изображение буфером |
| [libtiff](../../../../third_party/lmx_c99_compact/vendor/libtiff) | В сборке отключено требование C++ у верхнего CMake | Дескрипторы, seek, mmap либо Win32 | zlib для Deflate, без JPEG, OpenGL, WebP, zstd и LZMA в этом профиле | Исх. | Использовать TIFFClientOpen с файловым портом |
| [libxls](../../../../third_party/lmx_c99_compact/vendor/libxls) | Кодировки зависят от представления символов | В исходниках есть strdup и `_wfopen` | Выбрано преобразование через локаль без внешнего iconv | Исх. | Явно задать UTF-8 и переносимое копирование строк |
| [matio](../../../../third_party/lmx_c99_compact/vendor/matio) | В исходнике есть `_Generic` и 128 бит, в сборке адаптированы проверки размеров | Большие файлы, fseeko, ftello и функции строк | zlib, для MAT 7.3 ещё HDF5 | Исх. | Изолировать 64-битный ввод и включать HDF5 только для нужного формата |
| [liblsoda](../../../../third_party/lmx_c99_compact/vendor/liblsoda) | — | — | Правые части задаёт программа | Исх. | Оставить C99 и math.h |
| [erfa](../../../../third_party/lmx_c99_compact/vendor/erfa) | — | — | Исходные даты, координаты и таблицы, часы ОС не требуются | Исх. | Оставить C99 с явными временем и шкалой |
| [pdfio](../../../../third_party/lmx_c99_compact/vendor/pdfio) | А | fcntl.h, файловые дескрипторы, часы, системные случайные байты | zlib, в Windows advapi32 | Исх. | Изолировать файловый дескриптор, дату и источник энтропии |

## Разбор страниц NetSurf

[netsurf_extra](../../../../third_party/lmx_c99_compact/extensions/netsurf_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [libwapcaplet](../../../../third_party/lmx_c99_compact/vendor/libwapcaplet) | — | В заголовках встречается sys/types.h | Пул интернированных строк | Исх. | Для переносимого интерфейса брать size_t из stddef.h |
| [libparserutils](../../../../third_party/lmx_c99_compact/vendor/libparserutils) | — | Опциональный iconv при выборе системного преобразователя | Таблицы кодировок в подготовленном дереве | Исх. | Оставить встроенные таблицы, системное преобразование по запросу |
| [libhubbub](../../../../third_party/lmx_c99_compact/vendor/libhubbub) | — | strings.h, strncasecmp при распознавании кодировки | libparserutils | Исх. | Заменить сравнение ASCII ограниченным сравнением C99 |
| [libdom](../../../../third_party/lmx_c99_compact/vendor/libdom) | В сборке подготовлены копии исходников | Есть strdup в исходном дереве | libhubbub, libparserutils, libwapcaplet и Expat | Исх. | Вынести внешние парсеры за границу DOM, заменить копирование строк |
| [libcss](../../../../third_party/lmx_c99_compact/vendor/libcss) | В сборке подготовлены парсеры свойств | strncasecmp и strdup по модулям | libparserutils, libwapcaplet | Исх. | Поставлять готовые таблицы, использовать функции строк C99 |
| [libsvgtiny](../../../../third_party/lmx_c99_compact/vendor/libsvgtiny) | — | strdup, для strndup есть местный вариант | libdom и libwapcaplet, без графического SDK | Исх. | Оставить геометрические данные, копировать строки средствами C99 |
| [libnsbmp](../../../../third_party/lmx_c99_compact/vendor/libnsbmp) | Адаптирована копия C99 | — | Пиксельный буфер у приложения | Исх. | Оставить декодер в памяти |
| [libnsgif](../../../../third_party/lmx_c99_compact/vendor/libnsgif) | — | — | Пиксельный буфер у приложения | Исх. | Оставить C99, показ кадров вне декодера |

## Наборы функций и платформенные службы

[bundles_extra](../../../../third_party/lmx_c99_compact/extensions/bundles_extra/CMakeLists.txt) · [platform_extra](../../../../third_party/lmx_c99_compact/extensions/platform_extra/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [gb](../../../../third_party/lmx_c99_compact/vendor/gb) | Память потока, `__sync`, встроенные операции, asm по платформе | pthread, системные часы, mmap и dlopen либо Win32 | Threads, dl, без gb_gl | Исх. | Отделить аллокатор и строки от потоков, файлов и загрузчика |
| [cute_c2](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h) | А | — | Геометрия столкновений, без устройства вывода | Исх. | Оставить C99 |
| [cute_tiled](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h) | Встроенные операции и варианты inline | Встречается strncasecmp | JSON карты и слоёв, без графического SDK | Исх. | Оставить разбор буфера, заменить сравнение ASCII |
| [cute_aseprite](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h) | — | — | Данные кадров в памяти | Исх. | Оставить C-декодер без окна |
| [cute_png](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h) | Есть alloca и malloc.h по платформе | — | CPU, файл или память | Исх. | Заменить alloca буфером известной длины или malloc |
| [cute_spritebatch](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h) | — | Ресурсы создаются функциями приложения | Нужен набор функций текстур, реальный GPU необязателен | Исх. | Оставить построение атласа и отделить графический порт |
| [cute_sync](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h) | `__sync` или Interlocked | pthread, сведения о процессорах или CreateThread | Потоки ОС | Исх. | Изолировать атомики и планировщик, не эмулировать их простыми присваиваниями |
| [cute_net](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h) | Условные 128 бит, `__thread` и SIMD | UDP, poll, fcntl и системная энтропия | Встроенный libhydrogen, в Windows ws2_32 и bcrypt | Исх. | Оставить сокеты и энтропию в порте, выбирать переносимую ветвь |
| [ea_libc](../../../../third_party/lmx_c99_compact/vendor/ea_libc) | Профиль GCC/Clang с -fno-builtin и -fno-strict-aliasing | Отобраны автономные функции | Подмножество с префиксом lmx_ea_ | Исх. | Не заменять системную CRT целиком, оставить проверенные реализации |
| [cute_sound](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h) | Выбран скалярный микшер | Звуковой интерфейс SDL3 | SDL3, устройство только для вывода | Исх. | Исключить звуковой модуль из терминала |
| [apr](../../../../third_party/lmx_c99_compact/vendor/apr) | Атомики, встроенные операции, asm по платформе | Потоки, процессы, сокеты, отображение файлов, загрузка модулей | Threads, dl, системные библиотеки ОС | Исх. | Изолировать как платформенную реализацию. Не делать её обязательной для ядра |
| [apr-util](../../../../third_party/lmx_c99_compact/vendor/apr-util) | А | Через APR, опциональные системные преобразователи | APR, Expat, SDBM, при наличии crypt. Внешние СУБД выключены | Исх. | Оставить нужные модули по запросу, изолировать системное шифрование и кодировки |
| [sdl3](../../../../third_party/lmx_c99_compact/vendor/sdl3) | Встроенные функции компилятора и атомики, для ряда ОС есть Objective-C, Java или C++ | Потоки, таймеры, dlopen, драйверы окна, звука и устройств | Выбранные драйверы, библиотеки дисплея или звуковой системы. Даже HEADLESS сохраняет аудио | Исх. | Исключить из терминала весь SDL. Выбирать SDK и драйверы только при сборке соответствующего порта |

## Научные форматы и выполнение моделей

[scientific_hdf5](../../../../third_party/lmx_c99_compact/extensions/scientific_hdf5/CMakeLists.txt) · [scientific_pnetcdf](../../../../third_party/lmx_c99_compact/extensions/scientific_pnetcdf/CMakeLists.txt) · [scientific_netcdf](../../../../third_party/lmx_c99_compact/extensions/scientific_netcdf/CMakeLists.txt) · [nnabla_c_runtime](../../../../third_party/lmx_c99_compact/extensions/nnabla_c_runtime/CMakeLists.txt)

| Исходники | Компилятор | ОС | Связи и устройства | libc | Решение |
|---|---|---|---|---|---|
| [hdf5](../../../../third_party/lmx_c99_compact/vendor/hdf5) | Условные атомики, конфигурация типов и порядка байтов | Большие файлы, блокировки, загрузчик модулей, потоки | zlib, Threads, dl, по умолчанию в этом профиле MPI | Исх. | Разделить последовательный драйвер файлов и параллельный порт MPI |
| [pnetcdf](../../../../third_party/lmx_c99_compact/vendor/pnetcdf) | Сборка через MPI C | MPI-IO, файловая система, операции с дескрипторами | Реализация MPI C и её ABI | Исх. | Изолировать параллельный пакет целиком |
| [libxml2](../../../../third_party/lmx_c99_compact/vendor/libxml2) | А, встроенные операции по платформе | Файловый ввод, потоки, системный загрузчик | zlib, Threads, dl в этом профиле, Python выключен | Исх. | Выделить парсер буфера, внешние ресурсы разрешать через порт |
| [netcdf](../../../../third_party/lmx_c99_compact/vendor/netcdf) | Сборка с конфигурацией MPI | Файлы, модули, параллельный ввод и сеть DAP | HDF5/HL, PnetCDF, libxml2, curl, zlib, Threads, dl и MPI | Исх. | Разделить локальный формат, сетевой доступ и MPI, не включать в минимальную сборку |
| [nnabla_c_runtime](../../../../third_party/lmx_c99_compact/vendor/nnabla_c_runtime) | Скалярный профиль CPU | — | NNB и буферы модели, без ускорителя и среды Python | Исх. | Оставить вычисления C99, загрузку модели поручить программе |

## Отдельная копия SLJIT и готовые библиотеки

[Пакет sljit](../../../../lmx-dev/libraries/sljit/sljit.defines) выбирает [другую копию SLJIT](../../../../third_party/sljit/FROM.txt). Две реализации нельзя смешивать в одной единице трансляции. Имена DLL ниже получены командой `objdump -p` для файлов, уже лежащих в репозитории. Наличие DLL в дереве не означает, что она поставляется с Commander.

| Вход | Привязка | Импорты и оборудование | Решение |
|---|---|---|---|
| [SLJIT 0.95](../../../../third_party/sljit/sljit_src) | Исходники, выбираемый генератор машинного кода, asm и команды синхронизации кэша | Исполняемые страницы, mmap/mprotect или VirtualAlloc/VirtualProtect, ABI процессора | Выделить в порт JIT, без него сохранить интерпретатор |
| [libwinpthread-1.dll](../../../../third_party/lmx_c99_compact/prebuilt/windows-x86_64/runtime/libwinpthread-1.dll) | Windows x86-64, PE, без GLIBC | KERNEL32, msvcrt | Класть с программой только при фактическом импорте POSIX-потоков из этой DLL |
| [libpq.dll](../../../../third_party/lmx_c99_compact/extensions/postgresql/prebuilt/windows-x86_64/bin/libpq.dll) | Windows x86-64, PE, без GLIBC | ADVAPI32, KERNEL32, msvcrt, Secur32, SHELL32, `WS2_32` | Оставить только у клиента PostgreSQL. [libpq.dll.a](../../../../third_party/lmx_c99_compact/extensions/postgresql/prebuilt/windows-x86_64/lib/libpq.dll.a) содержит записи для линковщика, самой DLL не заменяет |

[Текущий рецепт libpq](../../../../third_party/lmx_c99_compact/extensions/postgresql/CMakeLists.txt) различает статическую POSIX-сборку и DLL из исходников под MinGW. Импорты вновь собранного файла могут отличаться от импортов хранимой DLL.

## Как проверять полноту

Из 170 каталогов в `vendor` два содержат по несколько компонентов. Три записи приходятся на [dr_libs](../../../../third_party/lmx_c99_compact/vendor/dr_libs), восемь на [cute_headers](../../../../third_party/lmx_c99_compact/vendor/cute_headers). Ещё одна запись — [MiniZip внутри zlib](../../../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip). [Static embeddings](../../../../third_party/lmx_c99_compact/extensions/embeddings/src) живёт прямо в расширении. В [каталоге Sobol](../../../../third_party/lmx_c99_compact/vendor/sobol) хранится уведомление о лицензии, реализация дана в таблице. Так получается 170 + 2 + 7 + 1 + 1 = 181.

Вложенные реализации без собственной записи в реестре учтены в составе соответствующих библиотек. Для их интеграции действуют дополнительные условия.

| Владелец | Что входит внутрь и что с этим делать |
|---|---|
| Mbed TLS | [Everest и P-256](../../../../third_party/lmx_c99_compact/vendor/mbedtls/3rdparty) выбираются конфигурацией. Проверять итоговые цели [MbedTLS.cmake](../../../../third_party/lmx_c99_compact/cmake/MbedTLS.cmake) |
| MongoDB | [libbson, utf8proc и uthash](../../../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src) относятся к клиенту. [Рецепт](../../../../third_party/lmx_c99_compact/extensions/databases/cmake/MongoC.cmake) берёт zlib из общей коллекции. Каталоги zlib-1.3.1 и kms-message в исходниках содержат только ограниченный набор сопроводительных файлов |
| SDL3 | [HIDAPI](../../../../third_party/lmx_c99_compact/vendor/sdl3/src/hidapi) требует драйвера конкретной ОС для доступа к устройствам. [yuv2rgb](../../../../third_party/lmx_c99_compact/vendor/sdl3/src/video/yuv2rgb) обрабатывает пиксели. В терминале исключить оба модуля |
| WebP | [SharpYUV](../../../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv) меняет цветовое пространство в памяти. Управление SIMD и потоками задаёт [рецепт WebP](../../../../third_party/lmx_c99_compact/extensions/media/cmake/WebP.cmake) |
| Архивы | У [kuba_zip](../../../../third_party/lmx_c99_compact/extensions/archives/src/kuba_zip.c.in) свой вариант miniz. [zstd.c](../../../../third_party/lmx_c99_compact/extensions/archives/generated/zstd.c) включает собственные xxHash и divsufsort-lite. У [LZ4](../../../../third_party/lmx_c99_compact/vendor/lz4/lib) свой xxHash. Исключить повторные определения, оставить префиксы [рецепта](../../../../third_party/lmx_c99_compact/extensions/archives/CMakeLists.txt) |
| FlashDB | [FAL](../../../../third_party/lmx_c99_compact/vendor/flashdb/port/fal) требует реализации стирания и записи для конкретной памяти. Выносить её в плату или порт устройства |
| cute_net | [libhydrogen внутри заголовка](../../../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h) использует источник энтропии ОС. Учитывать при проверке платформенной части UDP |
| STB и TinySoundFont | К STB относятся также [отдельные единицы трансляции](../../../../third_party/lmx_c99_compact/src/stb), включая шрифты и Vorbis. [TML](../../../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h) разбирает MIDI. В терминале отключать сами реализации неиспользуемых возможностей |
