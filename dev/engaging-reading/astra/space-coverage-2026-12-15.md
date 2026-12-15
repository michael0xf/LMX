# Покрытие «Занимательного чтения» — 2026-12-15

На этом срезе **71 двуязычная тема** принимает ссылки от **286 source concepts** и **181 library component**. Source concept здесь — ключ исходной темы в маршрутизации; component — библиотечная часть каталога. Числа пересчитаны по `source_topic_to_leaf` и `component_to_leaf`, а затем сверены с `wiki_keys` и `libraries` всех leaf pages. Пропущенных либо неизвестных целевых leaf нет. Источник подсчёта: [topics.json](../../../docs/core_catalog/reading/topics.json).

## Что расширено

Исходный срез для сравнения — `da5f5430bf97`; итоговые количества пересчитаны по сохранённым authored content files этого прохода.

| Состав authored content | До этого прохода | После прохода |
| --- | ---: | ---: |
| Темы | 70 | 71 |
| Объясняющие разделы | 210 | 355 |
| Содержательные схемы | 210 | 426 |
| LMX examples с контекстом и source links | 0 | 213 |
| Выбранные source passages | 140 | 212 |

Это количества двуязычных записей, а не сумма RU и EN страниц. Каждая тема теперь содержит **пять разделов, шесть схем и три LMX examples**. У прежних 70 тем добавлены по два объясняющих раздела, три схемы, три примера и одному source passage. Новая video-тема содержит пять разделов, шесть схем, три примера и две цитаты. Обе языковые версии используют одни и те же темы и примеры. Данные: [content_a.json](../../../docs/core_catalog/reading/content_a.json), [content_b.json](../../../docs/core_catalog/reading/content_b.json), [content_c.json](../../../docs/core_catalog/reading/content_c.json).

Расширение сосредоточено на механизмах, которые легче понять на небольшой проверяемой ситуации: lifetime и ownership, sizes и units, порядок действий, границы результата операции. Например, JSON lookup сохраняет найденный item перед проверкой type; FFT показывает конкретный bin и scaling; video объясняет разные decode/display orders. Схемы рядом с examples изображают соответствующую ситуацию. Миниатюры на reading index — уменьшенные копии настоящих схем из этих же страниц.

## Отдельная video-тема

[Video frames и время](../../../html/reading/video-frames.ru.md) выделена из `audio-formats`. В неё перенесены **три** source concepts: `advanced_video_coding`, `mpeg_1`, `webm`; и **пять** components: `media:h264bsd`, `media:jo_mpeg`, `media:minih264`, `media:nestegg`, `media:pl_mpeg`. Поэтому общее число concepts и components не увеличилось: изменилось место входа в объяснение. В audio-formats остались sound formats, decoded samples и PCM representation.

Новая глава последовательно связывает frame rate и timestamps, reference frames и порядок decoding, YCbCr и chroma subsampling, container и codec, seek и lifetime buffers. Её три LMX-фрагмента используют `pl_mpeg` и `nestegg`. Для `h264bsd`, `minih264` и `jo_mpeg` в этой главе сделаны маршруты и source links; отдельных демонстраций их полного encoding/decoding здесь пока нет. Проверки и точные источники: [space-content-c-evidence.json](space-content-c-evidence.json).

## Опись 71 темы

В столбцах указаны **назначенные в routing concepts и components**. Component имеет одну основную leaf для fallback-маршрута, но его операции могут использоваться в нескольких темах. Поэтому `0` в столбце components не означает отсутствие LMX examples: например, libsodium используется также в public-key, authentication, randomness и Base64, хотя его основной component route ведёт в encryption. Ссылки ниже ведут на те же RU pages, на которые ссылается полная справка.

| Тема | Concepts | Components | Основные добавленные аспекты |
| --- | ---: | ---: | --- |
| [Memory и lifetime](../../../html/reading/memory.ru.md) | 1 | 1 | Owner allocator; различие capacity и length; выделение и освобождение. |
| [Переносимый C interface](../../../html/reading/portable-c.ru.md) | 5 | 6 | NUL и размер строки; перекрывающийся memmove; границы переносимости. |
| [JIT и executable code](../../../html/reading/jit-executables.ru.md) | 2 | 2 | Статус генератора; размер generated code; отдельный lifetime code buffer. |
| [Arrays, lists и индексы](../../../html/reading/arrays-lists.ru.md) | 9 | 3 | Несколько представлений последовательности; suffix array и исходные позиции совпадений. |
| [Maps и hashes](../../../html/reading/maps-hashes.ru.md) | 3 | 1 | Collision и проверка equality; incremental hash одного сообщения. |
| [Threads и synchronization](../../../html/reading/threads-locks.ru.md) | 7 | 1 | Граница atomic operation; старое возвращаемое значение; semaphore и permits. |
| [Events и async](../../../html/reading/events-async.ru.md) | 2 | 2 | Обслуживание event loop; callback; стадии закрытия stream. |
| [Unicode и текст](../../../html/reading/unicode-text.ru.md) | 7 | 4 | Bytes, code points и graphemes; границы операций со строкой. |
| [Regex и parsing](../../../html/reading/patterns-parsing.ru.md) | 3 | 2 | Search и полное совпадение; возможности engine; lifetime compiled pattern. |
| [JSON](../../../html/reading/json.ru.md) | 1 | 3 | Отсутствие поля, null и значение; type check; ownership дерева. |
| [Binary messages](../../../html/reading/binary-messages.ru.md) | 5 | 5 | Schema и type markers; array header и обещанное число значений. |
| [Configuration](../../../html/reading/configuration.ru.md) | 3 | 3 | Различия INI, TOML, YAML; typed values и условия применения default. |
| [XML](../../../html/reading/xml.ru.md) | 10 | 4 | XPath и ссылки на элементы; schema rules; canonical bytes. |
| [HTML и DOM](../../../html/reading/html-dom.ru.md) | 4 | 4 | Построение дерева по HTML rules; граница между parser и browser. |
| [Markdown](../../../html/reading/markdown.ru.md) | 1 | 1 | Роль context; code span; callbacks для структуры без промежуточного HTML. |
| [PDF и печать](../../../html/reading/pdf-print.ru.md) | 1 | 2 | Page coordinates в points; размещение текста и линий; проверка читаемости. |
| [Spreadsheets](../../../html/reading/spreadsheets.ru.md) | 2 | 2 | Пустые cells и позиции columns; typed reads; границы вычисления formulas. |
| [Compression](../../../html/reading/compression.ru.md) | 9 | 6 | Dictionary и entropy coding; размеры LZ4 block; различие stream и container. |
| [Archives](../../../html/reading/archives.ru.md) | 2 | 3 | Последовательный tar и ZIP index; payload, padding и завершение archive. |
| [Checksums](../../../html/reading/checksums.ru.md) | 2 | 0 | Incremental вычисление; объединение CRC с длиной второй части. |
| [Files и paths](../../../html/reading/files-paths.ru.md) | 6 | 5 | Lexical normalization; выбранный path style; связь с filesystem. |
| [SQL](../../../html/reading/sql.ru.md) | 9 | 2 | Prepare, bind и step; transaction, WAL и восстановление. |
| [Key-value databases](../../../html/reading/key-value.ru.md) | 2 | 2 | Схема keys; binary arguments; pipeline и отдельные replies. |
| [Document databases](../../../html/reading/document-database.ru.md) | 4 | 1 | Постепенное чтение cursor; borrowed document; aggregation stages. |
| [Scientific arrays](../../../html/reading/scientific-arrays.ru.md) | 7 | 4 | Shape и порядок dimensions; выбор slice; units и missing-value metadata. |
| [Sockets и messages](../../../html/reading/sockets.ru.md) | 5 | 3 | Границы messages; очередь отправки; передача ownership packet. |
| [Names и addresses](../../../html/reading/names-addresses.ru.md) | 3 | 2 | URI до DNS; literal address; немедленный или отложенный callback. |
| [HTTP](../../../html/reading/http.ru.md) | 2 | 2 | Transfer status, HTTP status и содержимое; повтор requests; callback lifetime. |
| [SSH и SFTP](../../../html/reading/ssh-files.ru.md) | 5 | 1 | Проверка peer identity; частичный read/write; EAGAIN и завершение close. |
| [MQTT](../../../html/reading/mqtt.ru.md) | 1 | 1 | Topic, retained value и session; packet ID; publish и acknowledgement. |
| [Fieldbus](../../../html/reading/fieldbus.ru.md) | 3 | 2 | Bus, message type и register map; units и смысл raw values. |
| [Encryption и AEAD](../../../html/reading/encryption.ru.md) | 5 | 3 | Associated data; nonce и tag; размеры buffers выбранной construction. |
| [Public-key operations](../../../html/reading/public-key.ru.md) | 5 | 0 | Signature и доверие к identity; разные contracts signing и key agreement. |
| [Hashes и authentication](../../../html/reading/hash-authentication.ru.md) | 5 | 0 | Fingerprint и MAC; shared-secret verification; keyed BLAKE2b. |
| [Keys и randomness](../../../html/reading/keys-randomness.ru.md) | 4 | 0 | Uniform range; HKDF и password KDF; управление lifetime key copies. |
| [Base64](../../../html/reading/base64.ru.md) | 1 | 0 | Capacity с NUL; alphabet; число decoded bytes и граница consumed input. |
| [Pixels](../../../html/reading/pixels.ru.md) | 11 | 14 | Alpha и сохранённые RGB; grayscale conversion; stride строки. |
| [Video frames и время](../../../html/reading/video-frames.ru.md) | 3 | 5 | Frame time; reference frames и decode order; YCbCr; container; seek. |
| [Raster и vector](../../../html/reading/raster-vector.ru.md) | 3 | 2 | SVG geometry и pixel grid; проверяемый clipping прямоугольника. |
| [Graphics pipeline](../../../html/reading/graphics-pipeline.ru.md) | 4 | 1 | Vertices и indices; world transform; видимость fragments. |
| [Vectors и transforms](../../../html/reading/vectors-transforms.ru.md) | 11 | 5 | Нормализация direction; площадь через cross product; quaternion rotation. |
| [Collisions](../../../html/reading/collisions.ru.md) | 2 | 3 | Глубина пересечения; ближайшая точка; triangulation как отдельная операция. |
| [Sprites и atlas](../../../html/reading/sprites.ru.md) | 1 | 2 | Повторное использование texture; packing; frame duration. |
| [Tile maps](../../../html/reading/tilemaps.ru.md) | 2 | 1 | GID и layer data; связь с tileset; viewport clipping. |
| [GUI и input](../../../html/reading/gui.ru.md) | 10 | 4 | Text input и key state; UTF-8 editing; mouse, touch и controller. |
| [Fonts и metrics](../../../html/reading/fonts.ru.md) | 2 | 0 | Advance, bearing, ascent и descent; scale из font units в pixels. |
| [Terminal](../../../html/reading/terminal.ru.md) | 2 | 2 | Carriage return; положение cursor; UTF-8 offsets и экранные columns. |
| [Barcodes](../../../html/reading/barcodes.ru.md) | 2 | 3 | Modules и pixels; capacity и error correction; mutable encoding buffers. |
| [Digital audio](../../../html/reading/digital-audio.ru.md) | 4 | 2 | Sample и multichannel frame; looping buffer; PCM quantization. |
| [Audio formats](../../../html/reading/audio-formats.ru.md) | 5 | 5 | Сравнение decoded samples; lossless round-trip; формат PCM результата. |
| [Music synthesis](../../../html/reading/music-synthesis.ru.md) | 2 | 1 | MIDI events и инструмент; note-off и затухание; длительность render. |
| [Fourier и wavelets](../../../html/reading/fourier.ru.md) | 4 | 4 | Проверяемые FFT bins и scaling; window и wavelet. |
| [Filters](../../../html/reading/filters.ru.md) | 5 | 0 | Взвешенная сумма; convolution; различие уровня и sampling rate. |
| [Modems](../../../html/reading/modems.ru.md) | 3 | 2 | Сообщение через PCM buffer; отдельные стадии; Reed–Solomon parity. |
| [Floating-point](../../../html/reading/floating-point.ru.md) | 8 | 6 | Ties-to-even и exception flags; binary, decimal и fixed-point grids. |
| [Big integers](../../../html/reading/big-integers.ru.md) | 7 | 4 | Представление 2¹⁰⁰; точные fractions; делимость и lifetime. |
| [Elementary functions](../../../html/reading/elementary-functions.ru.md) | 6 | 0 | log1p/expm1 для малых изменений; polynomials; units и область определения. |
| [Special functions](../../../html/reading/special-functions.ru.md) | 1 | 1 | Gamma и factorial; normal CDF и quantile; Bessel zero. |
| [Splines](../../../html/reading/splines.ru.md) | 1 | 1 | Degree-one spline; borrowed evaluation result; parameter и длина пути. |
| [Integration](../../../html/reading/integration.ru.md) | 3 | 3 | Проверка weights; многомерная и бесконечная область; status и error estimate. |
| [Optimization](../../../html/reading/optimization.ru.md) | 3 | 3 | Parameters и residuals; gradient; локальное улучшение и проверка результата. |
| [Differential equations](../../../html/reading/differential-equations.ru.md) | 2 | 1 | Проверка decay аналитическим решением; tolerance и изменение времени. |
| [Random sampling](../../../html/reading/random-sampling.ru.md) | 8 | 3 | Повторяемый seed; bounded random; различие Uniform, Sobol и noise. |
| [Geodesy](../../../html/reading/geodesy.ru.md) | 2 | 2 | Прямая и обратная задачи на ellipsoid; NMEA и decimal degrees. |
| [Spatial indexes](../../../html/reading/spatial-index.ru.md) | 2 | 2 | Bounds и точная geometry; поиск rectangles; логический H3 parent. |
| [Geodata](../../../html/reading/geodata.ru.md) | 2 | 1 | Attribute table; связь данных и geometry; проверка CRS до измерений. |
| [Astronomy](../../../html/reading/astronomy.ru.md) | 3 | 2 | Двухчастная Julian date; календарное преобразование; epoch orbit model. |
| [Sensor fusion](../../../html/reading/sensor-fusion.ru.md) | 3 | 2 | Scalar Kalman update; uncertainty; согласование orientation и координат. |
| [Feedback control](../../../html/reading/feedback-control.ru.md) | 1 | 1 | Saturation; error и output; state controller и время. |
| [Neural networks](../../../html/reading/neural-networks.ru.md) | 10 | 8 | Проверяемый forward pass и learning step; значение архитектуры. |
| [Embeddings](../../../html/reading/embeddings.ru.md) | 2 | 2 | Mean pooling и normalization; выбранная distance; vector query. |
| **Итого: 71 тема** | **286** | **181** | |

## Границы покрытия

Routing проверен для каждого входного concept и component. Это обеспечивает путь из справки к объяснению, но **не доказывает исчерпывающее изложение каждого concept или всех API каждой библиотеки**. Для одной темы выбраны три коротких примера; часть исходных программ осмысленно повторяется в соседних темах, поэтому 213 examples не означают 213 разных программ или libraries.

Обзор сохраняет следующие границы глубины:

- XML schemas, XPath, DOM/CSS, database aggregation и транзакции представлены через их назначение и границы; отдельного полного курса каждого стандарта нет.
- Network examples показывают состояния, результаты и ownership отдельных операций. Они не образуют готовые клиенты с полным reconnect, retry и cancellation protocol.
- Cryptography раскрывает contracts выбранных primitives, trust, nonce и buffer sizes. Проверка examples не заменяет отдельный анализ законченного прикладного protocol.
- Math и science используют небольшие численные ситуации, units и проверки результата. Общие доказательства convergence, все особые случаи solver и полные модели измерительного эксперимента в этот проход не входят.
- Graphics, audio и video объясняют отдельные преобразования и зависимости. Полные render engines, media players и матрица всех поддерживаемых codec profiles остаются за пределами этих страниц.

LMX fragments снабжены контекстом: подготовленными handles, buffers, callback и другими inputs. Независимое чтение охватило все 213 fragments и 394 ссылки на фактические binding declarations; найденные data-flow, lifetime и precondition замечания исправлены. Это **source/API review**, отдельно от синтаксического прохода; native compiler и native runtime этим review не запускались. Результаты: [space-snippet-semantic-review.json](space-snippet-semantic-review.json), [evidence A](space-content-a-evidence.json), [evidence B](space-content-b-evidence.json).

Такой объём позволяет прочитать связное введение в каждую из 71 темы и перейти к её исходникам и полной справке. Следующее углубление разумно выбирать по отдельным mechanisms или libraries, сохраняя явное различие между покрытым маршрутом, объяснённым механизмом и проверенным исполнением.
