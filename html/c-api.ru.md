# API встраиваемой библиотеки

Вы можете использовать все возможности LMX в своём приложении. В частности, непосредственно из встраиваемой библиотеки можно запустить микросервис LMX, хранить данные в формате LMX и т.д.

[Поля](#fields) · [Таблицы LMX](#tables) · [Документ Mix](#mix) · [Операции над документом](#recipes) · [Сеть и загрузчик](#loader) · [Подключаемые функции](#optional) · [Вызов метода](#methods) · [Каталог библиотек](#catalog) · [Python](#python)

<a id="fields"></a>
## Чтение и изменение полей

Функция `lmx_read` разбирает документ в памяти без исполнения кода. `lmx_get` находит поле по имени, `lmx_put_long` записывает целое число, а `lmx_write` возвращает документ в кодировке UTF-8. Например, так можно увеличить счётчик `count` на единицу.

```c
static const char input[] = "count: 0\n";
doc = lmx_read(c, input, sizeof input - 1);
if (!doc) goto error;
field = lmx_get(doc, "count");
if (!field || lmx_as_long(field, &count) != LMX_OK)
    goto error;
if (count == LONG_MAX) goto overflow;
if (lmx_put_long(doc, "count", count + 1) != LMX_OK)
    goto error;
text = lmx_write(doc);
if (!text) goto error;
```

Результат — `count: 1`. Вызов `lmx_open(LMX_ABI_1)` создаёт контекст `c`. Константа `LMX_ABI_1` задаёт версию двоичного интерфейса программы и библиотеки. В [полном примере на C](c-api/example.c) показаны создание контекста, обработка ошибок и освобождение памяти. Все функции объявлены в [lmx.h](c-api/lmx.h).

`lmx_view` возвращает адрес и длину буфера. Буфер доступен до освобождения `text`. Для каждого полученного дескриптора вызовите `lmx_release`, затем закройте контекст через `lmx_close(c)`. [Время жизни данных](reading/memory.ru.md#reading-content) · [Переносимость кода на C](reading/portable-c.ru.md#reading-content).

### Поиск по имени и номеру

- `lmx_get` ищет единственное поле. Если поля нет, `lmx_status(c)` возвращает `LMX_NOT_FOUND`, если имя повторяется — `LMX_AMBIGUOUS`. Ноль, пустая строка и пустая структура `count:` различаются и при поиске считаются найденными значениями.
- `lmx_nth(doc, "tag", 3, 1)` выбирает второе поле `tag`. Число 3 задаёт длину имени в байтах, 1 — номер вхождения, начиная с нуля.
- `lmx_count`, `lmx_key` и `lmx_at` позволяют обойти все поля в исходном порядке, включая безымянные.
- `lmx_put` создаёт или заменяет поле, `lmx_append` добавляет вхождение, `lmx_erase` удаляет поле по номеру. После изменения заново получите нужные дочерние поля.

[Поля и пути](operators/graph.ru.md#base-field-paths) · [Отсутствующее значение](operators/maybe.ru.md) · [Поиск по ключу](reading/maps-hashes.ru.md#reading-content).

<a id="tables"></a>
## Таблицы LMX

Фрагмент отчёта об урожае из [грамматики LMX](read.html?doc=grammar&lang=ru#единая-запись-данных-и-разметки).

```lmx
table:
    columns: (serial "id") region           crop    (real "tons") (decimal "moisture")
    rows:
             1             "north field"    wheat   12.50         0.14
             2             "south field"    corn    8.75          0.19
             3             "east ridge"     barley  10.00         0.16
             4             "river lowland"  rice    21.30         0.22
```

В `columns` пять описателей столбцов. Группа `(real "tons")` занимает одну позицию. В `rows` записаны четыре строки по пять ячеек. Дополнительные пробелы служат для выравнивания. [Табличный профиль LMX](read.html?doc=semantics&lang=ru#registries).

### Чтение ячейки

После чтения фрагмента через `lmx_read` поле `table` доступно в корне документа `doc`. При нумерации с нуля значение `region` во второй строке имеет индекс `1 × 5 + 1 = 6`.

```c
sheet = lmx_get(doc, "table");
if (!sheet) goto error;
rows = lmx_get(sheet, "rows");
if (!rows) goto error;
region = lmx_at(rows, 6);
if (!region || lmx_view(region, &p, &n) != LMX_OK)
    goto error;
```

`p` указывает на текст `south field` длиной `n = 11` байтов. Вызов `lmx_write(doc)` возвращает весь документ в формате LMX.

### Выборка и расчёт по столбцу

Функция `lmx_do` принимает контекст, имя операции, входное значение и параметры. `table.open` проверяет структуру таблицы и сопоставляет имена столбцов с номерами без копирования строк. Для подсчёта общего урожая передадим в `table.sum` имя столбца `tons`.

```c
static const char column[] = "column: \"tons\"\n";
t = lmx_do(c, "table.open", sheet, NULL);
if (!t) goto error;
opt = lmx_read(c, column, sizeof column - 1);
if (!opt) goto error;
sum = lmx_do(c, "table.sum", t, opt);
if (!sum || lmx_as_double(sum, &total) != LMX_OK)
    goto error;
```

В переменной `total` типа `double` получим **52,55 т**.

- `table.find` ищет по первому столбцу `id`. Ключу `2` соответствует строка с индексом `1`.
- `table.cell` для строки `1` и столбца `tons` возвращает `8.75`. `table.column` возвращает весь столбец.
- `table.where` с параметрами `column: "tons"`, `op: "ge"` и `value: 10.00` выбирает строки `0, 2, 3`. Передав их номера в `table.select` и применив `table.sum` к выборке, получим **43,80 т**.
- `table.order` по возрастанию `tons` возвращает номера `1, 2, 0, 3`. Исходный порядок строк сохраняется.

[Таблицы и запросы на примерах](read.html?doc=guide&lang=ru#tables-and-registries) · [Доступ по индексу](operators/seq.ru.md#base-array-access) · [Массивы и списки](reading/arrays-lists.ru.md#reading-content).

<a id="mix"></a>
## Документ Mix

В документе Mix данные и разметка хранятся вместе. Метки задают интервалы, которые могут пересекаться. Например, в описании кадра полужирное начертание распространяется на первые два поля, синий цвет — на последние два.

```lmx
{style: bold}
target: "M31"
{color: blue}
filter: "L"
{end: bold}
seconds: 60
{end: blue}
```

В поле `filter` действуют обе метки, в `seconds` — только цвет. Программа обработки данных читает три поля. Редактор дополнительно получает границы интервалов и их содержимое.

- `mix.open` открывает документ в памяти. `mix.at` возвращает метки в заданной позиции, `mix.ranges` — таблицу интервалов.
- `mix.cursor` ставит закладку между ячейками. При вставке через `mix.splice` сторона привязки определяет, останется закладка перед вставленным фрагментом или после него.
- `mix.mark` добавляет метку между двумя курсорами. `mix.slice` копирует фрагмент с попавшими в него частями интервалов. `mix.write` сохраняет документ с разметкой.

Эти операции работают локально. Ячейка может сама содержать документ. [Адрес ячейки](read.html?doc=semantics&lang=ru#worldwide) задаёт её положение в дереве, а путь к полю выбирает значение внутри документа. [Пример в LMX Commander](read.html?doc=commander&lang=ru#document).

[Метки Mix](read.html?doc=grammar&lang=ru#mix) · [Пересекающиеся интервалы](read.html?doc=semantics&lang=ru#mix) · [Текст и кодировки](reading/unicode-text.ru.md#reading-content).

<a id="recipes"></a>
## Операции над документом

- **Настройки.** `path.get` выбирает значение по последовательности имён и индексов. `data.overlay` накладывает пользовательские настройки на общие, `data.origin` указывает источник значения. [Файлы настроек](reading/configuration.ru.md#reading-content).
- **Проверка структуры.** `schema.check` возвращает пути к отсутствующим полям и значениям неверного типа. `data.pick` оставляет указанные поля.
- **Изменения.** `data.diff` сравнивает две редакции. `data.patch` проверяет исходные значения и применяет изменения либо сообщает путь к месту конфликта. `data.invert` строит обратную правку.
- **Ссылки.** `graph.walk` обходит узлы документа, `graph.refs` находит все пути к заданному узлу. [Копирование и связи](operators/graph.ru.md#operator-copy).
- **Позиции в тексте.** `text.lines` строит список смещений начала строк, `text.position` определяет по смещению строку и столбец. [Текстовые операции](operators/text.ru.md).
- **Обработка таблиц.** `table.index` строит индекс по ключу. `table.join` связывает таблицу со справочником участков, `table.group` группирует строки по культуре, `table.transpose` меняет местами строки и столбцы.
- **Повторная обработка.** `plan.make` сохраняет последовательность операций с параметрами. `plan.run` применяет её к другому документу с теми же именами полей.

<a id="loader"></a>
## Сеть и загрузчик

В поставку входят ядро LMX, загрузчик со встроенной [libcurl](operators/net.ru.md) и средства проверки и распаковки файлов.

- `http.get` возвращает код ответа, заголовки и тело. Перед разбором документа проверьте код ответа. `http.download` записывает данные в файл с ограничением размера. [Протокол HTTP](reading/http.ru.md#reading-content).
- `module.list` перечисляет доступные версии для выбранной платформы. `module.plan` показывает источник, каталог установки, зависимости и объём загрузки. Для составления плана достаточно локального списка.
- `module.apply` выполняет подтверждённый план установки. Загрузчик проверяет подпись списка, размер и контрольную сумму файла. Источником может быть GitHub, зеркало GitLab или локальный каталог. [Контрольные суммы](reading/checksums.ru.md#reading-content).
- `module.find` находит установленную версию, `module.attach` подключает модуль, `module.detach` отключает его.

В полной сборке LMX Commander модули LMX уже собраны вместе. Компиляторы и Python устанавливаются отдельно. [Устройство загрузчика](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/README.md).

<a id="optional"></a>
## Подключаемые функции

### Сколько весит одна запятая

Сижу, чешу репу. Надо прочитать ведомость, выбрать отделы, разославшие меньше пяти писем, и напечатать им по наклейке со штрихкодом. Призвал на помощь агента. Агент подумал и предложил скачать гигабайт.

— А что в нём?

— Всё необходимое.

— А что из необходимого у нас уже есть?

Тут мы с агентом впервые заглянули в одну и ту же [книжку](#catalog). Оказалось, что ведомость мы прочитали ещё в начале главы, а приёмную уже нашли. Не хватало штрихкода.

Встраиваемый LMX вместе с графом ядра и загрузчиком занимает около **9 Мбайт**. Сколько придётся получить сверх того, зависит от того, что вы собрались делать.

Если решите скачать все библиотеки из каталога LMX, рассчитывайте на объём менее **50 Мбайт**. Сюда входят даже [расчёт орбит искусственных спутников](operators/orbit.ru.md) и [поддержка формата netCDF-5 (CDF-5)](operators/document-netcdf.ru.md). Компиляторы и Python устанавливаются отдельно.

### Поиск функции в каталоге

Для работы с таблицами достаточно ядра LMX. Пример поиска дополнительной функции — расчёт орбиты по запросу `orbit`.

```c
query = lmx_text(c, "orbit", 5);
if (!query) goto error;
offers = lmx_do(c, "catalog.find", query, NULL);
if (!offers) goto error;
```

`catalog.find` возвращает таблицу операций с именами методов, библиотеками и признаком готовности. `catalog.describe` выдаёт описание аргументов и результата. По ответу `catalog.available` приложение определяет, можно ли сразу вызвать метод, достаточно ли подключить установленный модуль или потребуется загрузка. Поиск и составление плана ничего не устанавливают.

<a id="methods"></a>
### Вызов метода

В [справочнике операторов](operators.html?lang=ru) описаны вызовы библиотек из LMX. Через тот же [адаптер](operators.ru.md#adapter-use) программа на C или Python получает доступ к функции по её имени в LMX. Адаптер отвечает за преобразование типов и порядок аргументов.

В подключённом [учебном модуле toy](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/toy/toy.lm2) метод `decimal\half\of` делит целое число пополам.

```c
half = lmx_bind(toy, "decimal\\half\\of");
if (!half) goto error;
ten = lmx_long(c, 10);
if (!ten) goto error;
five = lmx_invoke(half, 1, &ten, NULL);
if (!five) goto error;
```

`lmx_bind` находит метод в заданном модуле. `lmx_invoke` принимает его дескриптор, число позиционных аргументов, их массив и структуру именованных аргументов. В этом примере результат равен `5`. При повторном вызове можно использовать тот же дескриптор.

[Методы и аргументы](operators/call.ru.md#base-call-forms) · [Передача сообщений](operators/message.ru.md#base-message-operations) · [События и ожидание](reading/events-async.ru.md#reading-content).

### Примеры подключаемых операций

- **Обмен данными.** После подключения [модуля JSON](operators/document-json.ru.md) `json.read` преобразует входные байты в значения LMX. `json.write` выполняет обратное преобразование для представимых значений. [Формат JSON](reading/json.ru.md#reading-content).
- **Совместное редактирование.** В [WorldWideMix](operators/basic.ru.md#wwm-api) `wwm.open` открывает сеанс с собственным курсором. `wwm.edit` отправляет правку с номером редакции. При конфликте приложение перечитывает изменённый участок. [Совместная работа в Commander](read.html?doc=commander&lang=ru#wwm).
- **Архивы.** `archive.list` возвращает таблицу имён и размеров, `archive.read` извлекает выбранный файл. [Операторы](operators/archive.ru.md) · [Сжатие данных](reading/compression.ru.md#reading-content).
- **Этикетки.** `db.query` выбирает запись об образце, `barcode.encode` кодирует его номер, `pdf.page` размещает штрихкод на странице. [Запросы SQL](reading/sql.ru.md#reading-content) · [Штрихкоды](reading/barcodes.ru.md#reading-content) · [Печать](reading/pdf-print.ru.md#reading-content).
- **Изображения.** `image.info` возвращает размеры, `image.resize` масштабирует изображение, `image.canvas` изменяет размер холста. [LMX Paint](read.html?doc=paint&lang=ru#canvas) · [Пиксели](reading/pixels.ru.md#reading-content).
- **Звук.** `audio.decode` декодирует запись, `signal.spectrum` вычисляет частотный спектр сигнала. [Преобразование Фурье](reading/fourier.ru.md#reading-content).
- **Координаты.** `geo.distance` вычисляет расстояния между последовательными точками маршрута. `table.sum` суммирует длины участков. [Геодезия](reading/geodesy.ru.md#reading-content).
- **Телеметрия.** `sensor.read` получает показание, `series.window` выделяет последние десять значений. При выполнении заданного условия приложение отправляет сообщение через `mqtt.publish`. [Протокол MQTT](reading/mqtt.ru.md#reading-content).

<a id="catalog"></a>
### Каталог библиотек

Название задачи ведёт к [операторам языка](operators.html?lang=ru), название библиотеки — к примеру вызова. Последняя ссылка в строке открывает статью из раздела [«Занимательное чтение»](read.html?doc=html/reading/index.ru.md&lang=ru). В каталог включены и встроенные библиотеки.

<a id="catalog-groups"></a>

<details>
<summary>Сеть, передача данных и защита соединения</summary>

- [Скачать файл, передать пакет, открыть соединение](operators/net.ru.md) — [libcurl](../docs/core_catalog/bindings/help/base_curl.ru.md#example), [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [cute_net](../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example), [Dyad](../docs/core_catalog/bindings/help/systems_dyad.ru.md#example), [ENet](../docs/core_catalog/bindings/help/systems_enet.ru.md#example), [lwIP](../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) · [Чем отличаются TCP и UDP](reading/sockets.ru.md#reading-content)
- [Разобрать запрос HTTP по частям](operators/net-http.ru.md) — [llhttp](../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#example) · [Запрос и ответ](reading/http.ru.md#reading-content)
- [Узнать адрес по имени компьютера](operators/net-dns.ru.md) — [c-ares](../docs/core_catalog/bindings/help/network_extra_cares.ru.md#example) · [Кто отвечает на вопросы DNS](reading/names-addresses.ru.md#reading-content)
- [Найти службы в местной сети](operators/net-discovery.ru.md) — [mdns](../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#example) · [Как mDNS находит соседей](reading/names-addresses.ru.md#reading-content)
- [Дождаться данных сразу от нескольких соединений](operators/net-event.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Libevent](../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) · [Цикл событий](reading/events-async.ru.md#reading-content)
- [Открыть сеанс SSH](operators/net-ssh.ru.md) — [libssh2](../docs/core_catalog/bindings/help/systems_libssh2.ru.md#example) · [Как клиент узнаёт сервер](reading/ssh-files.ru.md#reading-content)
- [Установить защищённое соединение TLS](operators/net-tls.ru.md) — [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) · [Зачем проверять имя узла](reading/ssh-files.ru.md#reading-content)
- [Прочитать и проверить сертификат](operators/crypto-certificate.ru.md) — [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) · [Что подтверждает подпись](reading/public-key.ru.md#reading-content)
- [Зашифровать сообщение или проверить подпись](operators/crypto.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libsodium](../docs/core_catalog/bindings/help/base_libsodium.ru.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example), [Monocypher](../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) · [Какие данные видны снаружи](reading/encryption.ru.md#reading-content)
- [Вычислить хеш блока данных](operators/hash.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [xxHash](../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#example) · [Как хеш ускоряет поиск](reading/maps-hashes.ru.md#reading-content)
- [Подписаться на сообщения по теме в MQTT](operators/net-mqtt.ru.md) — [coreMQTT](../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#example) · [Кому достанется последнее сообщение](reading/mqtt.ru.md#reading-content)
- [Передать сообщение по шине CAN](operators/net-can.ru.md) — [libcanard](../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#example) · [Кто первым займёт шину](reading/fieldbus.ru.md#reading-content)
- [Прочитать регистр прибора по Modbus](operators/net-modbus.ru.md) — [nanoMODBUS](../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#example) · [О чём договорились приборы](reading/fieldbus.ru.md#reading-content)
- [Исправить ошибки при передаче данных](operators/code-channel.ru.md) — [libcorrect](../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#example) · [Как передать биты сквозь шум](reading/modems.ru.md#reading-content)

</details>

<details>
<summary>Файлы, архивы и базы данных</summary>

- [Прочитать каталог или открыть файл во флеш-памяти](operators/fs.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [FatFs](../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [littlefs](../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [SPIFFS](../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#example) · [Куда попадают данные после записи](reading/files-paths.ru.md#reading-content)
- [Собрать путь из частей, найти каталог программы](operators/os-path.ru.md) — [cwalk](../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [tinydir](../docs/core_catalog/bindings/help/systems_tinydir.ru.md#example), [whereami](../docs/core_catalog/bindings/help/extras_whereami.ru.md#example) · [Где начинается расширение файла](reading/files-paths.ru.md#reading-content)
- [Сжать блок данных, упаковать или распаковать файлы](operators/archive.ru.md) — [heatshrink](../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#example), [LZ4](../docs/core_catalog/bindings/help/systems_lz4.ru.md#example), [LZMA SDK](../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example), [microtar](../docs/core_catalog/bindings/help/systems_microtar.ru.md#example), [miniz](../docs/core_catalog/bindings/help/systems_miniz.ru.md#example), [MiniZip](../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#example), [zip](../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#example), [zlib](../docs/core_catalog/bindings/help/base_zlib.ru.md#example), [Zstandard](../docs/core_catalog/bindings/help/archives_zstd.ru.md#example) · [Что лежит в архиве](reading/archives.ru.md#reading-content)
- [Найти запись по ключу](operators/db.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) · [Когда два ключа равны](reading/maps-hashes.ru.md#reading-content)
- [Читать из трёх разных баз в одном цикле](operators/db-client.ru.md) — [MySQL](operators/db-mysql.ru.md#example), [PostgreSQL](operators/db-postgresql.ru.md#example), [MongoDB](operators/db-mongodb.ru.md#example) · [Как читать результат по строкам](reading/sql.ru.md#reading-content)
- [Выполнить запрос SQL](operators/db-sql.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libpq](../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example), [SQLite](../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) · [Зачем нужны транзакции](reading/sql.ru.md#reading-content)
- [Найти ближайшие векторы в SQLite](operators/db-sql-vector.ru.md) — [sqlite-vec](../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#example) · [Как измерить сходство](reading/embeddings.ru.md#reading-content)
- [Прочитать значение из Redis](operators/db-redis.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [hiredis](../docs/core_catalog/bindings/help/databases_hiredis.ru.md#example) · [Два запроса до первого ответа](reading/key-value.ru.md#reading-content)
- [Выбрать документы из коллекции MongoDB](operators/db-document.ru.md) — [MongoDB C Driver](../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) · [Вложить запись или дать ссылку](reading/document-database.ru.md#reading-content)
- [Записать показания во флеш-память](operators/db-flash.ru.md) — [FlashDB](../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#example) · [Что стоит хранить вместе](reading/key-value.ru.md#reading-content)
- [Прочитать настройки из YAML, TOML или INI](operators/document-config.ru.md) — [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [inih](../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#example), [LibYAML](../docs/core_catalog/bindings/help/documents_libyaml.ru.md#example), [tomlc99](../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#example) · [Как выбирается значение настройки](reading/configuration.ru.md#reading-content)
- [Разобрать документ JSON](operators/document-json.ru.md) — [cJSON](../docs/core_catalog/bindings/help/systems_cjson.ru.md#example), [Jansson](../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#example), [jsmn](../docs/core_catalog/bindings/help/systems_jsmn.ru.md#example), [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) · [Чем ноль отличается от null](reading/json.ru.md#reading-content)
- [Прочитать поля двоичного документа BSON](operators/document-bson.ru.md) — [libbson](../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) · [Где записаны типы полей](reading/binary-messages.ru.md#reading-content)
- [Упаковать данные в MessagePack, CBOR или Protocol Buffers](operators/document-binary.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [CMP](../docs/core_catalog/bindings/help/archives_cmp.ru.md#example), [MPack](../docs/core_catalog/bindings/help/archives_mpack.ru.md#example), [Nanopb](../docs/core_catalog/bindings/help/archives_nanopb.ru.md#example), [QCBOR](../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TinyCBOR](../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) · [Как передать запись в байтах](reading/binary-messages.ru.md#reading-content)

</details>

<details>
<summary>Текст, веб-страницы, таблицы и печать</summary>

- [Преобразовать число в строку, разобрать текст](operators/text.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [LibWapcaplet](../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#example), [Ryū](../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example), [tiny-regex-c](../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#example), [utf8.h](../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#example) · [Пять байтов для четырёх букв](reading/unicode-text.ru.md#reading-content)
- [Найти границы слов и точки разрыва строки](operators/text-unicode.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [LibParserUtils](../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#example), [libunibreak](../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Что считать одним символом](reading/unicode-text.ru.md#reading-content)
- [Построить указатель для поиска в длинном тексте](operators/text-search.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libdivsufsort](../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#example) · [Две записи одной буквы](reading/unicode-text.ru.md#reading-content)
- [Найти совпадения по регулярному выражению](operators/text-regex.ru.md) — [PCRE2](../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#example) · [Как устроен образец для поиска](reading/patterns-parsing.ru.md#reading-content)
- [Получить очертания букв из файла шрифта](operators/text-font.ru.md) — [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example) · [Чем буква отличается от глифа](reading/fonts.ru.md#reading-content)
- [Разобрать разметку Markdown, HTML или XML](operators/document-markup.ru.md) — [Expat](../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#example), [ezXML](../docs/core_catalog/bindings/help/documents_ezxml.ru.md#example), [Gumbo](../docs/core_catalog/bindings/help/documents_gumbo.ru.md#example), [MD4C](../docs/core_catalog/bindings/help/documents_md4c.ru.md#example), [yxml](../docs/core_catalog/bindings/help/documents_yxml.ru.md#example) · [Как Markdown обозначает структуру](reading/markdown.ru.md#reading-content)
- [Прочитать веб-страницу как документ HTML](operators/document-html.ru.md) — [Hubbub](../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#example), [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Что сообщают теги](reading/html-dom.ru.md#reading-content)
- [Пройти по дереву элементов страницы](operators/document-dom.ru.md) — [LibDOM](../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) · [Где происходит событие](reading/html-dom.ru.md#reading-content)
- [Подобрать стили CSS для элемента](operators/document-css.ru.md) — [LibCSS](../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#example) · [От разметки к расположению на экране](reading/html-dom.ru.md#reading-content)
- [Прочитать или записать XML](operators/document-xml.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Дерево или поток событий](reading/xml.ru.md#reading-content)
- [Проверить документ по схеме](operators/document-schema.ru.md) — [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Чего не проверяет синтаксис](reading/xml.ru.md#reading-content)
- [Выбрать узлы по выражению XPath](operators/document-xpath.ru.md) — [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Как найти ветвь в дереве](reading/xml.ru.md#reading-content)
- [Прочитать строки листа XLS или XLSX](operators/document-sheet.ru.md) — [libxls](../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#example), [XLSX I/O](../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#example) · [От каких ячеек зависит формула](reading/spreadsheets.ru.md#reading-content)
- [Создать отчёт или прочитать объекты PDF](operators/document-pdf.ru.md) — [PDFGen](../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#example), [PDFio](../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#example) · [Где на странице начинается текст](reading/pdf-print.ru.md#reading-content)

</details>

<details>
<summary>Числа, матрицы, обработка сигналов и нейронные сети</summary>

- [Посчитать факториал, который не помещается в машинное слово](operators/number-bigint.ru.md) — [imath](../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#example), [LibTomMath](../docs/core_catalog/bindings/help/base_libtommath.ru.md#example) · [Где хранятся лишние разряды](reading/big-integers.ru.md#reading-content)
- [Вести расчёты в десятичной системе](operators/number-decimal.ru.md) — [decNumber](../docs/core_catalog/bindings/help/base_decnumber.ru.md#example), [mpdecimal](../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) · [Сложение десятичных дробей](reading/floating-point.ru.md#reading-content)
- [Считать с фиксированной точкой](operators/number-fixed.ru.md) — [libfixmath](../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#example) · [Как выбрать шаг](reading/floating-point.ru.md#reading-content)
- [Преобразовать числа с плавающей точкой](operators/number-float.ru.md) — [Berkeley SoftFloat](../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#example), [FP16](../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#example) · [Как записать 1,5 в binary16](reading/floating-point.ru.md#reading-content)
- [Выбрать точность вещественных вычислений](operators/number-real.ru.md) — [libbf](../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#example), [LibTomFloat](../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#example) · [Когда округление меняет результат](reading/floating-point.ru.md#reading-content)
- [Извлечь корень или вычислить синус](operators/math.ru.md) — [Cephes](../docs/core_catalog/bindings/help/base_cephes.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example) · [От угла к координатам](reading/elementary-functions.ru.md#reading-content)
- [Повернуть вектор, перемножить матрицы](operators/math-linear.ru.md) — [cglm](../docs/core_catalog/bindings/help/extras_cglm.ru.md#example), [libfixmatrix](../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example), [linmath.h](../docs/core_catalog/bindings/help/base_linmath.ru.md#example) · [Как матрица меняет координаты](reading/vectors-transforms.ru.md#reading-content)
- [Подобрать кривую по измерениям](operators/math-fit.ru.md) — [CMinpack](../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#example), [CMPFIT](../docs/core_catalog/bindings/help/base_cmpfit.ru.md#example) · [Чем измерить ошибку](reading/optimization.ru.md#reading-content)
- [Провести плавную кривую по опорным точкам](operators/math-spline.ru.md) — [TinySpline](../docs/core_catalog/bindings/help/base_tinyspline.ru.md#example) · [Как состыковать части кривой](reading/splines.ru.md#reading-content)
- [Уточнить оценку по показаниям датчика](operators/math-filter.ru.md) — [libfixkalman](../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#example) · [Как измерение поправляет прогноз](reading/sensor-fusion.ru.md#reading-content)
- [Найти площадь под кривой или интеграл по области](operators/math-integrate.ru.md) — [CQUADPACK](../docs/core_catalog/bindings/help/base_cquadpack.ru.md#example), [Sparse Grid HW](../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#example), [Stroud Rule](../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#example) · [Что даёт одна трапеция](reading/integration.ru.md#reading-content)
- [Решить систему дифференциальных уравнений](operators/math-ode.ru.md) — [liblsoda](../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#example) · [Зачем менять величину шага](reading/differential-equations.ru.md#reading-content)
- [Найти минимум функции](operators/math-optimize.ru.md) — [libLBFGS](../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#example) · [Почему поиск остановился](reading/optimization.ru.md#reading-content)
- [Разложить сигнал по частотам или по вейвлетам](operators/math-transform.ru.md) — [KISS FFT](../docs/core_catalog/bindings/help/base_kissfft.ru.md#example), [PFFFT](../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#example), [wavelib](../docs/core_catalog/bindings/help/base_wavelib.ru.md#example) · [От номера к частоте](reading/fourier.ru.md#reading-content)
- [Получить случайные числа или последовательность Соболя](operators/random.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [libsodium](../docs/core_catalog/bindings/help/base_libsodium.ru.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example), [PCG](../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [Sobol](../docs/core_catalog/bindings/help/base_sobol.ru.md#example), [xoshiro / xoroshiro](../docs/core_catalog/bindings/help/base_xoshiro.ru.md#example) · [Откуда берётся следующее число](reading/random-sampling.ru.md#reading-content)
- [Выполнить операции над многомерными массивами](operators/tensor.ru.md) — [mint](../docs/core_catalog/bindings/help/tensors_mint.ru.md#example), [utensil](../docs/core_catalog/bindings/help/tensors_utensil.ru.md#example) · [Тензоры и слои](reading/neural-networks.ru.md#reading-content)
- [Обучить небольшую нейронную сеть или получить прогноз](operators/ml.ru.md) — [Genann](../docs/core_catalog/bindings/help/genann_genann.ru.md#example), [KANN](../docs/core_catalog/bindings/help/kann_kann.ru.md#example), [Neural Network (afan0918)](../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#example), [NNoM](../docs/core_catalog/bindings/help/nnom_nnom.ru.md#example), [Tinn](../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#example) · [Как сеть учится на ошибках](reading/neural-networks.ru.md#reading-content)
- [Представить слова векторами](operators/ml-embedding.ru.md) — [LMX Static Embeddings](../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#example) · [Как у слова появляются координаты](reading/embeddings.ru.md#reading-content)
- [Выполнить расчёт по готовой модели NNabla](operators/ml-nnabla.ru.md) — [NNabla C Runtime](../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#example) · [От входных данных к прогнозу](reading/neural-networks.ru.md#reading-content)

</details>

<details>
<summary>Карты, измерения, научные данные и орбиты</summary>

- [Вычислить расстояние на Земле или найти объект на карте](operators/geo.ru.md) — [GeographicLib C](../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#example), [H3](../docs/core_catalog/bindings/help/geospatial_h3.ru.md#example), [minmea](../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#example), [rtree.c](../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#example), [Shapelib](../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#example) · [Сколько километров в одном градусе](reading/geodesy.ru.md#reading-content)
- [Проверить, пересекаются ли две фигуры](operators/geo-collision.ru.md) — [cute_c2](../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#example), [libccd](../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#example) · [Как сузить круг поиска](reading/spatial-index.ru.md#reading-content)
- [Разбить многоугольник на треугольники](operators/geo-tessellation.ru.md) — [libtess2](../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#example) · [Зачем делить контур на части](reading/collisions.ru.md#reading-content)
- [Прочитать карту из редактора Tiled](operators/document-map.ru.md) — [cute_tiled](../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#example) · [Как собрать мир из клеток](reading/tilemaps.ru.md#reading-content)
- [Объединить показания гироскопа и акселерометра](operators/sensor.ru.md) — [Fusion](../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как согласовать разные измерения](reading/sensor-fusion.ru.md#reading-content)
- [Отрегулировать систему по отклонению от заданного значения](operators/control.ru.md) — [PID](../docs/core_catalog/bindings/help/control_extra_pid.ru.md#example) · [Зачем регулятору обратная связь](reading/feedback-control.ru.md#reading-content)
- [Прочитать матрицу из файла MAT](operators/document-matrix.ru.md) — [Matio](../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#example) · [О чём говорят размеры массива](reading/scientific-arrays.ru.md#reading-content)
- [Открыть набор данных в иерархии HDF5](operators/document-hdf5.ru.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) · [Данные и их описание](reading/scientific-arrays.ru.md#reading-content)
- [Выбрать строки и столбцы таблицы HDF5](operators/document-table.ru.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) · [Зачем делить массив на блоки](reading/scientific-arrays.ru.md#reading-content)
- [Извлечь изображение и палитру из HDF5](operators/image-hdf5.ru.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) · [Как записать цвет пикселя](reading/pixels.ru.md#reading-content)
- [Прочитать срез многомерного массива из netCDF](operators/document-netcdf.ru.md) — [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example), [PnetCDF](../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) · [Как найти нужный слой](reading/scientific-arrays.ru.md#reading-content)
- [Пересчитать время и координаты для места наблюдения](operators/astro.ru.md) — [ERFA](../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#example) · [Одно мгновение на разных шкалах времени](reading/astronomy.ru.md#reading-content)
- [Рассчитать положение спутника на орбите](operators/orbit.ru.md) — [SGP4](../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#example) · [Как модель описывает движение спутника](reading/astronomy.ru.md#reading-content)

</details>

<details>
<summary>Изображения, графика, звук и видео</summary>

- [Прочитать, нарисовать или сохранить изображение](operators/image.ru.md) — [cute_png](../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example), [gifdec](../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#example), [jo_gif](../docs/core_catalog/bindings/help/media_jo_gif.ru.md#example), [LibNSBMP](../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#example), [LibNSGIF](../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#example), [libspng](../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example), [libwebp](../docs/core_catalog/bindings/help/media_libwebp.ru.md#example), [LodePNG](../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example), [msf_gif](../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#example), [NanoJPEG](../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example), [Olive.c](../docs/core_catalog/bindings/help/graphics_olive.ru.md#example), [QOI](../docs/core_catalog/bindings/help/graphics_qoi.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example), [TJpgDec](../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#example), [tPNG](../docs/core_catalog/bindings/help/graphics_tpng.ru.md#example) · [Сколько места занимает картинка](reading/pixels.ru.md#reading-content)
- [Создать QR-код и прочитать его с фотографии](operators/image-code.ru.md) — [QR Code Generator](../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#example), [quirc](../docs/core_catalog/bindings/help/extras_quirc.ru.md#example) · [Как выровнять повёрнутый код](reading/barcodes.ru.md#reading-content)
- [Прочитать метку Data Matrix](operators/image-barcode.ru.md) — [libdmtx](../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#example) · [Как клетки превращаются в сообщение](reading/barcodes.ru.md#reading-content)
- [Получить кадр с камеры](operators/image-capture.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Сколько длится кадр](reading/video-frames.ru.md#reading-content)
- [Разобрать контуры векторного рисунка SVG](operators/image-svg.ru.md) — [LibSVGTiny](../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#example) · [Какая часть пикселя закрашена](reading/raster-vector.ru.md#reading-content)
- [Открыть многостраничный файл TIFF](operators/image-tiff.ru.md) — [LibTIFF](../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#example) · [Сжатие с потерями и без](reading/compression.ru.md#reading-content)
- [Загрузить спрайты и собрать их для отрисовки](operators/image-sprite.ru.md) — [cute_aseprite](../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#example), [cute_spritebatch](../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#example) · [Зачем нужен атлас текстур](reading/sprites.ru.md#reading-content)
- [Прочитать трёхмерную сцену glTF или модель OBJ](operators/image-scene.ru.md) — [cgltf](../docs/core_catalog/bindings/help/documents_cgltf.ru.md#example), [fast_obj](../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#example) · [Как описать положение объекта](reading/vectors-transforms.ru.md#reading-content)
- [Передать команды рисования графическому процессору](operators/image-gpu.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [Sokol](../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) · [Путь треугольника на экран](reading/graphics-pipeline.ru.md#reading-content)
- [Прочитать запись, синтезировать звук или включить воспроизведение](operators/audio.ru.md) — [cute_sound](../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example), [dr_flac](../docs/core_catalog/bindings/help/media_dr_flac.ru.md#example), [dr_mp3](../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#example), [dr_wav](../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example), [jo_mp1](../docs/core_catalog/bindings/help/media_jo_mp1.ru.md#example), [miniaudio](../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example), [minimp3](../docs/core_catalog/bindings/help/media_minimp3.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TinySoundFont](../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#example) · [Кодеки и контейнеры](reading/audio-formats.ru.md#reading-content)
- [Отфильтровать сигнал или изменить частоту дискретизации](operators/audio-dsp.ru.md) — [liquid-dsp](../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) · [Откуда берутся новые отсчёты](reading/filters.ru.md#reading-content)
- [Передать данные через динамик и микрофон](operators/audio-modem.ru.md) — [Quiet](../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#example) · [Как приёмник находит ритм](reading/modems.ru.md#reading-content)
- [Прочитать видеопоток или записать последовательность кадров](operators/video.ru.md) — [h264bsd](../docs/core_catalog/bindings/help/media_h264bsd.ru.md#example), [jo_mpeg](../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#example), [minih264](../docs/core_catalog/bindings/help/media_minih264.ru.md#example), [nestegg](../docs/core_catalog/bindings/help/media_nestegg.ru.md#example), [pl_mpeg](../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#example) · [Когда пора менять кадр](reading/video-frames.ru.md#reading-content)

</details>

<details>
<summary>Окна, устройства, память и инструменты программиста</summary>

- [Создать панель управления или открыть диалог выбора файла](operators/ui.ru.md) — [microui](../docs/core_catalog/bindings/help/graphics_microui.ru.md#example), [Nuklear](../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [tinyfiledialogs](../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#example) · [Как показать, что команда принята](reading/gui.ru.md#reading-content)
- [Создать окно и изменить его размер](operators/ui-window.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как поделить окно между панелями](reading/gui.ru.md#reading-content)
- [Показать экран терминала или отредактировать команду](operators/ui-terminal.ru.md) — [Isocline](../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#example), [libvterm](../docs/core_catalog/bindings/help/systems_libvterm.ru.md#example) · [Что помнит экран](reading/terminal.ru.md#reading-content)
- [Прочитать поток данных или записать его в память](operators/io.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Что происходит при записи](reading/files-paths.ru.md#reading-content)
- [Прочитать сообщение от устройства HID](operators/io-device.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Устройства ввода и события](reading/gui.ru.md#reading-content)
- [Обработать нажатие клавиши или движение мыши](operators/io-input.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как событие находит обработчик](reading/events-async.ru.md#reading-content)
- [Узнать параметры операционной системы](operators/os.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Перенос программы на другую систему](reading/portable-c.ru.md#reading-content)
- [Измерить время выполнения программы](operators/os-time.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как ограничить время ожидания](reading/events-async.ru.md#reading-content)
- [Запустить поток и согласовать доступ к общим данным](operators/os-thread.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [cute_sync](../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TinyCThread](../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#example) · [Как теряется одно прибавление](reading/threads-locks.ru.md#reading-content)
- [Выделить память и вернуть её после работы](operators/os-memory.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TLSF](../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#example) · [Почему свободного места не хватает](reading/memory.ru.md#reading-content)
- [Выбрать контейнер для последовательности данных](operators/seq.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [klib](../docs/core_catalog/bindings/help/base_klib.ru.md#example), [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example), [STC](../docs/core_catalog/bindings/help/base_stc.ru.md#example) · [Массив, список или очередь](reading/arrays-lists.ru.md#reading-content)
- [Собрать машинный код во время работы программы](operators/code-jit.ru.md) — [SLJIT](../docs/core_catalog/bindings/help/base_sljit.ru.md#example) · [Когда окупается компиляция](reading/jit-executables.ru.md#reading-content)
- [Сравнить результат с ожидаемым значением](operators/code-test.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Почему совпадение начала строк обманчиво](reading/portable-c.ru.md#reading-content)

</details>

<a id="python"></a>
## LMX и Python

### Вызов LMX из Python

Пакет `lmx` загружает ту же динамическую библиотеку, что и приложение на C. Числовое поле с одним значением доступно как обычное число Python.

```python
import lmx

with lmx.Context() as c:
    with c.read("count: 0\n") as doc:
        doc["count"] += 1
        print(doc.dumps())
```

Результат — `count: 1`. В [примере с ctypes](c-api/example.py) показан прямой вызов функций библиотеки из Python с передачей адресов и размеров буферов.

### Вызов Python из C и LMX

1. Для установки интерпретатора выберите версию в загрузчике и передайте подтверждённый план в `python.install` (`installPython`). При использовании внешнего интерпретатора пропустите этот шаг.
2. Откройте сессию через `python.open` (`openPython`). Сессия хранит доступные имена и ссылки на объекты Python.
3. Встроенная функция `py.abs(-7)` возвращает `7`. После импорта `math` вызов `py.math.factorial(6)` даёт `720`. Функции приложения доступны по тому же правилу, например `py.score(21)`.
4. Скопируйте результаты, освободите ссылки и закройте сессию через `python.close` (`closePython`).

Пример вызова `abs` из C в открытой сессии `session`.

```c
fn = lmx_bind(session, "py.abs");
if (!fn) goto error;
arg = lmx_long(c, -7);
if (!arg) goto error;
obj = lmx_invoke(fn, 1, &arg, NULL);
if (!obj) goto error;
seven = lmx_do(c, "python.value", obj, NULL);
if (!seven) goto error;
```

`obj` удерживает объект Python. Операция `python.value` копирует результат в число LMX, доступное через `seven` и после закрытия сессии.

[Разрешение имён py.*](read.html?doc=semantics&lang=ru#python-gateway) · [Сессии Python](https://github.com/michael0xf/LMX/blob/main/include_languages/python/API.md) · [Язык LMX](read.html?doc=language&lang=ru)
