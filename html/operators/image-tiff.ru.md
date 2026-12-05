# Изображения TIFF

Изображения TIFF — библиотека LibTIFF.

[Все группы операторов](../operators.ru.md)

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

- `image\tiff\TIFFReadRGBAImage`
- `image\tiff\TIFFReadRGBAImageOriented`
- `image\tiff\TIFFReadRGBAStrip`
- `image\tiff\TIFFReadRGBAStripExt`
- `image\tiff\TIFFReadRGBATile`
- `image\tiff\TIFFReadRGBATileExt`

<a id="family-read-tiles"></a>
### Чтение плиток

- `image\tiff\TIFFIsTiled`
- `image\tiff\TIFFReadEncodedTile`
- `image\tiff\TIFFReadRawTile`
- `image\tiff\TIFFReadTile`

<a id="family-read-strips"></a>
### Чтение полос

- `image\tiff\TIFFReadEncodedStrip`
- `image\tiff\TIFFReadRawStrip`

<a id="family-read-lines"></a>
### Строки и входные буферы

- `image\tiff\TIFFGetReadProc`
- `image\tiff\TIFFRasterScanlineSize`
- `image\tiff\TIFFRasterScanlineSize64`
- `image\tiff\TIFFReadBufferSetup`
- `image\tiff\TIFFReadFromUserBuffer`
- `image\tiff\TIFFReadScanline`

<a id="family-read-directory"></a>
### Выбор каталога для чтения

- `image\tiff\TIFFReadCustomDirectory`
- `image\tiff\TIFFReadDirectory`
- `image\tiff\TIFFReadEXIFDirectory`
- `image\tiff\TIFFReadGPSDirectory`

<a id="family-read-chromaticity"></a>
### Декодирование цветности

- `image\tiff\uv_decode`

<a id="purpose-write"></a>
## Запись изображений

Перед записью задайте размеры, тип отсчётов и организацию данных через теги. Затем записывайте строки, полосы или плитки выбранного представления и завершите каталог изображения.

<a id="family-write-tiles"></a>
### Запись плиток

- `image\tiff\TIFFWriteEncodedTile`
- `image\tiff\TIFFWriteRawTile`
- `image\tiff\TIFFWriteTile`

<a id="family-write-strips"></a>
### Запись полос

- `image\tiff\TIFFWriteEncodedStrip`
- `image\tiff\TIFFWriteRawStrip`

<a id="family-write-lines"></a>
### Строки и выходные буферы

- `image\tiff\TIFFGetWriteProc`
- `image\tiff\TIFFWriteBufferSetup`
- `image\tiff\TIFFWriteScanline`

<a id="family-write-directory"></a>
### Запись каталога изображения

- `image\tiff\TIFFRewriteDirectory`
- `image\tiff\TIFFWriteCustomDirectory`
- `image\tiff\TIFFWriteDirectory`

<a id="family-write-finish"></a>
### Проверка записи и сброс данных

- `image\tiff\TIFFFlush`
- `image\tiff\TIFFFlushData`
- `image\tiff\TIFFSetWriteOffset`
- `image\tiff\TIFFWriteCheck`

<a id="family-write-chromaticity"></a>
### Кодирование цветности

- `image\tiff\uv_encode`

<a id="purpose-directories"></a>
## Каталоги, теги и метаданные

Каталог TIFF содержит теги одного изображения и ссылки на его данные. Переход между каталогами выбирает другое изображение; операции с тегами читают и меняют его размеры, формат и дополнительные свойства.

<a id="family-directories-tags"></a>
### Чтение и изменение тегов

- `image\tiff\TIFFAccessTagMethods`
- `image\tiff\TIFFFieldDataType`
- `image\tiff\TIFFFieldIsAnonymous`
- `image\tiff\TIFFFieldName`
- `image\tiff\TIFFFieldPassCount`
- `image\tiff\TIFFFieldSetGetCountSize`
- `image\tiff\TIFFFieldSetGetSize`
- `image\tiff\TIFFFieldTag`
- `image\tiff\TIFFFieldWithName`
- `image\tiff\TIFFFieldWithTag`
- `image\tiff\TIFFFindField`
- `image\tiff\TIFFGetField`
- `image\tiff\TIFFGetFieldDefaulted`
- `image\tiff\TIFFGetTagListCount`
- `image\tiff\TIFFGetTagListEntry`
- `image\tiff\TIFFMergeFieldInfo`
- `image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`
- `image\tiff\TIFFSetField`
- `image\tiff\TIFFSetTagExtender`
- `image\tiff\TIFFUnsetField`
- `image\tiff\TIFFVGetField`
- `image\tiff\TIFFVGetFieldDefaulted`
- `image\tiff\TIFFVSetField`
- `image\tiff\TIFFFieldReadCount`
- `image\tiff\TIFFFieldWriteCount`

<a id="family-directories-directories"></a>
### Переходы и устройство каталогов

- `image\tiff\TIFFCheckpointDirectory`
- `image\tiff\TIFFCreateCustomDirectory`
- `image\tiff\TIFFCreateDirectory`
- `image\tiff\TIFFCreateEXIFDirectory`
- `image\tiff\TIFFCreateGPSDirectory`
- `image\tiff\TIFFCurrentDirOffset`
- `image\tiff\TIFFCurrentDirectory`
- `image\tiff\TIFFFreeDirectory`
- `image\tiff\TIFFGetStrileOffset`
- `image\tiff\TIFFGetStrileOffsetWithErr`
- `image\tiff\TIFFLastDirectory`
- `image\tiff\TIFFPrintDirectory`
- `image\tiff\TIFFSetDirectory`
- `image\tiff\TIFFSetSubDirectory`
- `image\tiff\TIFFUnlinkDirectory`

<a id="family-directories-striles"></a>
### Таблицы полос и плиток

- `image\tiff\TIFFDeferStrileArrayWriting`
- `image\tiff\TIFFForceStrileArrayWriting`
- `image\tiff\TIFFGetStrileByteCount`
- `image\tiff\TIFFGetStrileByteCountWithErr`

<a id="purpose-tiles"></a>
## Плитки, полосы и размеры

Полоса покрывает последовательные строки, плитка — прямоугольную область. Размеры буферов и номер части вычисляйте по текущим тегам изображения; варианты размера с суффиксом 64 возвращают 64-битную величину.

- `image\tiff\TIFFCheckTile`
- `image\tiff\TIFFComputeStrip`
- `image\tiff\TIFFComputeTile`
- `image\tiff\TIFFCurrentRow`
- `image\tiff\TIFFCurrentStrip`
- `image\tiff\TIFFCurrentTile`
- `image\tiff\TIFFDefaultStripSize`
- `image\tiff\TIFFDefaultTileSize`
- `image\tiff\TIFFGetSizeProc`
- `image\tiff\TIFFNumberOfDirectories`
- `image\tiff\TIFFNumberOfStrips`
- `image\tiff\TIFFNumberOfTiles`
- `image\tiff\TIFFRawStripSize`
- `image\tiff\TIFFRawStripSize64`
- `image\tiff\TIFFScanlineSize`
- `image\tiff\TIFFScanlineSize64`
- `image\tiff\TIFFSetupStrips`
- `image\tiff\TIFFStripSize`
- `image\tiff\TIFFStripSize64`
- `image\tiff\TIFFTileRowSize`
- `image\tiff\TIFFTileRowSize64`
- `image\tiff\TIFFTileSize`
- `image\tiff\TIFFTileSize64`
- `image\tiff\TIFFVStripSize`
- `image\tiff\TIFFVStripSize64`
- `image\tiff\TIFFVTileSize`
- `image\tiff\TIFFVTileSize64`

<a id="purpose-colors"></a>
## Цвета и преобразования

Цветовые помощники переводят отсчёты между представлениями TIFF: RGB, YCbCr, CIELab и LogL/LogLuv. Параметры преобразования должны соответствовать тегам и типу исходных отсчётов.

- `image\tiff\TIFFCIELabToRGBInit`
- `image\tiff\TIFFCIELabToXYZ`
- `image\tiff\TIFFRGBAImageBegin`
- `image\tiff\TIFFRGBAImageEnd`
- `image\tiff\TIFFRGBAImageGet`
- `image\tiff\TIFFRGBAImageOK`
- `image\tiff\TIFFReverseBits`
- `image\tiff\TIFFSwabArrayOfDouble`
- `image\tiff\TIFFSwabArrayOfFloat`
- `image\tiff\TIFFSwabArrayOfLong`
- `image\tiff\TIFFSwabArrayOfLong8`
- `image\tiff\TIFFSwabArrayOfShort`
- `image\tiff\TIFFSwabArrayOfTriples`
- `image\tiff\TIFFSwabDouble`
- `image\tiff\TIFFSwabFloat`
- `image\tiff\TIFFSwabLong`
- `image\tiff\TIFFSwabLong8`
- `image\tiff\TIFFSwabShort`
- `image\tiff\TIFFXYZToRGB`
- `image\tiff\TIFFYCbCrToRGBInit`
- `image\tiff\TIFFYCbCrtoRGB`
- `image\tiff\XYZtoRGB24`
- `image\tiff\LogL10fromY`
- `image\tiff\LogL10toY`
- `image\tiff\LogL16fromY`
- `image\tiff\LogL16toY`
- `image\tiff\LogLuv24fromXYZ`
- `image\tiff\LogLuv24toXYZ`
- `image\tiff\LogLuv32fromXYZ`
- `image\tiff\LogLuv32toXYZ`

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

- `image\tiff\TIFFCleanup`
- `image\tiff\TIFFClientOpen`
- `image\tiff\TIFFClientOpenExt`
- `image\tiff\TIFFClientdata`
- `image\tiff\TIFFClose`
- `image\tiff\TIFFFdOpen`
- `image\tiff\TIFFFdOpenExt`
- `image\tiff\TIFFFileName`
- `image\tiff\TIFFFileno`
- `image\tiff\TIFFGetClientInfo`
- `image\tiff\TIFFGetCloseProc`
- `image\tiff\TIFFGetMode`
- `image\tiff\TIFFOpen`
- `image\tiff\TIFFOpenExt`
- `image\tiff\TIFFOpenOptionsAlloc`
- `image\tiff\TIFFOpenOptionsFree`
- `image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`
- `image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`
- `image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`
- `image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`
- `image\tiff\TIFFOpenW`
- `image\tiff\TIFFOpenWExt`
- `image\tiff\TIFFSetClientInfo`
- `image\tiff\TIFFSetClientdata`
- `image\tiff\TIFFSetFileName`
- `image\tiff\TIFFSetFileno`
- `image\tiff\TIFFSetMode`

<a id="family-resources-diagnostics"></a>
### Диагностика и сведения о библиотеке

- `image\tiff\TIFFError`
- `image\tiff\TIFFErrorExt`
- `image\tiff\TIFFErrorExtR`
- `image\tiff\TIFFFindCODEC`
- `image\tiff\TIFFGetConfiguredCODECs`
- `image\tiff\TIFFGetVersion`
- `image\tiff\TIFFIsCODECConfigured`
- `image\tiff\TIFFRegisterCODEC`
- `image\tiff\TIFFSetErrorHandler`
- `image\tiff\TIFFSetErrorHandlerExt`
- `image\tiff\TIFFSetWarningHandler`
- `image\tiff\TIFFSetWarningHandlerExt`
- `image\tiff\TIFFUnRegisterCODEC`
- `image\tiff\TIFFWarning`
- `image\tiff\TIFFWarningExt`
- `image\tiff\TIFFWarningExtR`

<a id="family-resources-format"></a>
### Представление отсчётов и порядок байтов

- `image\tiff\TIFFDataWidth`
- `image\tiff\TIFFGetBitRevTable`
- `image\tiff\TIFFGetMaxCompressionRatio`
- `image\tiff\TIFFIsBigEndian`
- `image\tiff\TIFFIsBigTIFF`
- `image\tiff\TIFFIsByteSwapped`
- `image\tiff\TIFFIsMSB2LSB`
- `image\tiff\TIFFIsUpSampled`

<a id="family-resources-file-access"></a>
### Операции доступа к файлу

- `image\tiff\TIFFGetMapFileProc`
- `image\tiff\TIFFGetSeekProc`
- `image\tiff\TIFFGetUnmapFileProc`

[Все группы операторов](../operators.ru.md)
