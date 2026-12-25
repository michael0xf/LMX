<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Документы проекта LMX](../read.html?doc=html/index.ru.md&lang=ru)

<a id="reading-content"></a>

# Занимательное чтение

Начните с вопроса, который вам интересен: как программа хранит данные, разговаривает по сети или превращает числа в изображение. Выдержки из источников, пояснения, рисунки и короткие примеры LMX ведут от знакомой ситуации к её устройству. Связанные темы можно читать в любом порядке: новое понятие раскрывается на той странице, где оно понадобилось. Взаимные ссылки помогают продолжить мысль в соседней области. Сюда же ведёт полная справка — к тем же объяснениям из конкретных функций.

<a id="reading-systems"></a>

## Программа, память и исполнение

![Array: у каждого элемента есть номер](images/index-systems.ru.svg)

<a id="reading-systems-runtime"></a>

### Основа программы

- [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)
- [Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)
- [Как JIT превращает промежуточные операции в machine code](../read.html?doc=html/reading/jit-executables.ru.md&lang=ru)

<a id="reading-systems-collections"></a>

### Коллекции и поиск

- [Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)
- [Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

<a id="reading-systems-execution"></a>

### Параллельное исполнение

- [Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)
- [Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

<a id="reading-text"></a>

## Текст, документы и форматы

![Границы полей в binary message](images/index-text.ru.svg)

<a id="reading-text-characters"></a>

### Символы и языки

- [Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)
- [Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="reading-text-structured"></a>

### Структурированные документы

- [Как JSON описывает вложенные objects и arrays](../read.html?doc=html/reading/json.ru.md&lang=ru)
- [Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)
- [Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru)
- [Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)
- [Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

<a id="reading-text-publishing"></a>

### Документы для человека

- [Как Markdown помогает писать связные документы](../read.html?doc=html/reading/markdown.ru.md&lang=ru)
- [Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)
- [Как spreadsheet хранит cells, formulas и их dependencies](../read.html?doc=html/reading/spreadsheets.ru.md&lang=ru)

<a id="reading-data"></a>

## Хранение, упаковка и поиск

![Чтение dataset отдельными chunks](images/index-data.ru.svg)

<a id="reading-data-packing"></a>

### Сжатие и целостность

- [Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)
- [Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru)
- [Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

<a id="reading-data-databases"></a>

### Базы данных

- [Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru)
- [Как key–value store находит и обновляет записи по key](../read.html?doc=html/reading/key-value.ru.md&lang=ru)
- [Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)
- [Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

<a id="reading-data-filesystem"></a>

### Файлы и носители

- [Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

<a id="reading-networks"></a>

## Сети и защищённая связь

![Одинаковые данные дают одинаковый digest](images/index-networks.ru.svg)

<a id="reading-networks-transport"></a>

### Сетевой обмен

- [Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)
- [Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)
- [Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

<a id="reading-networks-protocols"></a>

### Прикладные протоколы

- [Как HTTP clients и servers обмениваются requests и responses](../read.html?doc=html/reading/http.ru.md&lang=ru)
- [Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)
- [Как MQTT связывает publishers и subscribers через topics](../read.html?doc=html/reading/mqtt.ru.md&lang=ru)
- [Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

<a id="reading-networks-security"></a>

### Криптографические механизмы

- [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)
- [Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru)
- [Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru)
- [Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

<a id="reading-graphics"></a>

## Изображения, интерфейсы и игры

![Изображение складывается из pixels](images/index-graphics.ru.svg)

<a id="reading-graphics-pictures"></a>

### Пиксели и формы

- [Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)
- [Как frames, codec и timestamps создают движущееся изображение](../read.html?doc=html/reading/video-frames.ru.md&lang=ru)
- [Как rasterization превращает линии и фигуры в pixels](../read.html?doc=html/reading/raster-vector.ru.md&lang=ru)
- [Как QR code и Data Matrix записывают сообщение в клетках](../read.html?doc=html/reading/barcodes.ru.md&lang=ru)

<a id="reading-graphics-worlds"></a>

### Геометрия и игровые миры

- [Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)
- [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)
- [Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru)
- [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru)
- [Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru)

<a id="reading-graphics-interaction"></a>

### Диалог с пользователем

- [Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)
- [Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)
- [Как terminal и command-line interface ведут диалог с программой](../read.html?doc=html/reading/terminal.ru.md&lang=ru)

<a id="reading-signals"></a>

## Звук, сигналы и передача

![Волна и её samples](images/index-signals.ru.svg)

<a id="reading-signals-audio"></a>

### Цифровой звук

- [Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)
- [Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)
- [Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

<a id="reading-signals-processing"></a>

### Обработка сигналов

- [Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)
- [Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="reading-signals-channels"></a>

### Каналы связи

- [Как modem и error-correcting codes передают сообщение через шумный канал](../read.html?doc=html/reading/modems.ru.md&lang=ru)

<a id="reading-math"></a>

## Числа и вычислительные методы

![Части большого числа](images/index-math.ru.svg)

<a id="reading-math-representation"></a>

### Представление чисел

- [Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)
- [Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="reading-math-functions"></a>

### Функции и геометрия чисел

- [Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)
- [Зачем нужны special functions и где они возникают](../read.html?doc=html/reading/special-functions.ru.md&lang=ru)
- [Как control points задают форму spline](../read.html?doc=html/reading/splines.ru.md&lang=ru)

<a id="reading-math-algorithms"></a>

### Численные алгоритмы

- [Как numerical integration вычисляет накопленную величину по точкам](../read.html?doc=html/reading/integration.ru.md&lang=ru)
- [Как optimization подбирает параметры и уменьшает ошибку](../read.html?doc=html/reading/optimization.ru.md&lang=ru)
- [Как ODE solver вычисляет изменение состояния системы](../read.html?doc=html/reading/differential-equations.ru.md&lang=ru)
- [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru)

<a id="reading-science"></a>

## Измерения, пространство и обучение

![Путь по поверхности планеты](images/index-science.ru.svg)

<a id="reading-science-earth"></a>

### Карты и координаты

- [Как geodesics определяют расстояния и направления на Земле](../read.html?doc=html/reading/geodesy.ru.md&lang=ru)
- [Как spatial grids и R-trees находят близкие объекты](../read.html?doc=html/reading/spatial-index.ru.md&lang=ru)
- [Как GIS связывает geometry объектов с attributes](../read.html?doc=html/reading/geodata.ru.md&lang=ru)

<a id="reading-science-measurements"></a>

### Наблюдение и управление

- [Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)
- [Как sensor fusion объединяет измерения в оценку состояния](../read.html?doc=html/reading/sensor-fusion.ru.md&lang=ru)
- [Как feedback и PID controller приближают систему к цели](../read.html?doc=html/reading/feedback-control.ru.md&lang=ru)

<a id="reading-science-learning"></a>

### Машинное обучение

- [Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)
- [Как embeddings и vector search находят похожие слова и объекты](../read.html?doc=html/reading/embeddings.ru.md&lang=ru)

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Документы проекта LMX](../read.html?doc=html/index.ru.md&lang=ru)

**К разделам полной справки:** [Операторы и полная справка](../read.html?doc=html/operators.ru.md&lang=ru#reading-index-link)

<a id="reading-sources"></a>

Источники, переводы и права

Персонажи, планеты и маленькие детали на рисунках — из коллекций Kenney:

- [Monster Builder Pack](https://kenney-assets.itch.io/monster-builder-pack) — добрые инопланетные существа из оригинальных деталей.
- [Jumper Pack](https://opengameart.org/content/jumper-pack) — маленькие летающие гости и другие фантастические персонажи.
- [Planets](https://kenney-assets.itch.io/planets) — планеты и детали для новых маленьких миров.
- [Splat Pack](https://kenney-assets.itch.io/splat-pack) — мягкие цветные пятна и фантастические формы.

Другие бесплатные коллекции, сохранённые для следующих иллюстраций:

- [Foliage Pack](https://opengameart.org/content/foliage-pack-100x) — Kenney; деревья, кусты и времена года.
- [Simple Fruits](https://opengameart.org/content/simple-fruits) — Bluerobin2; простые цветные фрукты.
- [Boardgame Pack](https://opengameart.org/content/boardgame-pack) — Kenney; кости, фишки и карты.
- [Isometric City](https://opengameart.org/content/isometric-city) — Kenney; город, дороги, деревья и остановки.
- [Open Peeps](https://www.openpeeps.com/) — Pablo Stanley; люди: лица, позы и одежда.
- [Open Doodles](https://www.opendoodles.com/) — Pablo Stanley; люди, чтение и повседневные занятия.

Все перечисленные коллекции опубликованы по [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Изображения уменьшены; существа и дополнительные миры собраны из исходных деталей, пятна перекрашены.

Шрифты: [Nunito Black (weight 1000)](https://github.com/google/fonts/tree/main/ofl/nunito) — [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/); [DejaVu Sans (symbol subset)](https://dejavu-fonts.github.io/) — [Bitstream Vera / DejaVu](https://dejavu-fonts.github.io/License.html). Эти лицензии относятся к самим шрифтам; рисунки содержат необходимые наборы символов.


текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
