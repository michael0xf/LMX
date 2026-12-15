# Повторная проверка данных и файлов, необходимых при работе библиотек

**Граница редакции.** Состав библиотек, команды и результаты ниже относятся к сохранённому срезу ноября 2026 года; новый запуск или совместимость с отремонтированным LMX здесь не утверждаются. Текущие языковые правила — в [карте ремонта](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md), граница нативного API — в [интеграции](INTEGRATION.ru.md). Датированные JSON/log receipts и исходники библиотек сохранены.

Дата: 2026-11-30. Пути ниже отсчитываются от `LMX/third_party/lmx_c99_compact/`.

Проверка выявила и устранила зависимость штатного acoustic demo от абсолютного пути к исходному дереву. Среди **300 файлов предыдущей очистки, 4 243 326 байт**, файлов, которые надо восстановить для работы выбранных профилей библиотек, не обнаружено. Этот вывод относится именно к этому набору удалений. Проверка полноты ранее выбранных native API выполняется отдельно.

## Что проверено

Перечислены все **170 директорий `vendor`**. По реестру сохранённых производственных входов проверены **9 013 C/C++/Objective-C/header/inc файлов**, включая 240 файлов интеграции: поиск фактических строковых литералов после исключения комментариев, открытия файлов, загрузки модулей, переменных окружения и ссылок на ресурсы. Получены 894 кандидата вызовов ввода/вывода и 316 упоминаний имён ресурсов. Это число кандидатов в тексте, а не число обязательных runtime-зависимостей.

Отдельно разобраны выбранные CMake-профили, generated tables, Android glue, Windows deployment helper и все 300 прежних удалений. Для каждого удалённого файла проверен SHA-256 сохранённого оригинала; совпали **300/300**. Встречающиеся ссылки на старые имена сопоставлены с условными ветками сборки, комментариями о генераторах, документацией и одноимёнными файлами из действующих источников.

Числа обхода относятся к реестру до этой проверки. Новые и исправленные файлы проверяются целевой сборкой и отдельной проверкой native coverage. Подробный JSON содержит запись о каждой из 170 директорий, каждое из 300 удалений, 21 групповое обоснование и хеши 153 сохранённых файлов с данными, generated tables или платформенным glue.

## Исправление Quiet

`examples/collection/acoustic_loopback.c` без аргументов открывал `quiet-profiles.json` через абсолютный путь к исходному `vendor/quiet`. Сам файл был сохранён, а CMake также копировал его в `build/extensions/acoustic/share/`; однако demo этой копией не пользовался. Макрос `QUIET_PROFILES_LOCATION` вообще не использовался реализацией выбранного Quiet API.

Теперь CMake один раз получает byte array из **канонического `vendor/quiet/quiet-profiles.json`** и создаёт заголовок по `extensions/acoustic/cmake/default_profiles.h.in`. Штатный demo передаёт встроенный JSON в существующие `quiet_encoder_profile_str` / `quiet_decoder_profile_str`. Публичный API библиотеки не менялся. Вызов demo с явно указанным файлом по-прежнему читает этот файл и сообщает ошибку, если файл отсутствует. Копия JSON в `build/share` сохранена для приложений, которым нужен отдельный файл. JSON вручную не дублируется.

Также удалены недостижимые ветки acoustic CMake с ссылками на старые `examples/pcm_loopback.c` и `tests/*`: этих файлов нет уже в исходном пользовательском архиве; корень компактной поставки принудительно выключает соответствующие старые флаги. Действующий путь — `LMX_BUILD_ARCHIVE_EXAMPLES` / `LMX_ARCHIVE_VERIFY`, target `lmx_example_acoustic_loopback`, CTest `examples.acoustic_loopback`.

Изменены четыре файла:

- `extensions/acoustic/CMakeLists.txt`;
- `extensions/acoustic/cmake/default_profiles.h.in` — новый шаблон;
- `examples/collection/acoustic_loopback.c`;
- `examples/collection/targets.cmake`.

### Проверка переноса

Бинарник и один явный JSON скопированы вне source/build. Через `bwrap` оба исходных дерева целиком закрыты пустыми `tmpfs`, без изменения файлов проекта.

| Проверка | Результат |
|---|---|
| Старый бинарник, запуск без аргументов | FAIL: `quiet error 3` при открытии профилей |
| Старый бинарник, явно переданный вынесенный JSON | PASS |
| Исправленный бинарник, запуск без аргументов | PASS |
| Исправленный бинарник, явно переданный вынесенный JSON | PASS |
| Исправленный бинарник, явно переданный несуществующий JSON | Ожидаемый FAIL; скрытого fallback нет |
| Строгая C99 сборка целевого demo | PASS |
| CTest `examples.acoustic_loopback` | PASS |

Встроены ровно **5 793 байта**, байт в байт совпадающие с исходным JSON. SHA-256: `f461d42f1867251521976bcf58b373819d5bb5e9c7c9b047a7ad61228c93507a`.

## Что приложение должно предоставлять при развёртывании

| Компонент | Фактический контракт выбранного профиля |
|---|---|
| curl + Mbed TLS | Для HTTPS с проверкой сертификата нужен доступный CA bundle/path либо `CURLOPT_CAINFO_BLOB`. В проверенной Linux-сборке (Debian 13.7) выбраны `/etc/ssl/certs/ca-certificates.crt` и `/etc/ssl/certs`. Автоматическое использование системного хранилища Windows/macOS этим профилем не обещается. Ключи и клиентские сертификаты задаёт приложение. |
| libssh2 | Ключи и необязательный `known_hosts` — данные соединения приложения. Их нельзя считать забытым общим payload библиотеки. |
| libxml2 | Каталоги XML/SGML и внешние DTD/schema/entity нужны конкретному документу или настройке через `XML_CATALOG_FILES` / `xmlLoadCatalog`. Обычный разбор XML из памяти не требует поставки общего каталога. Unicode/entity/charset `.inc` сохранены. |
| HDF5 | `HDF5_ENABLE_PLUGIN_SUPPORT=OFF`, SZIP выключен. Внешние filter DLL/SO, хранилище ключей плагинов и `revoked_signatures.txt` в этом профиле не требуются. Данные HDF5 и внешние datasets — входы приложения. Parallel I/O требует MPI на целевой машине. |
| netCDF / PnetCDF | Файлы данных, NCZarr store и `.ncrc`/`.dodsrc` — входы или состояние приложения. DAP/byterange наследуют TLS-контракт curl. S3 и дополнительные SZIP/BZ2/BLOSC/ZSTD/NCZarr filter profiles выключены. MPI остаётся зависимостью parallel-профиля. |
| libpq | `pg_service.conf` и password files необязательны и принадлежат конфигурации соединения. Source-профиль собирается с `--disable-nls` и без SSL, поэтому удалённые `.po` и TLS root files ему не нужны. Существующий Windows helper копирует выбранный runtime libpq. |
| MongoDB | SSL/SASL/client-side encryption/AWS выключены; используется общий LMX zlib. Удалённый KMS/AWS и дубликат zlib не являются потерянными runtime-данными этого профиля. |
| SDL | В headless выключены native video/render/GPU. Проверенная аудиоконфигурация SDL — disk/dummy. ALSA/Pulse/PipeWire/JACK/DBus/libudev/Wayland/Vulkan/GPU выключены wrapper-ом. В обычной сборке X11/OpenGL нужны SDK/драйверы целевой системы. Java JNI glue для Android сохранён и должен войти в Android-приложение. OpenVR выключен; включившее его приложение предоставляет свой action manifest. |
| Sokol | Выбранные renderer backends — GLCORE/GLES3/VULKAN; им нужны драйверы/loader платформы. Headless исключает native renderer. Упоминания D3D compiler DLL в невыбранных ветках upstream не требуют добавления этих DLL в данную поставку. |
| miniaudio | Реальные audio device backends могут загружать системные ALSA/Pulse/JACK, Windows DLL, Apple frameworks, Android OpenSLES/AAudio. Это отдельный контракт, не зависящий от выключения backend-ов SDL. |
| tinyfiledialogs | GUI backend использует найденные программы/API целевой системы; доступность UI и console fallback определяется при работе. |
| NNabla/KANN/NNoM/Genann и media/font API | Модели, веса, NNB, SF2/MIDI, пользовательские шрифты и изображения — входы конкретной операции. Они не являются обязательной встроенной моделью или универсальным банком шрифтов. Generated NNabla ABI/context сохранены; встроенный default font Nuklear тоже сохранён. |
| SQLite, файловые системы, APR, isocline | Базы, WAL/journal, history, flash images и пользовательские extension modules создаются/передаются приложением. APR-Util DSO backends выключены. |
| c-ares/libevent, libsodium, системные helpers | Resolver/hosts config, procfs, источники энтропии и системные библиотеки предоставляет ОС. Копировать эти файлы с машины сборки в архив не требуется. |

## Перепроверка прежних удалений

Ни одна из следующих групп не потеряла нужный для выбранного профиля runtime payload:

- **85 MongoDB-файлов:** дублирующая встроенная zlib и выключенный KMS/AWS. Обязательные `zconf.h.in` и notices сохранены; реальный zlib берётся из общего target.
- **66 HDF5-файлов:** конфигурация отсутствующих C++/Fortran/Java/Python bindings, их examples и packaging/signing. C и HL-профиль, CMake install/export inputs сохранены; packages выключены.
- **47 SDL-файлов:** maintainer/release/website/legacy Android scaffolding. Сохранены действующие CMake configs, compiled controller/Unicode/blitter/dynapi tables и 12 runtime Java-файлов Android.
- **29 NNabla-файлов:** невыбранный CLI, старое orchestration/codegen и относящиеся к ним документы. LMX extension собирает сохранённые C/headers и `function_context.c` напрямую.
- **19 PostgreSQL-файлов:** переводы `.po`/LINGUAS для выключенного NLS.
- **13 NetSurf-файлов:** генераторы/их входы и невыбранный libxml DOM backend. Готовые entity/alias/color/CSS таблицы сохранены, DOM использует Expat.
- **9 libxml2-файлов:** maintainer generators; generated `.inc` сохранены.
- **9 Expat-файлов:** Autotools templates при выбранной CMake-сборке.
- **7 tinycbor-файлов:** CLI и maintainer tag generator.
- **6 Fusion-файлов:** примеры отдельно отсутствующего Python binding, не C runtime.
- **Остальные 3 libtiff + 2 cglm + 1 coreMQTT + 1 hiredis + 1 netCDF + 1 PCRE2 + 1 PDFio:** документация/генераторы документации, Swift/Qt glue, выключенный CLI или maintainer guides. Native targets и выбранные короткие примеры остаются.

Файлы вроде libdom `/usr/share/dict/words` относятся к `TEST_RIG`; diagnostic dumps libccd/libdmtx/Liquid-DSP являются выходами. Имена XML-файлов XLSX внутри ZIP также не являются отсутствующими файлами ОС.

## Воспроизводимость и границы

`audit_runtime_inputs.py` принимает `--collection`, `--retention`, `--removed`, `--output`. Он принимает опубликованные JSON-реестры либо рабочие списки удалений. `--quarantine` необязателен: при наличии сохранённых оригиналов добавляется проверка SHA-256. Результаты поиска являются кандидатами для сопоставления с выбранным профилем, а не автоматическим основанием возвращать каждый упомянутый файл.

Исполненная переносная проверка — Linux x86_64/headless. Она не подменяет запуск на Windows/macOS/Android/MIR/WASM/RISC-V или проверку каждого upstream `#ifdef`. Классификация ресурсов основана на сохранённых исходниках и фактических выбранных конфигурациях; отсутствующие пользовательские модели, сертификаты и выключенные плагины не объявляются дефектами архива.

Подробная квитанция: [runtime_inputs_20261130.json](validation/runtime_inputs_20261130.json). Scanner: [audit_runtime_inputs.py](tools/audit_runtime_inputs.py). Текущая выполненная среда — Debian GNU/Linux 13.7 x86-64; отдельного запуска на Ubuntu этот отчёт не заявляет.
