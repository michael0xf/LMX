# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Группа: `document\pdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_pdfgen.lm3) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3) | Чтение и запись PDF. |

## Содержание

- [Документы, метаданные и сохранение](#purpose-document)
- [Страницы и размеры](#purpose-pages)
- [Текст и шрифты](#purpose-text)
- [Графика и цвета](#purpose-drawing)
- [Изображения](#purpose-images)
- [Ссылки, аннотации и навигация](#purpose-links)

<a id="purpose-document"></a>
## Документы, метаданные и сохранение

Документ PDF владеет страницами, объектами и ресурсами. Словари и массивы описывают его структуру, потоки содержат байты; сохранение и освобождение документа выполняются отдельными операциями.

### Документ, файл и объекты

- `document\pdf\pdf_clear_err` — Сбросить текущую ошибку PDF.
- `document\pdf\pdf_create` — Создать объект PDF с заданной шириной и высотой страницы.
- `document\pdf\pdf_destroy` — Удалить объект PDF и освободить всю связанную память.
- `document\pdf\pdf_get_err` — Получить сообщение об ошибке после неудачной операции.
- `document\pdf\pdf_save` — Сохранить документ PDF под указанным именем файла.
- `document\pdf\pdf_save_file` — Сохранить документ PDF через указанный FILE.
- `document\pdf\pdfioFileAddOutputIntent`
- `document\pdf\pdfioFileClose`
- `document\pdf\pdfioFileCreate`
- `document\pdf\pdfioFileCreateArrayObj`
- `document\pdf\pdfioFileCreateICCObjFromData`
- `document\pdf\pdfioFileCreateICCObjFromFile`
- `document\pdf\pdfioFileCreateNameObj`
- `document\pdf\pdfioFileCreateNumberObj`
- `document\pdf\pdfioFileCreateObj`
- `document\pdf\pdfioFileCreateOutput`
- `document\pdf\pdfioFileCreateTemporary`
- `document\pdf\pdfioFileFindObj`
- `document\pdf\pdfioFileGetAuthor`
- `document\pdf\pdfioFileGetCatalog`
- `document\pdf\pdfioFileGetCreationDate`
- `document\pdf\pdfioFileGetCreator`
- `document\pdf\pdfioFileGetID`
- `document\pdf\pdfioFileGetKeywords`
- `document\pdf\pdfioFileGetLanguage`
- `document\pdf\pdfioFileGetModificationDate`
- `document\pdf\pdfioFileGetName`
- `document\pdf\pdfioFileGetNumObjs`
- `document\pdf\pdfioFileGetObj`
- `document\pdf\pdfioFileGetPermissions`
- `document\pdf\pdfioFileGetProducer`
- `document\pdf\pdfioFileGetSubject`
- `document\pdf\pdfioFileGetTitle`
- `document\pdf\pdfioFileGetVersion`
- `document\pdf\pdfioFileOpen`
- `document\pdf\pdfioFileSetAuthor`
- `document\pdf\pdfioFileSetCreationDate`
- `document\pdf\pdfioFileSetCreator`
- `document\pdf\pdfioFileSetKeywords`
- `document\pdf\pdfioFileSetLanguage`
- `document\pdf\pdfioFileSetModificationDate`
- `document\pdf\pdfioFileSetPermissions`
- `document\pdf\pdfioFileSetSubject`
- `document\pdf\pdfioFileSetTitle`
- `document\pdf\pdfioObjClose`
- `document\pdf\pdfioObjCopy`
- `document\pdf\pdfioObjCreateStream`
- `document\pdf\pdfioObjGetArray`
- `document\pdf\pdfioObjGetDict`
- `document\pdf\pdfioObjGetGeneration`
- `document\pdf\pdfioObjGetLength`
- `document\pdf\pdfioObjGetName`
- `document\pdf\pdfioObjGetNumber`
- `document\pdf\pdfioObjGetSubtype`
- `document\pdf\pdfioObjGetType`
- `document\pdf\pdfioObjOpenStream`

### Словари и массивы PDF

- `document\pdf\pdfioArrayAppendArray`
- `document\pdf\pdfioArrayAppendBinary`
- `document\pdf\pdfioArrayAppendBoolean`
- `document\pdf\pdfioArrayAppendDate`
- `document\pdf\pdfioArrayAppendDict`
- `document\pdf\pdfioArrayAppendName`
- `document\pdf\pdfioArrayAppendNumber`
- `document\pdf\pdfioArrayAppendObj`
- `document\pdf\pdfioArrayCopy`
- `document\pdf\pdfioArrayCreate`
- `document\pdf\pdfioArrayGetArray`
- `document\pdf\pdfioArrayGetBinary`
- `document\pdf\pdfioArrayGetBoolean`
- `document\pdf\pdfioArrayGetDate`
- `document\pdf\pdfioArrayGetDict`
- `document\pdf\pdfioArrayGetName`
- `document\pdf\pdfioArrayGetNumber`
- `document\pdf\pdfioArrayGetObj`
- `document\pdf\pdfioArrayGetType`
- `document\pdf\pdfioArrayRemove`
- `document\pdf\pdfioDictClear`
- `document\pdf\pdfioDictCopy`
- `document\pdf\pdfioDictCreate`
- `document\pdf\pdfioDictGetArray`
- `document\pdf\pdfioDictGetBinary`
- `document\pdf\pdfioDictGetBoolean`
- `document\pdf\pdfioDictGetDate`
- `document\pdf\pdfioDictGetDict`
- `document\pdf\pdfioDictGetKey`
- `document\pdf\pdfioDictGetName`
- `document\pdf\pdfioDictGetNumPairs`
- `document\pdf\pdfioDictGetNumber`
- `document\pdf\pdfioDictGetObj`
- `document\pdf\pdfioDictGetType`
- `document\pdf\pdfioDictIterateKeys`
- `document\pdf\pdfioDictSetArray`
- `document\pdf\pdfioDictSetBinary`
- `document\pdf\pdfioDictSetBoolean`
- `document\pdf\pdfioDictSetDate`
- `document\pdf\pdfioDictSetDict`
- `document\pdf\pdfioDictSetName`
- `document\pdf\pdfioDictSetNull`
- `document\pdf\pdfioDictSetNumber`
- `document\pdf\pdfioDictSetObj`

### Потоки содержимого

- `document\pdf\pdfioStreamClose`
- `document\pdf\pdfioStreamConsume`
- `document\pdf\pdfioStreamGetToken`
- `document\pdf\pdfioStreamPeek`
- `document\pdf\pdfioStreamPrintf`
- `document\pdf\pdfioStreamPuts`
- `document\pdf\pdfioStreamRead`
- `document\pdf\pdfioStreamWrite`

### Геометрия и состояние содержимого

- `document\pdf\pdf_add_cubic_bezier` — Добавить кубическую кривую Безье в документ.
- `document\pdf\pdf_add_ellipse` — Добавить эллипс в документ.
- `document\pdf\pdf_add_polygon` — Добавить контур многоугольника в документ.
- `document\pdf\pdf_add_quadratic_bezier` — Добавить квадратичную кривую Безье в документ.
- `document\pdf\pdfioContentBeginMarked`
- `document\pdf\pdfioContentEndMarked`
- `document\pdf\pdfioContentMatrixConcat`
- `document\pdf\pdfioContentMatrixScale`
- `document\pdf\pdfioContentMatrixTranslate`
- `document\pdf\pdfioContentRestore`
- `document\pdf\pdfioContentSave`
- `document\pdf\pdfioContentSetFlatness`
- `document\pdf\pdfioContentSetMiterLimit`

### Шрифты и вспомогательные данные

- `document\pdf\ttfCreate`
- `document\pdf\ttfCreateData`
- `document\pdf\ttfDelete`
- `document\pdf\ttfGetAscent`
- `document\pdf\ttfGetBounds`
- `document\pdf\ttfGetCMap`
- `document\pdf\ttfGetCopyright`
- `document\pdf\ttfGetDescent`
- `document\pdf\ttfGetExtents`
- `document\pdf\ttfGetFamily`
- `document\pdf\ttfGetItalicAngle`
- `document\pdf\ttfGetPostScriptName`
- `document\pdf\ttfGetStretch`
- `document\pdf\ttfGetStyle`
- `document\pdf\ttfGetVersion`
- `document\pdf\ttfGetWeight`
- `document\pdf\ttfIsFixedPitch`

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

- `document\pdf\pdf_append_page` — Добавить новую страницу в заданный PDF.
- `document\pdf\pdf_height` — Получить высоту документа PDF.
- `document\pdf\pdf_page_set_size` — Изменить ширину и высоту заданной страницы.
- `document\pdf\pdf_width` — Получить ширину документа PDF.
- `document\pdf\pdfioArrayGetSize`
- `document\pdf\pdfioContentMatrixRotate`
- `document\pdf\pdfioFileCreatePage`
- `document\pdf\pdfioFileGetNumPages`
- `document\pdf\pdfioFileGetPage`
- `document\pdf\pdfioPageCopy`
- `document\pdf\pdfioPageGetNumStreams`
- `document\pdf\pdfioPageOpenStream`
- `document\pdf\ttfGetCapHeight`
- `document\pdf\ttfGetWidth`
- `document\pdf\ttfGetXHeight`

<a id="example-capi_69504dbf1022ce9e"></a>
### Пример: `document\pdf\pdf_width`

Чтение заданной ширины ещё не сохранённого документа размером 300 × 200 пунктов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_pdfgen\capi_69504dbf1022ce9e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pdf` | Живой `pdf_doc`, успешно созданный с шириной 300.0 и высотой 200.0 пунктов. Выходной файл не открывается. |

Условия примера:

- Документ должен жить до завершения запроса; затем освободите его через `pdf_destroy`.

В проверке примера ожидается: `300.0`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L61)

<a id="example-capi_98004f45defe6c26"></a>
### Пример: `document\pdf\pdfioArrayGetSize`

Подсчёт двух числовых значений в PDF-массиве.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_pdf_extra_pdfio\capi_98004f45defe6c26(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | `pdfio_array_t`, созданный в живом `pdfio_file_t`, принадлежащем примеру, после двух успешных `pdfioArrayAppendNumber` для 1 и 2. |

Условия примера:

- Используйте изолированный выход в памяти или временный файл. Перед запросом чтения проверьте успешность обоих добавлений.
- Массив принадлежит своему файлу PDFio. Файл должен оставаться открытым до завершения вызова; после проверки освободите его средствами PDFio.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L62)

<a id="purpose-text"></a>
## Текст и шрифты

Для текста выбирают шрифт, размер и параметры размещения, затем записывают строки. Измерение ширины помогает выравниванию и переносу; кодировка строки определяется выбранным текстовым интерфейсом.

- `document\pdf\pdf_add_text` — Добавить текстовую строку в документ.
- `document\pdf\pdf_add_text_wrap` — Добавить текст в документ с переносом слишком длинных строк.
- `document\pdf\pdf_get_font_text_width` — Вычислить ширину заданной строки в текущем шрифте.
- `document\pdf\pdf_set_font` — Задать шрифт текстовых объектов.
- `document\pdf\pdfioArrayAppendString`
- `document\pdf\pdfioArrayGetString`
- `document\pdf\pdfioContentSetTextCharacterSpacing`
- `document\pdf\pdfioContentSetTextFont`
- `document\pdf\pdfioContentSetTextLeading`
- `document\pdf\pdfioContentSetTextMatrix`
- `document\pdf\pdfioContentSetTextRenderingMode`
- `document\pdf\pdfioContentSetTextRise`
- `document\pdf\pdfioContentSetTextWordSpacing`
- `document\pdf\pdfioContentSetTextXScaling`
- `document\pdf\pdfioContentTextBegin`
- `document\pdf\pdfioContentTextEnd`
- `document\pdf\pdfioContentTextMeasure`
- `document\pdf\pdfioContentTextMoveLine`
- `document\pdf\pdfioContentTextMoveTo`
- `document\pdf\pdfioContentTextNewLine`
- `document\pdf\pdfioContentTextNewLineShow`
- `document\pdf\pdfioContentTextNewLineShowf`
- `document\pdf\pdfioContentTextNextLine`
- `document\pdf\pdfioContentTextShow`
- `document\pdf\pdfioContentTextShowJustified`
- `document\pdf\pdfioContentTextShowf`
- `document\pdf\pdfioDictGetString`
- `document\pdf\pdfioDictSetString`
- `document\pdf\pdfioDictSetStringf`
- `document\pdf\pdfioFileCreateFontObjFromBase`
- `document\pdf\pdfioFileCreateFontObjFromData`
- `document\pdf\pdfioFileCreateFontObjFromFile`
- `document\pdf\pdfioFileCreateStringObj`
- `document\pdf\pdfioPageDictAddFont`
- `document\pdf\pdfioStreamPutChar`
- `document\pdf\pdfioStringCreate`
- `document\pdf\pdfioStringCreatef`
- `document\pdf\ttfGetMaxChar`
- `document\pdf\ttfGetMinChar`
- `document\pdf\ttfGetNumFonts`

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

- `document\pdf\pdf_add_barcode` — Добавить штрихкод в документ.
- `document\pdf\pdf_add_circle` — Добавить окружность в документ.
- `document\pdf\pdf_add_custom_path` — Добавить произвольный контур в документ.
- `document\pdf\pdf_add_filled_polygon` — Добавить закрашенный многоугольник в документ.
- `document\pdf\pdf_add_filled_rectangle` — Добавить закрашенный прямоугольник в документ.
- `document\pdf\pdf_add_line` — Добавить линию в документ.
- `document\pdf\pdf_add_rectangle` — Добавить контур прямоугольника в документ.
- `document\pdf\pdf_add_rgb24` — Добавить в документ изображение из буфера RGB с 24 битами на пиксель.
- `document\pdf\pdfioArrayCreateColorFromICCObj`
- `document\pdf\pdfioArrayCreateColorFromMatrix`
- `document\pdf\pdfioArrayCreateColorFromPalette`
- `document\pdf\pdfioArrayCreateColorFromPrimaries`
- `document\pdf\pdfioArrayCreateColorFromStandard`
- `document\pdf\pdfioContentClip`
- `document\pdf\pdfioContentFill`
- `document\pdf\pdfioContentFillAndStroke`
- `document\pdf\pdfioContentPathClose`
- `document\pdf\pdfioContentPathCurve`
- `document\pdf\pdfioContentPathCurve13`
- `document\pdf\pdfioContentPathCurve23`
- `document\pdf\pdfioContentPathEnd`
- `document\pdf\pdfioContentPathLineTo`
- `document\pdf\pdfioContentPathMoveTo`
- `document\pdf\pdfioContentPathRect`
- `document\pdf\pdfioContentSetDashPattern`
- `document\pdf\pdfioContentSetFillColorDeviceCMYK`
- `document\pdf\pdfioContentSetFillColorDeviceGray`
- `document\pdf\pdfioContentSetFillColorDeviceRGB`
- `document\pdf\pdfioContentSetFillColorGray`
- `document\pdf\pdfioContentSetFillColorRGB`
- `document\pdf\pdfioContentSetFillColorSpace`
- `document\pdf\pdfioContentSetLineCap`
- `document\pdf\pdfioContentSetLineJoin`
- `document\pdf\pdfioContentSetLineWidth`
- `document\pdf\pdfioContentSetStrokeColorDeviceCMYK`
- `document\pdf\pdfioContentSetStrokeColorDeviceGray`
- `document\pdf\pdfioContentSetStrokeColorDeviceRGB`
- `document\pdf\pdfioContentSetStrokeColorGray`
- `document\pdf\pdfioContentSetStrokeColorRGB`
- `document\pdf\pdfioContentSetStrokeColorSpace`
- `document\pdf\pdfioContentStroke`
- `document\pdf\pdfioDictGetRect`
- `document\pdf\pdfioDictSetRect`
- `document\pdf\pdfioPageDictAddColorSpace`

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

- `document\pdf\pdf_add_image_data` — Добавить изображение из данных в документ.
- `document\pdf\pdf_add_image_file` — Добавить изображение из файла в документ.
- `document\pdf\pdfioContentDrawImage`
- `document\pdf\pdfioFileCreateImageObjFromData`
- `document\pdf\pdfioFileCreateImageObjFromFile`
- `document\pdf\pdfioImageGetBytesPerLine`
- `document\pdf\pdfioImageGetHeight`
- `document\pdf\pdfioImageGetWidth`
- `document\pdf\pdfioPageDictAddImage`

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

- `document\pdf\pdf_add_bookmark` — Добавить закладку в документ.

[Все группы операторов](../operators.ru.md)
