# Операторы языка

[LMX Commander](read.html?doc=commander&lang=ru) — двухпанельный файловый менеджер, который сам является документом LMX.

<a id="reading-index-link"></a>

[Занимательное чтение](read.html?doc=html/reading/index.ru.md&lang=ru) — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.

[Документы проекта LMX](index.html?lang=ru)

Выберите действие, затем откройте нужную группу. Имя над таблицей показывает путь к методам группы. Если операция обращается к внешней библиотеке, рядом с ней есть ссылка на [пример вызова](#adapter-examples).

- **[Базовые операторы](operators/basic.ru.md)** — присваивание, объявления, управление выполнением и ссылки на специальные группы.
- **[Пакет `mcp`](operators/basic.ru.md#mcp-api)** — текстовые сообщения, вызов инструментов, выгрузка графа и работа с каталогом SQLite.
- **[Пакет `wwm`](operators/basic.ru.md#wwm-api)** — переходы по дереву Mix и совместное редактирование документа с помощью курсоров.
- **[Типы и реализации](operators/types.ru.md)** — нативные представления C99, библиотечные типы, преобразования и код реализации.
- **[Системные операторы](operators/sys.ru.md)** — типы, память, имена, компиляция и сериализация.

Базовые формы задают устройство программы. Остальные разделы сгруппированы по тому, с какими данными работает метод.

<a id="operator-paths"></a>
## От строки к значению

Пусть программа принимает строку `{"count":0}`. Важно узнать, пришло ли поле `count`, даже если счётчик равен нулю. Эту задачу можно разобрать по шагам.

1. [Разберите строку](reading/json.ru.md#reading-example-json-parse) и посмотрите, какие данные возвращает [метод разбора](operators/document-json.ru.md). [Проверьте, как подставляется значение по умолчанию](operators/sys.ru.md#operator-read).
2. [Различите отсутствие и ноль](operators/maybe.ru.md#operator-absence). Если запись повреждена, пригодится [причина отказа](operators/result.ru.md#base-failures).
3. Решите, где сохранить результат. При [присваивании](operators/basic.ru.md#operator-swap) меняется выбранное место. Для передачи другому исполнителю есть [сообщения](operators/message.ru.md#base-message-operations).

![Разбор строки даёт поле count со значением 0.](figures/operators-counter.ru.svg)

У поля может оказаться строковое значение `"7x"`. [Поиск цифр](operators/pattern.ru.md#operator-match) обнаружит семёрку. [Проверка числового поля](operators/result.ru.md#operator-error) покажет, где встретился лишний символ. Если расчёт использует счётчик как делитель, сначала [проверьте его на ноль](operators/basic.ru.md#operator-guard).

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

Куда попадёт второй аргумент? Сравните [именованные входы](LMX_semantics.ru.md#named-actuals) и [передачу параметров в C](reading/portable-c.ru.md#reading-content).

[Сигнатуры и вызов](operators/call.ru.md#base-call-forms) · [Выбор множителя по умолчанию](operators/call.ru.md#operator-default)

### [Структуры и граф](operators/graph.ru.md)

`graph` · Именованных операций: 26.

При [копировании](LMX_semantics.ru.md#copy-shared-target-example) два поля могут по-прежнему указывать на один объект. Проследите, [как долго он живёт](reading/memory.ru.md#reading-content).

[Базовые операции с графом](operators/graph.ru.md#base-graph-operations) · [`type`, `type@`, `choose`](operators/graph.ru.md#base-graph-composition) · [Копия с общей целью](operators/graph.ru.md#operator-copy)

### [Необязательные значения](operators/maybe.ru.md)

`maybe` · Именованных операций: 10.

В [настройках](reading/configuration.ru.md#reading-content) важно различать пропущенное поле и явно записанный ноль.

### [Сообщения](operators/message.ru.md)

`message` · Именованных операций: 1.

Проследите путь от [отправки запроса](LMX_semantics.ru.md#thread-message-api) до [события, которое возобновит работу](reading/events-async.ru.md#reading-content).

[Обмен сообщениями и владение](operators/message.ru.md#base-message-operations) · [Запрос и ответ на двух очередях](operators/message.ru.md#operator-reply)

### [Текстовые шаблоны](operators/pattern.ru.md)

`pattern` · Именованных операций: 41.

Как выделить фрагмент текста и разобрать его внутреннее устройство? Начните с [шаблонов и разбора](reading/patterns-parsing.ru.md#reading-content).

[Выбор ветви по Pattern](operators/pattern.ru.md#base-match) · [Целая строка или фрагмент](operators/pattern.ru.md#operator-match)

### [Результаты и отказы](operators/result.ru.md)

`result` · Именованных операций: 8.

Что узнает вызывающий метод, если [файл](reading/files-paths.ru.md#reading-content) не открылся? См. [отказы и обработчики](LMX_semantics.ru.md#exceptions).

[Именованные отказы и обработчики](operators/result.ru.md#base-failures) · [Проверка числового поля](operators/result.ru.md#operator-error)

### [Последовательности](operators/seq.ru.md)

`seq` · Именованных операций: 541.

Сравните [массив, список и очередь](reading/arrays-lists.ru.md#reading-content) по двум действиям — выбору элемента по номеру и добавлению в конец.

[Индексирование, срезы и broadcasting](operators/seq.ru.md#base-array-access) · [Границы среза](operators/seq.ru.md#operator-index)

| Раздел | Операций |
| --- | ---: |
| [Строковые последовательности](operators/seq--strings.ru.md) | 110 |
| [Буферы и потоковые блоки](operators/seq--buffers.ru.md) | 55 |
| [Размеры, память и операции контейнеров](operators/seq--utilities.ru.md) | 94 |

### [Текст](operators/text.ru.md)

`text` · Именованных операций: 294.

Путь от исходной строки до заголовка со ссылкой можно проследить на примере [Markdown](reading/markdown.ru.md#reading-content).

### [Регулярные выражения](operators/text-regex.ru.md)

`text.regex` · Именованных операций: 241.

Для серии проверок достаточно один раз [подготовить шаблон](reading/patterns-parsing.ru.md#reading-example-patterns-parsing-compile). Выбор между поиском и проверкой всей строки зависит от задачи.

### [Поиск в тексте](operators/text-search.ru.md)

`text.search` · Именованных операций: 18.

В слове `banana` два вхождения `ana` перекрываются. Их можно [найти по массиву суффиксов](reading/arrays-lists.ru.md#reading-example-arrays-lists-suffix-search).

### [Текст Unicode](operators/text-unicode.ru.md)

`text.unicode` · Именованных операций: 125.

Что означает «следующий символ»? В [Unicode](reading/unicode-text.ru.md#reading-content) границы байтов, кодовых точек и видимых знаков могут различаться.

<a id="theme-math"></a>
## Математика, числа и вычисления

### [Астрономические вычисления](operators/astro.ru.md)

`astro` · Именованных операций: 254.

Почему для [положения звезды](reading/astronomy.ru.md#reading-content) нужны и координаты, и время?

### [Геометрия и координаты](operators/geo.ru.md)

`geo` · Именованных операций: 212.

У [объекта на карте](reading/geodata.ru.md#reading-content) есть форма и свойства. Найти соседей помогает [пространственный индекс](reading/spatial-index.ru.md#reading-content), а оценить расстояние на Земле — [геодезия](reading/geodesy.ru.md#reading-content).

### [Пересечения и столкновения](operators/geo-collision.ru.md)

`geo.collision` · Именованных операций: 119.

Как перейти от двух контуров к [проверке их пересечения](reading/collisions.ru.md#reading-content)?

### [Разбиение геометрических фигур](operators/geo-tessellation.ru.md)

`geo.tessellation` · Именованных операций: 11.

Как передать на отрисовку многоугольник с отверстием? Контуры разбивают на треугольники, которые затем обрабатывает [графический конвейер](reading/graphics-pipeline.ru.md#reading-content).

### [Математические операторы](operators/math.ru.md)

`math` · Именованных операций: 225.

Что вычисляет метод? Загляните в [элементарные](reading/elementary-functions.ru.md#reading-content) и [специальные функции](reading/special-functions.ru.md#reading-content). Как группируются его аргументы? См. [приоритет операций](LMX_semantics.ru.md#expression-priority).

[Базовые математические операторы](operators/math.ru.md#base-operators) · [Порядок возведения в степень](operators/math.ru.md#operator-power)

### [Фильтры](operators/math-filter.ru.md)

`math.filter` · Именованных операций: 31.

Как [сгладить шум](reading/filters.ru.md#reading-content) и как увидеть, [какие частоты остались](reading/fourier.ru.md#reading-content)?

### [Аппроксимация](operators/math-fit.ru.md)

`math.fit` · Именованных операций: 26.

Для каждой точки вычислите разность между измерением и прогнозом. Подбор коэффициентов по сумме квадратов этих разностей даёт задачу [оптимизации](reading/optimization.ru.md#reading-content).

### [Численное интегрирование](operators/math-integrate.ru.md)

`math.integrate` · Именованных операций: 367.

[Численное интегрирование](reading/integration.ru.md#reading-content) позволяет по замерам скорости оценить пройденный путь.

### [Линейная алгебра](operators/math-linear.ru.md)

`math.linear` · Именованных операций: 2474.

Сравните [преобразования координат](reading/vectors-transforms.ru.md#reading-content) с [правилами умножения матриц](LMX_semantics.ru.md#matrix-operations).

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

Если сама скорость зависит от положения, нужно [вычислять следующее состояние системы](reading/differential-equations.ru.md#reading-content).

### [Оптимизация](operators/math-optimize.ru.md)

`math.optimize` · Именованных операций: 5.

Как подобрать параметры, чтобы [уменьшить ошибку](reading/optimization.ru.md#reading-content)?

### [Сплайны](operators/math-spline.ru.md)

`math.spline` · Именованных операций: 89.

Что произойдёт с [кривой](reading/splines.ru.md#reading-content), если сдвинуть одну опорную точку?

### [Преобразования сигналов](operators/math-transform.ru.md)

`math.transform` · Именованных операций: 131.

Найти частоты в записи помогает [преобразование Фурье](reading/fourier.ru.md#reading-content). Для расчёта нужны отсчёты и их порядок, а для разметки частотной шкалы ещё и частота дискретизации.

### [Машинное обучение](operators/ml.ru.md)

`ml` · Именованных операций: 398.

Проследите, как [слои сети](reading/neural-networks.ru.md#reading-content) преобразуют входные данные в прогноз.

### [Векторные представления](operators/ml-embedding.ru.md)

`ml.embedding` · Именованных операций: 2.

Как представить слово вектором и [найти похожие слова](reading/embeddings.ru.md#reading-content)?

### [Вычисления нейронных сетей](operators/ml-nnabla.ru.md)

`ml.nnabla` · Именованных операций: 213.

Размер входного массива зависит от того, как [нейронная сеть](reading/neural-networks.ru.md#reading-content) принимает примеры, по одному или группами.

### [Целые произвольной точности](operators/number-bigint.ru.md)

`number.bigint` · Именованных операций: 284.

Куда попадает перенос, когда [целое число](reading/big-integers.ru.md#reading-content) занимает несколько машинных слов?

### [Десятичная арифметика](operators/number-decimal.ru.md)

`number.decimal` · Именованных операций: 618.

При расчёте цены проверьте, как представлена дробь `0.1` и на каком шаге происходит [округление](reading/floating-point.ru.md#reading-content).

| Раздел | Операций |
| --- | ---: |
| [Преобразование и форматирование](operators/number-decimal--conversion.ru.md) | 202 |
| [Сравнение и классификация чисел](operators/number-decimal--comparison.ru.md) | 127 |
| [Арифметика](operators/number-decimal--arithmetic.ru.md) | 114 |
| [Контексты, память и диагностика](operators/number-decimal--context.ru.md) | 64 |

### [Арифметика с фиксированной точкой](operators/number-fixed.ru.md)

`number.fixed` · Именованных операций: 48.

Если единица хранения равна 1/256, то 384 таких единицы представляют 1,5. Сравните этот постоянный шаг с [расстоянием между соседними числами с плавающей точкой](reading/floating-point.ru.md#reading-content).

### [Числа с плавающей точкой](operators/number-float.ru.md)

`number.float` · Именованных операций: 232.

Как меняется [точность числа](reading/floating-point.ru.md#reading-content) при смене представления?

### [Вещественная арифметика](operators/number-real.ru.md)

`number.real` · Именованных операций: 206.

Чем больше знаков требуется от [функции](reading/elementary-functions.ru.md#reading-content), тем важнее выбрать достаточную точность промежуточных результатов.

### [Орбиты](operators/orbit.ru.md)

`orbit` · Именованных операций: 14.

Положение спутника относится к определённому моменту времени. Для сравнения с наблюдением нужны общие [система координат и шкала времени](reading/astronomy.ru.md#reading-content).

### [Случайные числа](operators/random.ru.md)

`random` · Именованных операций: 329.

Для оценки площади фигуры можно [рассыпать точки по прямоугольнику](reading/random-sampling.ru.md#reading-content) и подсчитать долю попавших внутрь фигуры.

### [Тензоры](operators/tensor.ru.md)

`tensor` · Именованных операций: 154.

Чтобы извлечь один кадр из ряда измерений, зафиксируйте координату времени и выберите [срез многомерного массива](reading/scientific-arrays.ru.md#reading-example-scientific-arrays-slice).

<a id="theme-data"></a>
## Форматы, базы данных и хранение

### [Архивы и сжатие](operators/archive.ru.md)

`archive` · Именованных операций: 964.

[Архив](reading/archives.ru.md#reading-content) хранит имена и содержимое файлов. [Сжатие](reading/compression.ru.md#reading-content) определяет, сколько места займут данные.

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

[Клиенты баз данных LMX](operators/db-client.ru.md) · [MySQL](operators/db-mysql.ru.md) · [PostgreSQL](operators/db-postgresql.ru.md) · [MongoDB](operators/db-mongodb.ru.md)

После поиска по ключу проверьте, что вернуло хранилище. Пустое значение и отсутствие записи можно различить [по ответу](reading/key-value.ru.md#reading-example-key-value-reply).

### [Документные базы данных](operators/db-document.ru.md)

`db.document` · Именованных операций: 936.

Как [найти документ по вложенному полю](reading/document-database.ru.md#reading-content)?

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

При первом включении устройства настройка может отсутствовать. Сначала [проверьте наличие ключа](reading/configuration.ru.md#reading-example-configuration-exists).

### [Работа с Redis](operators/db-redis.ru.md)

`db.redis` · Именованных операций: 305.

Сравните поиск по ключу [в памяти](reading/maps-hashes.ru.md#reading-content) и [в отдельном хранилище](reading/key-value.ru.md#reading-content).

### [Базы данных SQL](operators/db-sql.ru.md)

`db.sql` · Именованных операций: 592.

Как [подготовить запрос SQL с параметром](reading/sql.ru.md#reading-example-sql-prepare)?

| Раздел | Операций |
| --- | ---: |
| [Соединения и параметры](operators/db-sql--connection.ru.md) | 82 |
| [Результаты, строки и столбцы](operators/db-sql--results.ru.md) | 152 |
| [Транзакции и сохранение](operators/db-sql--transactions.ru.md) | 55 |
| [Диагностика и ресурсы](operators/db-sql--diagnostics.ru.md) | 178 |

### [Векторный поиск в SQL](operators/db-sql-vector.ru.md)

`db.sql\vector` · Именованных операций: 3.

Для поиска похожих записей нужно представить запрос и строки базы [векторами](reading/embeddings.ru.md#reading-content) одной размерности в общей системе координат.

### [Бинарные форматы данных](operators/document-binary.ru.md)

`document.binary` · Именованных операций: 1170.

Как упаковать поля в [двоичное сообщение](reading/binary-messages.ru.md#reading-content) и передать его [через текстовый канал](reading/base64.ru.md#reading-content)?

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

Запрос может вернуть несколько документов. При [переходе к очередному документу](reading/document-database.ru.md#reading-example-document-database-next) проверьте тип каждого нужного поля до чтения его значения.

### [Конфигурационные форматы](operators/document-config.ru.md)

`document.config` · Именованных операций: 96.

Сравните чтение [целого параметра](reading/configuration.ru.md#reading-example-configuration-integer) с разбором записи, в которой после числа остались посторонние символы.

### [Иерархические научные данные](operators/document-hdf5.ru.md)

`document.hdf5` · Именованных операций: 1016.

В [научных наборах данных](reading/scientific-arrays.ru.md#reading-content) у массива есть ещё имена осей и единицы измерения.

| Раздел | Операций |
| --- | ---: |
| [Файлы и драйверы](operators/document-hdf5--files.ru.md) | 197 |
| [Группы, ссылки и объекты](operators/document-hdf5--groups-links.ru.md) | 197 |
| [Типы данных](operators/document-hdf5--datatypes.ru.md) | 81 |
| [Наборы данных](operators/document-hdf5--datasets.ru.md) | 62 |
| [Параметры доступа и хранения](operators/document-hdf5--properties.ru.md) | 284 |

### [Данные JSON](operators/document-json.ru.md)

`document.json` · Именованных операций: 214.

Откройте [пример разбора JSON](reading/json.ru.md#reading-example-json-parse), затем сравните доступ к полю по имени и [по номеру вхождения](LMX_semantics.ru.md#graph-field-occurrences).

### [Картографические данные](operators/document-map.ru.md)

`document.map` · Именованных операций: 9.

Положение клетки задают строка и столбец. В массиве слоя ей соответствует [один индекс](reading/tilemaps.ru.md#reading-example-measure-tilemaps).

### [Разметка документов](operators/document-markup.ru.md)

`document.markup` · Именованных операций: 123.

Обработчик разметки может выдавать [события](reading/markdown.ru.md#reading-example-markdown-events) по мере чтения документа. Для подсчёта заголовков достаточно отслеживать их начало.

### [Файлы матриц](operators/document-matrix.ru.md)

`document.matrix` · Именованных операций: 65.

Перед чтением матрицы проверьте [описание переменной](reading/scientific-arrays.ru.md#reading-example-scientific-arrays-variable), число измерений и размеры осей.

### [Многомерные научные данные](operators/document-netcdf.ru.md)

`document.netcdf` · Именованных операций: 1407.

Для чтения только нужного интервала времени задайте начало и размер [среза](reading/scientific-arrays.ru.md#reading-example-scientific-arrays-slice).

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

Как закрепить [положение текста и рисунков на странице](reading/pdf-print.ru.md#reading-content)?

### [Схемы данных](operators/document-schema.ru.md)

`document.schema` · Именованных операций: 99.

У документа с правильной разметкой может отсутствовать обязательное поле. Различайте [ошибку разбора XML](reading/xml.ru.md#reading-example-xml-parse-error) и нарушение схемы.

### [Электронные таблицы](operators/document-sheet.ru.md)

`document.sheet` · Именованных операций: 67.

Если в [таблице](reading/spreadsheets.ru.md#reading-content) меняется ячейка, какие формулы придётся пересчитать?

### [Табличные данные](operators/document-table.ru.md)

`document.table` · Именованных операций: 19.

Перед выбором представления ячейки проверьте тип столбца. Сравните с чтением [числа из электронной таблицы](reading/spreadsheets.ru.md#reading-example-spreadsheets-integer-cell).

### [Документы XML](operators/document-xml.ru.md)

`document.xml` · Именованных операций: 1073.

Как пройти от корня [дерева XML](reading/xml.ru.md#reading-content) к нужному дочернему узлу?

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

Чтобы понять путь от корня к нужному узлу, проследите один шаг поиска [дочернего элемента](reading/xml.ru.md#reading-example-xml-child).

### [Хеширование](operators/hash.ru.md)

`hash` · Именованных операций: 173.

Сравните [контрольную сумму](reading/checksums.ru.md#reading-content) и [проверку подлинности сообщения](reading/hash-authentication.ru.md#reading-content).

<a id="theme-media"></a>
## Графика, звук и интерфейс

### [Звук](operators/audio.ru.md)

`audio` · Именованных операций: 1275.

[Отсчёты и каналы](reading/digital-audio.ru.md#reading-content) описывают сигнал, [кодек и контейнер](reading/audio-formats.ru.md#reading-content) — способ его хранения. Откуда берутся сами отсчёты при [синтезе звука](reading/music-synthesis.ru.md#reading-content)?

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

Простой способ сгладить короткий импульс — [усреднить три соседних отсчёта](reading/filters.ru.md#reading-example-measure-filters).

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

Как передать [сообщение через шумный канал](reading/modems.ru.md#reading-content)?

### [Стили CSS](operators/document-css.ru.md)

`document.css` · Именованных операций: 162.

Для выбора элементов по их окружению важны связи между узлами [дерева HTML](reading/html-dom.ru.md#reading-example-html-dom-html-tree).

### [Дерево документа DOM](operators/document-dom.ru.md)

`document.dom` · Именованных операций: 790.

Проследите, как [разметка страницы превращается в дерево узлов](reading/html-dom.ru.md#reading-content).

| Раздел | Операций |
| --- | ---: |
| [Документы и структура страницы](operators/document-dom--document.ru.md) | 122 |
| [Узлы и элементы](operators/document-dom--nodes.ru.md) | 153 |
| [Формы и элементы ввода](operators/document-dom--forms.ru.md) | 141 |
| [Таблицы](operators/document-dom--tables.ru.md) | 103 |
| [Ссылки, изображения и встроенные объекты](operators/document-dom--links-media.ru.md) | 197 |

### [Документы HTML](operators/document-html.ru.md)

`document.html` · Именованных операций: 70.

После построения дерева можно [узнать имя тега](reading/html-dom.ru.md#reading-example-html-dom-tag) у каждого интересующего узла.

### [Изображения](operators/image.ru.md)

`image` · Именованных операций: 655.

Как [линия превращается в ряд пикселей](reading/raster-vector.ru.md#reading-content) и [чем задаётся цвет каждого из них](reading/pixels.ru.md#reading-content)?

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

Где в [QR-коде](reading/barcodes.ru.md#reading-content) начинаются данные?

### [Захват изображений](operators/image-capture.ru.md)

`image.capture` · Именованных операций: 15.

У полученного кадра проверьте шаг строки. Из-за выравнивания [начало второй строки](reading/pixels.ru.md#reading-example-measure-pixels) может находиться дальше, чем следует из ширины изображения.

### [QR-коды](operators/image-code.ru.md)

`image.code` · Именованных операций: 24.

Кодирование даёт сетку модулей. Для чтения [QR-кода](reading/barcodes.ru.md#reading-content) на снимке нужно определить положение этой сетки.

### [Графика и GPU](operators/image-gpu.ru.md)

`image.gpu` · Именованных операций: 4018.

Какие этапы проходит [сцена до вывода на экран](reading/graphics-pipeline.ru.md#reading-content)?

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

Если изображение хранится в наборе измерений, отдельную область можно описать как [срез массива](reading/scientific-arrays.ru.md#reading-example-scientific-arrays-slice).

### [Графические сцены](operators/image-scene.ru.md)

`image.scene` · Именованных операций: 42.

Перед отрисовкой вершины модели нужно [перевести в систему координат сцены](reading/vectors-transforms.ru.md#reading-content).

### [Спрайты](operators/image-sprite.ru.md)

`image.sprite` · Именованных операций: 16.

Сравните [подвижные объекты](reading/sprites.ru.md#reading-content) и [карту из повторяющихся ячеек](reading/tilemaps.ru.md#reading-content).

### [Векторные изображения SVG](operators/image-svg.ru.md)

`image.svg` · Именованных операций: 3.

На границе контура один пиксель может быть закрашен лишь частично. Посмотрите, как оценивают [долю покрытия](reading/raster-vector.ru.md#reading-example-measure-raster-vector).

### [Изображения TIFF](operators/image-tiff.ru.md)

`image.tiff` · Именованных операций: 194.

При построчном чтении важно знать [размер строки в байтах](reading/pixels.ru.md#reading-example-measure-pixels), включая выравнивание буфера.

### [Шрифты](operators/text-font.ru.md)

`text.font` · Именованных операций: 64.

Как из [текста Unicode](reading/unicode-text.ru.md#reading-content) получается [ряд знаков на экране](reading/fonts.ru.md#reading-content)?

### [Пользовательский интерфейс](operators/ui.ru.md)

`ui` · Именованных операций: 702.

Что происходит от нажатия кнопки до [обновления окна](reading/gui.ru.md#reading-content)?

| Раздел | Операций |
| --- | ---: |
| [Размещение и размеры](operators/ui--layout.ru.md) | 57 |
| [Стили и цвета](operators/ui--styles.ru.md) | 68 |
| [Текст, шрифты и редактирование](operators/ui--text.ru.md) | 162 |
| [Элементы управления](operators/ui--widgets.ru.md) | 84 |
| [Рисование и draw lists](operators/ui--drawing.ru.md) | 154 |

### [Окна](operators/ui-window.ru.md)

`ui.window` · Именованных операций: 114.

Изменение размера окна попадает в [цикл событий](reading/events-async.ru.md#reading-example-events-async-turn). Перед следующей перерисовкой пересчитайте положение элементов.

### [Видео](operators/video.ru.md)

`video` · Именованных операций: 251.

Когда пора показать [следующий кадр](reading/video-frames.ru.md#reading-content)?

<a id="theme-network"></a>
## Сети и криптография

### [Криптография](operators/crypto.ru.md)

`crypto` · Именованных операций: 1610.

От [подготовки ключа](reading/keys-randomness.ru.md#reading-content) перейдите к [защите сообщения](reading/encryption.ru.md#reading-content) или к [проверке подписи](reading/public-key.ru.md#reading-content).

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

Проверка подписи сертификата — пример [проверки подписи открытым ключом](reading/public-key.ru.md#reading-example-public-key-verify).

### [Сетевые операции](operators/net.ru.md)

`net` · Именованных операций: 868.

Начните с [сокета](reading/sockets.ru.md#reading-content) и сравните передачу потока байтов с отправкой отдельной датаграммы.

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

Как связать несколько контроллеров [общей шиной](reading/fieldbus.ru.md#reading-content)?

### [Обнаружение сетевых служб](operators/net-discovery.ru.md)

`net.discovery` · Именованных операций: 44.

Получив имя узла от службы обнаружения, можно [найти его сетевые адреса](reading/names-addresses.ru.md#reading-example-names-addresses-resolve).

### [Разрешение имён DNS](operators/net-dns.ru.md)

`net.dns` · Именованных операций: 139.

Как [имя службы превращается в адрес](reading/names-addresses.ru.md#reading-content)?

### [Сетевые события](operators/net-event.ru.md)

`net.event` · Именованных операций: 479.

Сколько работы выполняется за [один проход цикла событий](reading/events-async.ru.md#reading-example-events-async-turn)?

| Раздел | Операций |
| --- | ---: |
| [Цикл событий и регистрация обработчиков](operators/net-event--loop.ru.md) | 134 |
| [Буферы и потоковый ввод-вывод](operators/net-event--buffers.ru.md) | 123 |
| [Разрешение имён](operators/net-event--dns.ru.md) | 61 |
| [HTTP-серверы и запросы](operators/net-event--http.ru.md) | 107 |

### [Запросы HTTP](operators/net-http.ru.md)

`net.http` · Именованных операций: 38.

Проследите [запрос и ответ](reading/http.ru.md#reading-content) от клиента до сервера и обратно.

### [Обмен данными Modbus](operators/net-modbus.ru.md)

`net.modbus` · Именованных операций: 29.

В запросе к устройству укажите начальный адрес и [число регистров для чтения](reading/fieldbus.ru.md#reading-example-fieldbus-registers).

### [Сообщения MQTT](operators/net-mqtt.ru.md)

`net.mqtt` · Именованных операций: 108.

Как [подписка на тему](reading/mqtt.ru.md#reading-content) связывает отправителя с получателями?

### [Защищённые соединения SSH](operators/net-ssh.ru.md)

`net.ssh` · Именованных операций: 138.

Как [прочитать файл на другом компьютере](reading/ssh-files.ru.md#reading-example-ssh-files-read)?

### [Защищённые соединения TLS](operators/net-tls.ru.md)

`net.tls` · Именованных операций: 160.

Различайте соединение через [сокет](reading/sockets.ru.md#reading-content) и согласование параметров защищённого сеанса поверх этого соединения.

<a id="theme-system"></a>
## Система, устройства и инструменты

### [Коды коррекции ошибок](operators/code-channel.ru.md)

`code.channel` · Именованных операций: 42.

Чтобы исправить часть ошибок в [принятом сигнале](reading/modems.ru.md#reading-content), передатчик добавляет к данным избыточную информацию.

### [Генерация машинного кода](operators/code-jit.ru.md)

`code.jit` · Именованных операций: 96.

Что лежит между [промежуточными операциями и машинным кодом](reading/jit-executables.ru.md#reading-content)?

### [Проверки программ](operators/code-test.ru.md)

`code.test` · Именованных операций: 75.

Для проверки индекса задайте массив с разными значениями и сравните результат с [известным третьим элементом](reading/arrays-lists.ru.md#reading-example-measure-arrays-lists).

### [Управление и регулирование](operators/control.ru.md)

`control` · Именованных операций: 2.

Как использовать [обратную связь](reading/feedback-control.ru.md#reading-content), чтобы удерживать заданную температуру?

### [Файлы и каталоги](operators/fs.ru.md)

`fs` · Именованных операций: 264.

Как перейти от [имени файла к чтению данных](reading/files-paths.ru.md#reading-content)?

### [Ввод и вывод](operators/io.ru.md)

`io` · Именованных операций: 59.

[Вывод и диагностика](operators/io.ru.md#base-output)

### [Устройства](operators/io-device.ru.md)

`io.device` · Именованных операций: 23.

Устройство передаёт отчёт в байтах. Перед [чтением полей](reading/binary-messages.ru.md#reading-example-binary-messages-read) уточните их смещения и размеры.

### [Устройства ввода](operators/io-input.ru.md)

`io.input` · Именованных операций: 235.

При обработке клавиатуры различайте [введённый текст и состояние клавиш](reading/gui.ru.md#reading-example-gui-lmx-1).

### [Операционная система](operators/os.ru.md)

`os` · Именованных операций: 316.

Если несколько потоков изменяют общий объект, определите, какие операции требуют [взаимного исключения](reading/threads-locks.ru.md#reading-example-threads-locks-mutex).

### [Память](operators/os-memory.ru.md)

`os.memory` · Именованных операций: 158.

Кто выделяет и кто освобождает [буфер](reading/memory.ru.md#reading-example-memory-allocate)?

### [Пути файловой системы](operators/os-path.ru.md)

`os.path` · Именованных операций: 42.

При построении пути [соединяйте имена каталогов и файла](reading/files-paths.ru.md#reading-example-files-paths-join) с учётом правил платформы.

### [Потоки и синхронизация](operators/os-thread.ru.md)

`os.thread` · Именованных операций: 327.

Сравните [блокировку общей памяти](reading/threads-locks.ru.md#reading-content) и [владение графом сообщения](LMX_semantics.ru.md#one-owner-one-active-turn).

[Структурная синхронизация L2](operators/os-thread.ru.md#base-synchronized)

### [Время](operators/os-time.ru.md)

`os.time` · Именованных операций: 35.

По частоте обновления можно вычислить [интервал между кадрами](reading/video-frames.ru.md#reading-example-video-frame-period).

### [Датчики](operators/sensor.ru.md)

`sensor` · Именованных операций: 70.

Как объединить [показания нескольких датчиков](reading/sensor-fusion.ru.md#reading-content) в одну оценку положения?

### [Терминал](operators/ui-terminal.ru.md)

`ui.terminal` · Именованных операций: 156.

Как [терминал](reading/terminal.ru.md#reading-content) показывает строку ввода и обрабатывает нажатия клавиш?

<a id="c-adapter-use"></a>
<a id="adapter-use"></a>
<a id="вызовы-через-адаптеры"></a>
## Вызовы через adapters

**Adapter** предоставляет вызов библиотеки в форме метода LMX и передаёт его аргументы библиотечной функции. Например, `math.sqrt` извлекает квадратный корень с помощью реализации по умолчанию. Если важна конкретная библиотека, укажите её в пути, например `math.sdl\sqrt` или `math.cephes\sqrt`.

В карточке метода сопоставлены имена параметров C и объявления LMX. Сначала найдите, что нужно передать, затем проверьте, где искать результат. Функция может вернуть его непосредственно или записать по переданному адресу.

Если функция записывает данные в буфер, заранее выделите место и уточните единицы размера. Число элементов и число байтов совпадают только у однобайтовых элементов. Условия освобождения памяти и признаки ошибки зависят от функции.

Для вызова нужны определения из `bindings/` и сама библиотека. В пути `math.sdl\sqrt` имя `math` даёт [файл math.lm2](../docs/core_catalog/bindings/math.lm2). Библиотека `sdl` объявлена прямо в его корне. [Первая точка](LMX_grammar.ru.md#field-paths-and-updates) отделяет имя пакета от имени библиотеки. Запись одинакова и при явном `include`, и при обращении к пакету ядра без `include`.

Методы с одинаковыми входами и результатом могут пользоваться общим описанием DATA. Публичная ссылка `math.sdl\sqrt` ведёт к телу метода по пути `math.sdl\case\double\x\sqrt`.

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

[Документы проекта LMX](index.html?lang=ru)
