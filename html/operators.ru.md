# Операторы языка

[LMX Commander](read.html?doc=commander&lang=ru) — двухпанельный файловый менеджер, который сам является документом LMX.

<a id="reading-index-link"></a>

[Занимательное чтение](read.html?doc=html/reading/index.ru.md&lang=ru) — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.

[Документы проекта LMX](introduction.html?lang=ru)

Выберите действие, затем откройте нужную группу. Имя над таблицей показывает путь к методам группы. Если операция обращается к внешней библиотеке, рядом с ней есть ссылка на [пример вызова](#adapter-examples).

- **[Базовые операторы](operators/basic.ru.md)** — присваивание, объявления, управление выполнением и ссылки на специальные группы.
- **[Типы и реализации](operators/types.ru.md)** — нативные представления C99, библиотечные типы, преобразования и код реализации.
- **[Системные операторы](operators/sys.ru.md)** — типы, память, имена, компиляция и сериализация.

Базовые формы задают устройство программы. Остальные разделы сгруппированы по тому, с какими данными работает метод.

## Содержание

- [Структуры, вызовы и обработка данных](#theme-core)
- [Математика, числа и вычисления](#theme-math)
- [Форматы, базы данных и хранение](#theme-data)
- [Графика, звук и интерфейс](#theme-media)
- [Сети и криптография](#theme-network)
- [Система, устройства и инструменты](#theme-system)
- [Вызовы через adapters](#adapter-use)
- [Примеры adapters на LMX](#adapter-examples)

<a id="theme-core"></a>
## Структуры, вызовы и обработка данных

### [Вызовы и композиция методов](operators/call.ru.md)

`call` · Именованных операций: 36.

[Сигнатуры и вызов](operators/call.ru.md#base-call-forms)

### [Структуры и граф](operators/graph.ru.md)

`graph` · Именованных операций: 26.

[Базовые операции с графом](operators/graph.ru.md#base-graph-operations) · [`type`, `type@`, `choose`](operators/graph.ru.md#base-graph-composition)

### [Необязательные значения](operators/maybe.ru.md)

`maybe` · Именованных операций: 10.

### [Сообщения](operators/message.ru.md)

`message` · Именованных операций: 1.

[Обмен сообщениями и владение](operators/message.ru.md#base-message-operations)

### [Текстовые шаблоны](operators/pattern.ru.md)

`pattern` · Именованных операций: 41.

[Выбор ветви по Pattern](operators/pattern.ru.md#base-match)

### [Результаты и отказы](operators/result.ru.md)

`result` · Именованных операций: 8.

[Именованные отказы и обработчики](operators/result.ru.md#base-failures)

### [Последовательности](operators/seq.ru.md)

`seq` · Именованных операций: 541.

[Индексирование, срезы и broadcasting](operators/seq.ru.md#base-array-access)

| Раздел | Операций |
| --- | ---: |
| [Строковые последовательности](operators/seq--strings.ru.md) | 110 |
| [Буферы и потоковые блоки](operators/seq--buffers.ru.md) | 55 |
| [Размеры, память и операции контейнеров](operators/seq--utilities.ru.md) | 94 |

### [Текст](operators/text.ru.md)

`text` · Именованных операций: 294.

### [Регулярные выражения](operators/text-regex.ru.md)

`text.regex` · Именованных операций: 241.

### [Поиск в тексте](operators/text-search.ru.md)

`text.search` · Именованных операций: 18.

### [Текст Unicode](operators/text-unicode.ru.md)

`text.unicode` · Именованных операций: 125.

<a id="theme-math"></a>
## Математика, числа и вычисления

### [Астрономические вычисления](operators/astro.ru.md)

`astro` · Именованных операций: 254.

### [Геометрия и координаты](operators/geo.ru.md)

`geo` · Именованных операций: 212.

### [Пересечения и столкновения](operators/geo-collision.ru.md)

`geo.collision` · Именованных операций: 119.

### [Разбиение геометрических фигур](operators/geo-tessellation.ru.md)

`geo.tessellation` · Именованных операций: 11.

### [Математические операторы](operators/math.ru.md)

`math` · Именованных операций: 225.

[Базовые математические операторы](operators/math.ru.md#base-operators)

### [Фильтры](operators/math-filter.ru.md)

`math.filter` · Именованных операций: 31.

### [Аппроксимация](operators/math-fit.ru.md)

`math.fit` · Именованных операций: 26.

### [Численное интегрирование](operators/math-integrate.ru.md)

`math.integrate` · Именованных операций: 367.

### [Линейная алгебра](operators/math-linear.ru.md)

`math.linear` · Именованных операций: 2474.

| Раздел | Операций |
| --- | ---: |
| [Векторы — 1](operators/math-linear--vectors-01.ru.md) | 300 |
| [Векторы — 2](operators/math-linear--vectors-02.ru.md) | 300 |
| [Векторы — 3](operators/math-linear--vectors-03.ru.md) | 300 |
| [Векторы — 4](operators/math-linear--vectors-04.ru.md) | 207 |
| [Матрицы и системы уравнений — 1](operators/math-linear--matrices-01.ru.md) | 300 |
| [Матрицы и системы уравнений — 2](operators/math-linear--matrices-02.ru.md) | 54 |
| [Кватернионы](operators/math-linear--quaternions.ru.md) | 188 |
| [Перенос, поворот и масштаб](operators/math-linear--transforms.ru.md) | 172 |
| [Камеры и проекции — 1](operators/math-linear--projection-01.ru.md) | 300 |
| [Камеры и проекции — 2](operators/math-linear--projection-02.ru.md) | 122 |
| [Границы, пересечения и видимость](operators/math-linear--bounds.ru.md) | 103 |
| [Кривые и интерполяция](operators/math-linear--interpolation.ru.md) | 77 |

### [Дифференциальные уравнения](operators/math-ode.ru.md)

`math.ode` · Именованных операций: 7.

### [Оптимизация](operators/math-optimize.ru.md)

`math.optimize` · Именованных операций: 5.

### [Сплайны](operators/math-spline.ru.md)

`math.spline` · Именованных операций: 89.

### [Преобразования сигналов](operators/math-transform.ru.md)

`math.transform` · Именованных операций: 131.

### [Машинное обучение](operators/ml.ru.md)

`ml` · Именованных операций: 398.

### [Векторные представления](operators/ml-embedding.ru.md)

`ml.embedding` · Именованных операций: 2.

### [Вычисления нейронных сетей](operators/ml-nnabla.ru.md)

`ml.nnabla` · Именованных операций: 213.

### [Целые произвольной точности](operators/number-bigint.ru.md)

`number.bigint` · Именованных операций: 284.

### [Десятичная арифметика](operators/number-decimal.ru.md)

`number.decimal` · Именованных операций: 618.

| Раздел | Операций |
| --- | ---: |
| [Преобразование и форматирование](operators/number-decimal--conversion.ru.md) | 202 |
| [Сравнение и классификация чисел](operators/number-decimal--comparison.ru.md) | 127 |
| [Арифметика](operators/number-decimal--arithmetic.ru.md) | 114 |
| [Контексты, память и диагностика](operators/number-decimal--context.ru.md) | 64 |

### [Арифметика с фиксированной точкой](operators/number-fixed.ru.md)

`number.fixed` · Именованных операций: 48.

### [Числа с плавающей точкой](operators/number-float.ru.md)

`number.float` · Именованных операций: 232.

### [Вещественная арифметика](operators/number-real.ru.md)

`number.real` · Именованных операций: 206.

### [Орбиты](operators/orbit.ru.md)

`orbit` · Именованных операций: 14.

### [Случайные числа](operators/random.ru.md)

`random` · Именованных операций: 329.

### [Тензоры](operators/tensor.ru.md)

`tensor` · Именованных операций: 154.

<a id="theme-data"></a>
## Форматы, базы данных и хранение

### [Архивы и сжатие](operators/archive.ru.md)

`archive` · Именованных операций: 964.

| Раздел | Операций |
| --- | ---: |
| [Архивные записи и файлы](operators/archive--archives.ru.md) | 267 |
| [Распаковка](operators/archive--decompression.ru.md) | 139 |
| [Сжатие](operators/archive--compression.ru.md) | 165 |
| [Словари и параметры потока](operators/archive--dictionaries.ru.md) | 116 |
| [Контрольные суммы](operators/archive--checksums.ru.md) | 54 |
| [Буферы и служебные операции](operators/archive--support.ru.md) | 223 |

### [Хранилища данных](operators/db.ru.md)

`db` · Именованных операций: 45.

### [Документные базы данных](operators/db-document.ru.md)

`db.document` · Именованных операций: 936.

| Раздел | Операций |
| --- | ---: |
| [Клиенты, серверы и параметры соединения](operators/db-document--connection.ru.md) | 89 |
| [Коллекции, запросы и индексы](operators/db-document--collections.ru.md) | 73 |
| [Пакетные изменения](operators/db-document--bulk.ru.md) | 114 |
| [Сессии, транзакции и гарантии](operators/db-document--transactions.ru.md) | 99 |
| [Шифрование и управление ключами](operators/db-document--encryption.ru.md) | 103 |
| [Наблюдение и диагностика](operators/db-document--monitoring.ru.md) | 136 |
| [Протокол и сетевые потоки](operators/db-document--protocol.ru.md) | 115 |

### [Базы данных во flash-памяти](operators/db-flash.ru.md)

`db.flash` · Именованных операций: 32.

### [Работа с Redis](operators/db-redis.ru.md)

`db.redis` · Именованных операций: 305.

### [Базы данных SQL](operators/db-sql.ru.md)

`db.sql` · Именованных операций: 592.

| Раздел | Операций |
| --- | ---: |
| [Соединения и параметры](operators/db-sql--connection.ru.md) | 82 |
| [Результаты, строки и столбцы](operators/db-sql--results.ru.md) | 152 |
| [Транзакции и сохранение](operators/db-sql--transactions.ru.md) | 55 |
| [Диагностика и ресурсы](operators/db-sql--diagnostics.ru.md) | 178 |

### [Векторный поиск в SQL](operators/db-sql-vector.ru.md)

`db.sql\vector` · Именованных операций: 3.

### [Бинарные форматы данных](operators/document-binary.ru.md)

`document.binary` · Именованных операций: 1170.

| Раздел | Операций |
| --- | ---: |
| [Байтовые буферы](operators/document-binary--buffers.ru.md) | 51 |
| [Типы и значения](operators/document-binary--values.ru.md) | 214 |
| [Декодирование и чтение — 1](operators/document-binary--read-01.ru.md) | 302 |
| [Декодирование и чтение — 2](operators/document-binary--read-02.ru.md) | 113 |
| [Кодирование и запись — 1](operators/document-binary--write-01.ru.md) | 298 |
| [Кодирование и запись — 2](operators/document-binary--write-02.ru.md) | 145 |

### [Документы BSON](operators/document-bson.ru.md)

`document.bson` · Именованных операций: 322.

### [Конфигурационные форматы](operators/document-config.ru.md)

`document.config` · Именованных операций: 96.

### [Иерархические научные данные](operators/document-hdf5.ru.md)

`document.hdf5` · Именованных операций: 1016.

| Раздел | Операций |
| --- | ---: |
| [Файлы и драйверы](operators/document-hdf5--files.ru.md) | 197 |
| [Группы, ссылки и объекты](operators/document-hdf5--groups-links.ru.md) | 197 |
| [Типы данных](operators/document-hdf5--datatypes.ru.md) | 81 |
| [Наборы данных](operators/document-hdf5--datasets.ru.md) | 62 |
| [Параметры доступа и хранения](operators/document-hdf5--properties.ru.md) | 284 |

### [Данные JSON](operators/document-json.ru.md)

`document.json` · Именованных операций: 214.

### [Картографические данные](operators/document-map.ru.md)

`document.map` · Именованных операций: 9.

### [Разметка документов](operators/document-markup.ru.md)

`document.markup` · Именованных операций: 123.

### [Файлы матриц](operators/document-matrix.ru.md)

`document.matrix` · Именованных операций: 65.

### [Многомерные научные данные](operators/document-netcdf.ru.md)

`document.netcdf` · Именованных операций: 1407.

| Раздел | Операций |
| --- | ---: |
| [Открытие, создание и завершение](operators/document-netcdf--files.ru.md) | 58 |
| [Типы и составные значения](operators/document-netcdf--types.ru.md) | 58 |
| [Описание переменных](operators/document-netcdf--variables.ru.md) | 71 |
| [Атрибуты](operators/document-netcdf--attributes.ru.md) | 86 |
| [Чтение переменных — 1](operators/document-netcdf--read-01.ru.md) | 300 |
| [Чтение переменных — 2](operators/document-netcdf--read-02.ru.md) | 151 |
| [Запись переменных — 1](operators/document-netcdf--write-01.ru.md) | 300 |
| [Запись переменных — 2](operators/document-netcdf--write-02.ru.md) | 228 |
| [Параллельные операции и запросы](operators/document-netcdf--parallel.ru.md) | 53 |

### [Документы PDF](operators/document-pdf.ru.md)

`document.pdf` · Именованных операций: 247.

### [Схемы данных](operators/document-schema.ru.md)

`document.schema` · Именованных операций: 99.

### [Электронные таблицы](operators/document-sheet.ru.md)

`document.sheet` · Именованных операций: 67.

### [Табличные данные](operators/document-table.ru.md)

`document.table` · Именованных операций: 19.

### [Документы XML](operators/document-xml.ru.md)

`document.xml` · Именованных операций: 1073.

| Раздел | Операций |
| --- | ---: |
| [Разбор XML и SAX](operators/document-xml--parsing.ru.md) | 239 |
| [Потоковое чтение](operators/document-xml--read.ru.md) | 83 |
| [Узлы, атрибуты и дерево](operators/document-xml--tree.ru.md) | 171 |
| [Текст, кодировки и URI](operators/document-xml--strings.ru.md) | 72 |
| [DTD и проверка документа](operators/document-xml--validation.ru.md) | 134 |
| [Каталоги и внешние ресурсы](operators/document-xml--catalogs.ru.md) | 94 |
| [Потоковая запись и сериализация](operators/document-xml--write.ru.md) | 122 |
| [Память, ошибки и параметры](operators/document-xml--utilities.ru.md) | 75 |

### [Запросы XPath](operators/document-xpath.ru.md)

`document.xpath` · Именованных операций: 158.

### [Хеширование](operators/hash.ru.md)

`hash` · Именованных операций: 173.

<a id="theme-media"></a>
## Графика, звук и интерфейс

### [Звук](operators/audio.ru.md)

`audio` · Именованных операций: 1275.

| Раздел | Операций |
| --- | ---: |
| [Устройства и потоки](operators/audio--devices.ru.md) | 89 |
| [Звуковой движок и граф обработки](operators/audio--engine.ru.md) | 83 |
| [Файлы, контейнеры и позиционирование](operators/audio--files.ru.md) | 61 |
| [Чтение и декодирование](operators/audio--decoding.ru.md) | 143 |
| [Буферы и источники данных](operators/audio--buffers.ru.md) | 146 |
| [Форматы сэмплов и каналы](operators/audio--conversion.ru.md) | 91 |
| [Фильтры и эффекты](operators/audio--filters.ru.md) | 159 |
| [Синтез и музыкальные инструменты](operators/audio--synthesis.ru.md) | 78 |
| [Пространственный звук](operators/audio--spatial.ru.md) | 136 |
| [Воспроизведение и управление звуком](operators/audio--sound.ru.md) | 126 |
| [Память, синхронизация и диагностика](operators/audio--utilities.ru.md) | 66 |

### [Обработка сигналов](operators/audio-dsp.ru.md)

`audio.dsp` · Именованных операций: 2390.

| Раздел | Операций |
| --- | ---: |
| [Осцилляторы и генерация сигналов](operators/audio-dsp--oscillators.ru.md) | 145 |
| [Усиление и автоматическая регулировка](operators/audio-dsp--gain.ru.md) | 81 |
| [Фильтры — 1](operators/audio-dsp--filters-01.ru.md) | 300 |
| [Фильтры — 2](operators/audio-dsp--filters-02.ru.md) | 215 |
| [Изменение частоты дискретизации](operators/audio-dsp--resampling.ru.md) | 217 |
| [Спектральные преобразования](operators/audio-dsp--transforms.ru.md) | 154 |
| [Векторные и матричные вычисления](operators/audio-dsp--vector-math.ru.md) | 260 |
| [Числовые и специальные функции](operators/audio-dsp--numeric.ru.md) | 56 |
| [Модуляция и демодуляция](operators/audio-dsp--modulation.ru.md) | 178 |
| [Кадры и пакетная передача](operators/audio-dsp--framing.ru.md) | 194 |
| [Кодирование и контроль ошибок](operators/audio-dsp--coding.ru.md) | 62 |
| [Синхронизация и оценка канала](operators/audio-dsp--synchronization.ru.md) | 255 |
| [Буферы и задержки](operators/audio-dsp--buffers.ru.md) | 82 |
| [Поиск оптимума и генетические алгоритмы](operators/audio-dsp--optimization.ru.md) | 54 |

### [Передача данных через звук](operators/audio-modem.ru.md)

`audio.modem` · Именованных операций: 82.

### [Стили CSS](operators/document-css.ru.md)

`document.css` · Именованных операций: 162.

### [Дерево документа DOM](operators/document-dom.ru.md)

`document.dom` · Именованных операций: 790.

| Раздел | Операций |
| --- | ---: |
| [Документы и структура страницы](operators/document-dom--document.ru.md) | 122 |
| [Узлы и элементы](operators/document-dom--nodes.ru.md) | 153 |
| [Формы и элементы ввода](operators/document-dom--forms.ru.md) | 141 |
| [Таблицы](operators/document-dom--tables.ru.md) | 103 |
| [Ссылки, изображения и встроенные объекты](operators/document-dom--links-media.ru.md) | 197 |

### [Документы HTML](operators/document-html.ru.md)

`document.html` · Именованных операций: 70.

### [Изображения](operators/image.ru.md)

`image` · Именованных операций: 655.

| Раздел | Операций |
| --- | ---: |
| [Декодирование и чтение](operators/image--decoding.ru.md) | 112 |
| [Цвета, палитры и форматы пикселей](operators/image--colors.ru.md) | 66 |
| [Плитки, воксели и связность](operators/image--tiles.ru.md) | 54 |
| [Кадры и анимация](operators/image--animation.ru.md) | 66 |
| [Метаданные и части файла](operators/image--metadata.ru.md) | 59 |
| [Кодирование и запись](operators/image--encoding.ru.md) | 107 |
| [Контексты, память и диагностика](operators/image--utilities.ru.md) | 85 |

### [Штрихкоды](operators/image-barcode.ru.md)

`image.barcode` · Именованных операций: 81.

### [Захват изображений](operators/image-capture.ru.md)

`image.capture` · Именованных операций: 15.

### [QR-коды](operators/image-code.ru.md)

`image.code` · Именованных операций: 24.

### [Графика и GPU](operators/image-gpu.ru.md)

`image.gpu` · Именованных операций: 4018.

| Раздел | Операций |
| --- | ---: |
| [Устройства, контексты и поверхности — 1](operators/image-gpu--context-01.ru.md) | 300 |
| [Устройства, контексты и поверхности — 2](operators/image-gpu--context-02.ru.md) | 20 |
| [Буферы и передача данных](operators/image-gpu--buffers.ru.md) | 160 |
| [Текстуры, изображения и sampler — 1](operators/image-gpu--textures-01.ru.md) | 300 |
| [Текстуры, изображения и sampler — 2](operators/image-gpu--textures-02.ru.md) | 301 |
| [Текстуры, изображения и sampler — 3](operators/image-gpu--textures-03.ru.md) | 63 |
| [Шейдеры, программы и uniform — 1](operators/image-gpu--shaders-01.ru.md) | 301 |
| [Шейдеры, программы и uniform — 2](operators/image-gpu--shaders-02.ru.md) | 259 |
| [Вершины и атрибуты — 1](operators/image-gpu--vertices-01.ru.md) | 324 |
| [Вершины и атрибуты — 2](operators/image-gpu--vertices-02.ru.md) | 284 |
| [Кадровые буферы и render targets](operators/image-gpu--framebuffers.ru.md) | 157 |
| [Координаты и преобразования](operators/image-gpu--transforms.ru.md) | 150 |
| [Цвет, глубина и raster state — 1](operators/image-gpu--raster-state-01.ru.md) | 283 |
| [Цвет, глубина и raster state — 2](operators/image-gpu--raster-state-02.ru.md) | 62 |
| [Рисование и dispatch — 1](operators/image-gpu--drawing-01.ru.md) | 249 |
| [Рисование и dispatch — 2](operators/image-gpu--drawing-02.ru.md) | 37 |
| [Команды и графические pipeline](operators/image-gpu--commands.ru.md) | 114 |
| [Обработка пикселей и свёртки](operators/image-gpu--image-processing.ru.md) | 113 |
| [Синхронизация GPU](operators/image-gpu--synchronization.ru.md) | 87 |
| [Запросы состояния и результатов](operators/image-gpu--queries.ru.md) | 164 |
| [Диагностика и сведения о реализации](operators/image-gpu--diagnostics.ru.md) | 61 |

### [Изображения в HDF5](operators/image-hdf5.ru.md)

`image.hdf5` · Именованных операций: 12.

### [Графические сцены](operators/image-scene.ru.md)

`image.scene` · Именованных операций: 42.

### [Спрайты](operators/image-sprite.ru.md)

`image.sprite` · Именованных операций: 16.

### [Векторные изображения SVG](operators/image-svg.ru.md)

`image.svg` · Именованных операций: 3.

### [Изображения TIFF](operators/image-tiff.ru.md)

`image.tiff` · Именованных операций: 194.

### [Шрифты](operators/text-font.ru.md)

`text.font` · Именованных операций: 64.

### [Пользовательский интерфейс](operators/ui.ru.md)

`ui` · Именованных операций: 702.

| Раздел | Операций |
| --- | ---: |
| [Размещение и размеры](operators/ui--layout.ru.md) | 57 |
| [Стили и цвета](operators/ui--styles.ru.md) | 68 |
| [Текст, шрифты и редактирование](operators/ui--text.ru.md) | 162 |
| [Элементы управления](operators/ui--widgets.ru.md) | 84 |
| [Рисование и draw lists](operators/ui--drawing.ru.md) | 154 |

### [Окна](operators/ui-window.ru.md)

`ui.window` · Именованных операций: 114.

### [Видео](operators/video.ru.md)

`video` · Именованных операций: 251.

<a id="theme-network"></a>
## Сети и криптография

### [Криптография](operators/crypto.ru.md)

`crypto` · Именованных операций: 1610.

| Раздел | Операций |
| --- | ---: |
| [Пароли и получение ключей](operators/crypto--passwords.ru.md) | 191 |
| [Согласование ключей](operators/crypto--key-exchange.ru.md) | 93 |
| [Асимметричное шифрование и ключи](operators/crypto--public-key.ru.md) | 101 |
| [Симметричные шифры](operators/crypto--symmetric.ru.md) | 223 |
| [Аутентифицированное шифрование](operators/crypto--aead.ru.md) | 166 |
| [Проверка подлинности сообщений](operators/crypto--mac.ru.md) | 99 |
| [Криптографические хеши](operators/crypto--hashing.ru.md) | 195 |
| [Цифровые подписи](operators/crypto--signatures.ru.md) | 143 |
| [Эллиптические кривые](operators/crypto--elliptic-curves.ru.md) | 74 |
| [Кодирование и разбор](operators/crypto--encoding.ru.md) | 67 |
| [Память и очистка секретов](operators/crypto--memory.ru.md) | 47 |
| [Настройка и диагностика](operators/crypto--configuration.ru.md) | 56 |

### [Сертификаты](operators/crypto-certificate.ru.md)

`crypto.certificate` · Именованных операций: 77.

### [Сетевые операции](operators/net.ru.md)

`net` · Именованных операций: 868.

| Раздел | Операций |
| --- | ---: |
| [Адреса и разрешение имён](operators/net--address.ru.md) | 84 |
| [Сетевые интерфейсы и маршруты](operators/net--interfaces.ru.md) | 125 |
| [IP, ICMP и пакеты](operators/net--ip.ru.md) | 77 |
| [Соединения TCP](operators/net--tcp.ru.md) | 71 |
| [Сокеты и операции соединения](operators/net--sockets.ru.md) | 130 |
| [Обмен между узлами](operators/net--peer.ru.md) | 62 |
| [Передача данных и запросы](operators/net--http-transfer.ru.md) | 166 |
| [Буферы, таймеры и системные службы](operators/net--runtime.ru.md) | 89 |

### [Обмен данными по CAN](operators/net-can.ru.md)

`net.can` · Именованных операций: 26.

### [Обнаружение сетевых служб](operators/net-discovery.ru.md)

`net.discovery` · Именованных операций: 44.

### [Разрешение имён DNS](operators/net-dns.ru.md)

`net.dns` · Именованных операций: 139.

### [Сетевые события](operators/net-event.ru.md)

`net.event` · Именованных операций: 479.

| Раздел | Операций |
| --- | ---: |
| [Цикл событий и регистрация обработчиков](operators/net-event--loop.ru.md) | 134 |
| [Буферы и потоковый ввод-вывод](operators/net-event--buffers.ru.md) | 123 |
| [Разрешение имён](operators/net-event--dns.ru.md) | 61 |
| [HTTP-серверы и запросы](operators/net-event--http.ru.md) | 107 |

### [Запросы HTTP](operators/net-http.ru.md)

`net.http` · Именованных операций: 38.

### [Обмен данными Modbus](operators/net-modbus.ru.md)

`net.modbus` · Именованных операций: 29.

### [Сообщения MQTT](operators/net-mqtt.ru.md)

`net.mqtt` · Именованных операций: 108.

### [Защищённые соединения SSH](operators/net-ssh.ru.md)

`net.ssh` · Именованных операций: 138.

### [Защищённые соединения TLS](operators/net-tls.ru.md)

`net.tls` · Именованных операций: 160.

<a id="theme-system"></a>
## Система, устройства и инструменты

### [Коды коррекции ошибок](operators/code-channel.ru.md)

`code.channel` · Именованных операций: 42.

### [Генерация машинного кода](operators/code-jit.ru.md)

`code.jit` · Именованных операций: 96.

### [Проверки программ](operators/code-test.ru.md)

`code.test` · Именованных операций: 75.

### [Управление и регулирование](operators/control.ru.md)

`control` · Именованных операций: 2.

### [Файлы и каталоги](operators/fs.ru.md)

`fs` · Именованных операций: 264.

### [Ввод и вывод](operators/io.ru.md)

`io` · Именованных операций: 59.

[Вывод и диагностика](operators/io.ru.md#base-output)

### [Устройства](operators/io-device.ru.md)

`io.device` · Именованных операций: 23.

### [Устройства ввода](operators/io-input.ru.md)

`io.input` · Именованных операций: 235.

### [Операционная система](operators/os.ru.md)

`os` · Именованных операций: 316.

### [Память](operators/os-memory.ru.md)

`os.memory` · Именованных операций: 158.

### [Пути файловой системы](operators/os-path.ru.md)

`os.path` · Именованных операций: 42.

### [Потоки и синхронизация](operators/os-thread.ru.md)

`os.thread` · Именованных операций: 327.

[Структурная синхронизация L2](operators/os-thread.ru.md#base-synchronized)

### [Время](operators/os-time.ru.md)

`os.time` · Именованных операций: 35.

### [Датчики](operators/sensor.ru.md)

`sensor` · Именованных операций: 70.

### [Терминал](operators/ui-terminal.ru.md)

`ui.terminal` · Именованных операций: 156.

<a id="c-adapter-use"></a>
<a id="adapter-use"></a>
<a id="вызовы-через-адаптеры"></a>
## Вызовы через adapters

**Adapter** предоставляет вызов библиотеки в форме метода LMX и передаёт его аргументы библиотечной функции. Например, `math.sqrt` извлекает квадратный корень с помощью реализации по умолчанию. Если важна конкретная библиотека, укажите её в пути, например `math.sdl\sqrt` или `math.cephes\sqrt`.

В карточке метода сопоставлены имена параметров C и объявления LMX. Сначала найдите, что нужно передать, затем проверьте, где искать результат. Функция может вернуть его непосредственно или записать по переданному адресу.

Если функция записывает данные в буфер, заранее выделите место и уточните единицы размера. Число элементов и число байтов совпадают только у однобайтовых элементов. Условия освобождения памяти и признаки ошибки зависят от функции.

Для вызова нужны определения из `bindings/` и сама библиотека. Методы с одинаковыми входами и результатом могут пользоваться общим описанием DATA. Публичный путь `math.sdl\sqrt` выбирает соответствующее тело с общим DATA; путь к нему не проходит через примитивный лист аргумента.

В примерах ниже видно, как из этих правил складывается вызов. Для числовой функции достаточно аргумента. При сжатии важно также подготовить место для результата.

[Как устроены adapters](../docs/core_catalog/GROUPED_ADAPTERS.ru.md) · [Формат справки и примеров](../docs/core_catalog/help/FORMAT.md) · [Каталог стандартных методов](../docs/core_catalog/core/inventory.lmx)

<a id="adapter-examples"></a>
<a id="примеры-адаптеров-на-lmx"></a>
## Примеры adapters на LMX

- [Как отличить код HTTP от результата вызова](../docs/core_catalog/bindings/help/base_curl.ru.md#worked-capi_cf6f10ba3fefb776).
- [Как составить запрос DNS для example.com](../docs/core_catalog/bindings/help/network_extra_cares.ru.md#worked-capi_d3385e7b78e22336).
- [Поиск корней многочлена x² − 1](../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#worked-capi_171fdad98ae31e9c).
- [Периметр квадрата по его площади с помощью SDL](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example).
- [Расчёт ёмкости для сжатия LZ4](../docs/core_catalog/bindings/help/systems_lz4.ru.md#example).
- [Как узнать версию Zstandard](../docs/core_catalog/bindings/help/archives_zstd.ru.md#example).
- [Разбор JSON с jsmn](../docs/core_catalog/bindings/help/systems_jsmn.ru.md#example).
- [Линейная функция активации Genann](../docs/core_catalog/bindings/help/genann_genann.ru.md#example).
- [Обёртка `sqrt`: проверка аргумента и обработка `NumericDomain`](../docs/core_catalog/core/wrapper_examples.lm2#L6).

[Документы проекта LMX](introduction.html?lang=ru)
