# Изображения TIFF

Изображения TIFF — библиотека LibTIFF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\tiff`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTIFF | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3) | Чтение и запись TIFF и вспомогательные преобразования цветовых пространств. |

## Содержание

- [Чтение изображений](#purpose-read)
- [Запись изображений](#purpose-write)
- [Каталоги, теги и метаданные](#purpose-directories)
- [Плитки, полосы и размеры](#purpose-tiles)
- [Цвета и преобразования](#purpose-colors)
- [Файлы, память и диагностика](#purpose-resources)

<a id="purpose-read"></a>
## Чтение изображений

TIFF можно читать построчно, полосами или плитками в зависимости от организации файла. Выберите соответствующую форму чтения и подготовьте буфер нужного размера; функции RGBA дополнительно выполняют преобразование представления.

<a id="family-read-whole"></a>
### Получение RGBA-изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл. |
| `TIFFReadRGBAImage*`: `arg2`, `arg3`, `arg4` | Ширина, высота и выходной массив из width × height пикселей RGBA, по одному uint32_t на пиксель. |
| `TIFFReadRGBAImage`: `arg5`; `TIFFReadRGBAImageOriented`: `arg5`, `arg6` | В обычном варианте arg5 останавливает чтение при ошибке. В Oriented arg5 выбирает ориентацию результата, arg6 включает остановку при ошибке. |
| `TIFFReadRGBAStrip*`: `arg2`, `arg3` | Начальная строка полосы и выходной массив её RGBA-пикселей. |
| `TIFFReadRGBATile*`: `arg2`, `arg3`, `arg4` | Колонка, строка начала плитки и выходной массив её RGBA-пикселей. |
| `stop_on_error` | В вариантах Ext включает остановку декодирования при первой ошибке. |

- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3239)
- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3255)
- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3272)
- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3286)
- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3301)
- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3316)

<a id="family-read-tiles"></a>
### Чтение плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `tile`; `x`, `y`, `z`, `s` | Номер плитки либо координаты её начала и номер цветовой плоскости при раздельном хранении каналов. |
| `buf`, `size` | Выходная память и предел читаемых байтов. ReadEncodedTile декодирует плитку, ReadRawTile читает её сохранённые байты. |

- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2777)
- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3194)
- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3347)
- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3377)

<a id="family-read-strips"></a>
### Чтение полос

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strip` | Номер полосы изображения. |
| `buf`, `size` | Выходной буфер и предел чтения в байтах. Encoded декодирует полосу, Raw возвращает сохранённые байты. |

- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3179)
- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3332)

<a id="family-read-lines"></a>
### Строки и входные буферы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `buf`, `row`, `sample` | Буфер одной декодированной строки, её номер и номер цветовой плоскости. Ёмкость строки рассчитывается через TIFFScanlineSize. |
| `bp`, `size` | Рабочий входной буфер TIFF и его ёмкость в байтах. |
| `strile`, `inbuf`, `insize`, `outbuf`, `outsize` | Номер полосы/плитки, её входные закодированные байты и выходной буфер декодирования; оба размера задаются в байтах. |

- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2567)
- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3076)
- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3088)
- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3126)
- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3209)
- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3362)

<a id="family-read-directory"></a>
### Выбор каталога для чтения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `diroff` | Смещение каталога в файле в байтах. Обычный TIFFReadDirectory переходит к следующему каталогу. |
| `infoarray` | Описание допустимых тегов пользовательского каталога. |

- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3140)
- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3154)
- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3166)
- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3226)

<a id="family-read-chromaticity"></a>
### Декодирование цветности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Выходные координаты цветности u′ и v′. |
| `arg3` | Упакованный индекс цветности для декодирования. |

- [`image\tiff\uv_decode`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4242)

<a id="purpose-write"></a>
## Запись изображений

Перед записью задайте размеры, тип отсчётов и организацию данных через теги. Затем записывайте строки, полосы или плитки выбранного представления и завершите каталог изображения.

<a id="family-write-tiles"></a>
### Запись плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `tile`; `x`, `y`, `z`, `s` | Номер плитки либо координаты и номер цветовой плоскости. |
| `data`, `cc`; `buf` | Входная память и число байтов. WriteEncodedTile сжимает исходные отсчёты, WriteRawTile записывает уже закодированные байты; WriteTile принимает полную плитку отсчётов. |

- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4102)
- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4132)
- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4162)

<a id="family-write-strips"></a>
### Запись полос

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strip` | Номер записываемой полосы. |
| `data`, `cc` | Входная память и число байтов. Encoded сжимает исходные отсчёты, Raw записывает готовые закодированные данные. |

- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4087)
- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4117)

<a id="family-write-lines"></a>
### Строки и выходные буферы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `buf`, `row`, `sample` | Входные отсчёты строки, номер строки и цветовой плоскости. |
| `bp`, `size` | Рабочий выходной буфер TIFF и его ёмкость в байтах. |

- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2705)
- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4034)
- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4147)

<a id="family-write-directory"></a>
### Запись каталога изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл с подготовленным текущим каталогом. |
| `TIFFWriteCustomDirectory`: `arg2` | Выходное место для смещения записанного каталога в файле. |

- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3421)
- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4062)
- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4075)

<a id="family-write-finish"></a>
### Проверка записи и сброс данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `off` | Новое смещение записи в файле в байтах. |
| `TIFFWriteCheck`: `arg1`, `arg2`, `arg3` | TIFF-файл, признак записи плитками и имя модуля для диагностического сообщения. |

- [`image\tiff\TIFFFlush`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2407)
- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2419)
- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3623)
- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4048)

<a id="family-write-chromaticity"></a>
### Кодирование цветности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Входные координаты цветности u′ и v′. |
| `arg3` | Режим квантования: SGILOGENCODE_NODITHER либо вариант с dithering. Метод возвращает упакованный индекс цветности. |

- [`image\tiff\uv_encode`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1745)

<a id="purpose-directories"></a>
## Каталоги, теги и метаданные

Каталог TIFF содержит теги одного изображения и ссылки на его данные. Переход между каталогами выбирает другое изображение; операции с тегами читают и меняют его размеры, формат и дополнительные свойства.

<a id="family-directories-tags"></a>
### Чтение и изменение тегов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFField*`: `arg1` | Описание одного поля TIFF; для TIFFFieldWithName/WithTag вместо него передаётся открытый TIFF-файл. |
| `TIFFFieldWithName`: `arg2`; `TIFFFieldWithTag`: `arg2` | Имя или числовой код искомого тега. |
| `TIFFFindField`: `arg1`, `arg2`, `arg3` | TIFF-файл, код тега и тип его данных. |
| `tif`, `tag`; `TIFFSetField`/`TIFFUnsetField`/`TIFFVSetField`: `arg1`, `arg2` | TIFF-файл и код читаемого, записываемого или удаляемого тега. |
| `varargs`, `ap`; `TIFFVSetField`: `arg3` | Дополнительные значения тега или список аргументов. Для Get передаются выходные адреса; для Set — значения. Число и типы определяются тегом. |
| `TIFFMergeFieldInfo`: `arg1`, `arg2`, `arg3` | TIFF-файл, массив описаний пользовательских тегов и число описаний. |
| `TIFFSetTagExtender`: `arg1` | Обработчик, добавляющий определения тегов при открытии TIFF. |
| `TIFFAccessTagMethods`/`TIFFGetTagList*`: `arg1`; `tag_index` | TIFF-файл; tag_index выбирает запись в списке дополнительных тегов. |
| `opts`, `warn_about_unknown_tags` | Настройки открытия и включение предупреждений о неизвестных тегах. |

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1809)
- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2223)
- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2235)
- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2247)
- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2259)
- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2283)
- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2295)
- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2307)
- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2319)
- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2332)
- [`image\tiff\TIFFFindField`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2393)
- [`image\tiff\TIFFGetField`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2503)
- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2517)
- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2657)
- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2669)
- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2813)
- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2953)
- [`image\tiff\TIFFSetField`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3521)
- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3587)
- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3883)
- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3896)
- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3910)
- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3924)
- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2271)
- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2345)

<a id="family-directories-directories"></a>
### Переходы и устройство каталогов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `TIFFSetDirectory`/`TIFFUnlinkDirectory`: `arg2` | Номер выбираемого/удаляемого каталога. |
| `TIFFSetSubDirectory`: `arg2` | Байтовое смещение выбираемого каталога. |
| `TIFFCreateCustomDirectory`: `arg2` | Описание тегов создаваемого пользовательского каталога. |
| `TIFFPrintDirectory`: `arg2`, `arg3` | Выходной поток и флаги состава печатаемой информации. |
| `strile`, `pbErr` | Номер полосы/плитки для запроса её смещения и выходной признак ошибки. |

- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1869)
- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1990)
- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2003)
- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2015)
- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2027)
- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2039)
- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2051)
- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2443)
- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2630)
- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2643)
- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2801)
- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3007)
- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3484)
- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3574)
- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3870)

<a id="family-directories-striles"></a>
### Таблицы полос и плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strile`, `pbErr` | Номер полосы/плитки и выходной признак ошибки при чтении её размера. Методы Defer/Force управляют моментом записи таблиц для данного TIFF. |

- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2138)
- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2431)
- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2603)
- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2616)

<a id="purpose-tiles"></a>
## Плитки, полосы и размеры

Полоса покрывает последовательные строки, плитка — прямоугольную область. Размеры буферов и номер части вычисляйте по текущим тегам изображения; варианты размера с суффиксом 64 возвращают 64-битную величину.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `x`, `y`, `z`, `s` | Координаты плитки и номер цветовой плоскости. |
| `TIFFComputeStrip`: `arg2`, `arg3` | Номер строки и цветовой плоскости для вычисления номера полосы. |
| `TIFFDefaultTileSize`: `arg2`, `arg3` | Изменяемые ширина и высота плитки: метод приводит предложенные размеры к подходящим значениям. |
| `request`, `nrows`, `strip` | Желаемый размер полосы в строках, число строк для расчёта объёма либо номер уже записанной полосы. Методы Size возвращают требуемое число байтов. |

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1853)
- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1960)
- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1974)
- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2063)
- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2075)
- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2087)
- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2111)
- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2124)
- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2591)
- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2827)
- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2839)
- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2851)
- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3100)
- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3113)
- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3433)
- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3445)
- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3636)
- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3648)
- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3660)
- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3810)
- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3822)
- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3834)
- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3846)
- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3938)
- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3951)
- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3964)
- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3977)

<a id="purpose-colors"></a>
## Цвета и преобразования

Цветовые помощники переводят отсчёты между представлениями TIFF: RGB, YCbCr, CIELab и LogL/LogLuv. Параметры преобразования должны соответствовать тегам и типу исходных отсчётов.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFCIELabToRGBInit`: `arg1`, `arg2`, `arg3` | Подготавливаемый контекст CIELab, описание дисплея и XYZ опорного белого. |
| `TIFFCIELabToXYZ`: `arg1`…`arg7` | Контекст; входные L, a, b; выходные X, Y, Z. |
| `TIFFXYZToRGB`: `arg1`…`arg7` | Контекст; входные X, Y, Z; выходные r, g, b. |
| `TIFFYCbCrToRGBInit`: `arg1`, `arg2`, `arg3` | Контекст YCbCr, коэффициенты яркости и опорные уровни чёрного/белого. |
| `TIFFYCbCrtoRGB`: `arg1`…`arg7` | Контекст; входные Y, Cb, Cr; выходные r, g, b. |
| `XYZtoRGB24`: `arg1`, `arg2` | Входной массив XYZ и выходной RGB из трёх байтов. |
| `TIFFRGBAImageBegin`: `arg1`…`arg4`; `TIFFRGBAImageOK`: `arg1`, `arg2` | Begin принимает контекст RGBA, TIFF-файл, флаг остановки при ошибке и буфер сообщения на 1024 байта. OK принимает TIFF-файл и такой же буфер сообщения. |
| `TIFFRGBAImageGet`: `arg1`…`arg4`; `TIFFRGBAImageEnd`: `arg1` | Get получает контекст, выходной массив пикселей, ширину и высоту. End завершает работу с контекстом. |
| `cp`, `dp`, `fp`, `lp`, `wp`, `tp`, `n`; `TIFFSwab*`: `arg1` | Изменяемая память и число элементов: ReverseBits обращает биты каждого байта; Swab меняет порядок байтов элементов, включая трёхбайтовые элементы у Triples. Одиночный Swab получает адрес одного значения. |
| `LogL10fromY`/`LogL16fromY`: `arg1`, `arg2`; `LogL*toY`: `arg1` | FromY принимает яркость Y и режим quantization/dithering; ToY принимает упакованное LogL-значение и возвращает яркость. |
| `LogLuv*fromXYZ`: `arg1`, `arg2`; `LogLuv*toXYZ`: `arg1`, `arg2` | FromXYZ принимает массив XYZ и режим quantization/dithering, возвращая упакованный цвет. ToXYZ принимает упакованный цвет и записывает выходной массив XYZ. |

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1821)
- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1835)
- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3021)
- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3036)
- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3048)
- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3063)
- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3408)
- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3672)
- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3685)
- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3698)
- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3711)
- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3724)
- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3737)
- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3750)
- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3762)
- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3774)
- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3786)
- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3798)
- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4179)
- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4197)
- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4211)
- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4229)
- [`image\tiff\LogL10fromY`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1711)
- [`image\tiff\LogL10toY`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1720)
- [`image\tiff\LogL16fromY`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1728)
- [`image\tiff\LogL16toY`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1737)
- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1757)
- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1770)
- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1783)
- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1796)

<a id="example-capi_a5bc24f63861b7ce"></a>
### Пример: `image\tiff\LogL10toY`

Зарезервированный нулевой отсчёт LogL10 преобразуется в нулевую яркость.

```lmx
Examples:
    usage:
        int: arg1 0
        return: double
        run:
            return: C99Direct_capi_a5bc24f63861b7ce\invoke(arg1 := arg1)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | `0` — Закодированный десятибитный отсчёт яркости. |

Условия примера:

- Требуется сборка с экспортом публичной вспомогательной функции LogLuv; конфигурация с доступом только к внутренней статической функции для этой привязки не подходит.

В проверке примера ожидается: `0.0`.

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx#L57)

<a id="purpose-resources"></a>
## Файлы, память и диагностика

Файл TIFF открывается обычным путём или через предоставленные методы ввода-вывода. Контекст хранит параметры обработки и диагностики; закройте его после завершения операций с изображениями.

<a id="family-resources-open"></a>
### Открытие, закрытие и настройка файла

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFOpen*`: `arg1`, `arg2`; `TIFFFdOpen*`: `arg1`, `arg2`, `arg3` | Open получает имя файла и режим, например r или w. FdOpen дополнительно получает первым аргументом открытый файловый дескриптор. W-варианты принимают имя в wchar_t. |
| `TIFFClientOpen*`: `arg1`…`arg10` | Имя, режим, данные клиента; затем обработчики read, write, seek, close, size, map и unmap. Данные клиента передаются этим обработчикам. |
| `tif`; `TIFFFileName`/`TIFFFileno`/`TIFFGetMode`/`TIFFClientdata`/`TIFFGetCloseProc`: `arg1` | Открытый TIFF-файл, который закрывается или чьи параметры запрашиваются. |
| `TIFFSetFileName`/`TIFFSetFileno`/`TIFFSetMode`/`TIFFSetClientdata`: `arg1`, `arg2` | TIFF-файл и новое имя, дескриптор, режим или значение данных клиента соответственно. |
| `TIFFGetClientInfo`: `arg1`, `arg2`; `TIFFSetClientInfo`: `arg1`, `arg2`, `arg3` | Get принимает TIFF-файл и ключ данных клиента. Set принимает TIFF-файл, сохраняемые данные и их ключ. |
| `opts`; `TIFFOpenOptionsFree`: `arg1` | Настройки открытия, используемые Ext-вариантами. Free освобождает объект настроек. |
| `handler`, `errorhandler_user_data`, `warnhandler_user_data` | Обработчик ошибки/предупреждения и данные, которые ему будут передаваться. |
| `max_single_mem_alloc`, `max_cumulated_mem_alloc` | Предел одной операции выделения памяти и суммарного выделения, в байтах. |

- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1881)
- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1893)
- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1914)
- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1936)
- [`image\tiff\TIFFClose`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L1948)
- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2194)
- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2208)
- [`image\tiff\TIFFFileName`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2357)
- [`image\tiff\TIFFFileno`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2369)
- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2467)
- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2480)
- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2555)
- [`image\tiff\TIFFOpen`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2863)
- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2876)
- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2890)
- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2901)
- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2913)
- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2927)
- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2940)
- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2966)
- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2980)
- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2993)
- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3457)
- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3471)
- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3535)
- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3548)
- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3561)

<a id="family-resources-diagnostics"></a>
### Диагностика и сведения о библиотеке

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFError`/`TIFFWarning`: `arg1`, `arg2`, `varargs` | Имя модуля, строка формата и аргументы сообщения. |
| `TIFFErrorExt*`/`TIFFWarningExt*`: `arg1`, `arg2`, `arg3`, `varargs` | Ext принимает данные клиента, ExtR — TIFF-файл; затем идут имя модуля, формат и аргументы сообщения. |
| `TIFFSetErrorHandler*`/`TIFFSetWarningHandler*`: `arg1` | Новый обработчик диагностических сообщений. Метод возвращает предыдущий обработчик. |
| `TIFFFindCODEC`/`TIFFIsCODECConfigured`: `arg1`; `TIFFRegisterCODEC`: `arg1`, `arg2`, `arg3` | Числовой код схемы сжатия; регистрация дополнительно принимает имя и метод инициализации codec. |
| `TIFFUnRegisterCODEC`: `arg1` | Описание ранее зарегистрированного codec. Запросы версии и списка codec не принимают аргументов. |

- [`image\tiff\TIFFError`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2150)
- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2164)
- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2179)
- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2381)
- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2492)
- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2694)
- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2753)
- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3394)
- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3497)
- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3509)
- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3599)
- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3611)
- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3858)
- [`image\tiff\TIFFWarning`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L3990)
- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4004)
- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L4019)

<a id="family-resources-format"></a>
### Представление отсчётов и порядок байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `TIFFDataWidth`: `arg1` | Тип TIFF-данных, ширина которого запрашивается в байтах. |
| `TIFFGetBitRevTable`: `arg1` | Выбор таблицы обращения порядка битов либо тождественной таблицы байтов. |

- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2099)
- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2455)
- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2543)
- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2717)
- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2729)
- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2741)
- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2765)
- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2789)

<a id="family-resources-file-access"></a>
### Операции доступа к файлу

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл, у которого запрашивается обработчик seek, map или unmap. |

- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2531)
- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2579)
- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3#L2682)

[Все группы операторов](../operators.ru.md)
