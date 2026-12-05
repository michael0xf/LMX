# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\pdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L109803) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L110520) | Чтение и запись PDF. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `filename`, `error_cb`, `error_data`, `fp`, `data`, `datalen`, `buffer`, `bufsize` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `version`, `media_box`, `crop_box`, `encryption`, `permissions`, `owner_password`, `user_password` | Версия PDF, размер страницы/область обрезки и параметры шифрования. Permissions задаёт разрешённые действия, пароли относятся к владельцу и читателю документа. |

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L114719) — Сбросить текущую ошибку PDF.
- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L114720) — Создать объект PDF с заданной шириной и высотой страницы.
- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L114721) — Удалить объект PDF и освободить всю связанную память.
- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L114722) — Получить сообщение об ошибке после неудачной операции.
- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L114726) — Сохранить документ PDF под указанным именем файла.
- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L114727) — Сохранить документ PDF через указанный FILE.
- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L114846)
- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L114847)
- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L114848)
- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L114849)
- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L114853)
- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L114854)
- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L114857)
- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L114858)
- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L114859)
- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L114860)
- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L114863)
- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L114864)
- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L114865)
- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L114866)
- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L114867)
- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L114868)
- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L114869)
- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L114870)
- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L114871)
- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L114872)
- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L114873)
- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L114874)
- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L114876)
- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L114878)
- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L114879)
- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L114880)
- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L114881)
- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L114882)
- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L114883)
- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L114884)
- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L114885)
- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L114886)
- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L114887)
- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L114888)
- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L114889)
- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L114890)
- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L114891)
- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L114892)
- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L114896)
- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L114897)
- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L114898)
- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L114899)
- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L114900)
- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L114901)
- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L114902)
- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L114903)
- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L114904)
- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L114905)
- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L114906)
- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L114907)

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L114730)
- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L114731)
- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L114732)
- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L114733)
- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L114734)
- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L114735)
- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L114736)
- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L114737)
- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L114739)
- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L114740)
- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L114746)
- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L114747)
- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L114748)
- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L114749)
- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L114750)
- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L114751)
- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L114752)
- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L114753)
- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L114756)
- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L114757)
- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L114817)
- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L114818)
- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L114819)
- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L114820)
- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L114821)
- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L114822)
- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L114823)
- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L114824)
- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L114825)
- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L114826)
- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L114827)
- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L114828)
- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L114829)
- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L114832)
- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L114833)
- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L114834)
- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L114835)
- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L114836)
- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L114837)
- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L114838)
- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L114839)
- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L114840)
- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L114841)
- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L114842)

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L114914)
- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L114915)
- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L114916)
- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L114917)
- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/document.lm2#L114918)
- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L114920)
- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L114921)
- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L114922)

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L114704) — Добавить кубическую кривую Безье в документ.
- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L114706) — Добавить эллипс в документ.
- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L114712) — Добавить контур многоугольника в документ.
- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L114713) — Добавить квадратичную кривую Безье в документ.
- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L114758)
- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L114761)
- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L114764)
- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L114766)
- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L114767)
- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L114776)
- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L114777)
- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L114785)
- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L114789)

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L114925)
- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L114926)
- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L114927)
- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L114928)
- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L114929)
- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L114930)
- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L114932)
- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L114933)
- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L114934)
- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L114935)
- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L114936)
- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L114940)
- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L114941)
- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L114942)
- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L114943)
- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L114944)
- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L114947)

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L114718) — Добавить новую страницу в заданный PDF.
- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L114724) — Получить высоту документа PDF.
- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L114725) — Изменить ширину и высоту заданной страницы.
- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L114729) — Получить ширину документа PDF.
- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L114754)
- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L114765)
- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L114861)
- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L114875)
- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L114877)
- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L114908)
- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L114912)
- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L114913)
- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L114931)
- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L114945)
- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L114946)

<a id="example-capi_69504dbf1022ce9e"></a>
### Пример: `document\pdf\pdf_width`

Чтение заданной ширины ещё не сохранённого документа размером 300 × 200 пунктов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\pdf\pdfgen\prepared\pdf_width(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pdf` | Живой `pdf_doc`, успешно созданный с шириной 300.0 и высотой 200.0 пунктов. Выходной файл не открывается. |

Условия примера:

- Документ должен жить до завершения запроса; затем освободите его через `pdf_destroy`.

В проверке примера ожидается: `300.0`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L62)

<a id="example-capi_98004f45defe6c26"></a>
### Пример: `document\pdf\pdfioArrayGetSize`

Подсчёт двух числовых значений в PDF-массиве.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\pdf\pdfio\prepared\pdfioArrayGetSize(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | `pdfio_array_t`, созданный в живом `pdfio_file_t`, принадлежащем примеру, после двух успешных `pdfioArrayAppendNumber` для 1 и 2. |

Условия примера:

- Используйте изолированный выход в памяти или временный файл. Перед запросом чтения проверьте успешность обоих добавлений.
- Массив принадлежит своему файлу PDFio. Файл должен оставаться открытым до завершения вызова; после проверки освободите его средствами PDFio.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L63)

<a id="purpose-text"></a>
## Текст и шрифты

Для текста выбирают шрифт, размер и параметры размещения, затем записывают строки. Измерение ширины помогает выравниванию и переносу; кодировка строки определяется выбранным текстовым интерфейсом.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L114716) — Добавить текстовую строку в документ.
- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L114717) — Добавить текст в документ с переносом слишком длинных строк.
- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L114723) — Вычислить ширину заданной строки в текущем шрифте.
- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L114728) — Задать шрифт текстовых объектов.
- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L114738)
- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L114755)
- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L114796)
- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L114797)
- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L114798)
- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L114799)
- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L114800)
- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L114801)
- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L114802)
- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L114803)
- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L114805)
- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L114806)
- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L114807)
- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L114808)
- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L114809)
- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L114810)
- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L114811)
- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/document.lm2#L114812)
- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L114813)
- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L114814)
- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L114815)
- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/document.lm2#L114816)
- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L114831)
- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L114844)
- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/document.lm2#L114845)
- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L114850)
- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L114851)
- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L114852)
- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L114862)
- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L114910)
- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L114919)
- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L114923)
- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/document.lm2#L114924)
- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L114937)
- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L114938)
- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L114939)

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L114701) — Добавить штрихкод в документ.
- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L114703) — Добавить окружность в документ.
- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L114705) — Добавить произвольный контур в документ.
- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L114707) — Добавить закрашенный многоугольник в документ.
- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L114708) — Добавить закрашенный прямоугольник в документ.
- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L114711) — Добавить линию в документ.
- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L114714) — Добавить контур прямоугольника в документ.
- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L114715) — Добавить в документ изображение из буфера RGB с 24 битами на пиксель.
- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L114741)
- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L114742)
- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L114743)
- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L114744)
- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L114745)
- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L114759)
- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L114762)
- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L114763)
- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L114768)
- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L114769)
- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L114770)
- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L114771)
- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L114772)
- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L114773)
- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L114774)
- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L114775)
- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L114778)
- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L114779)
- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L114780)
- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L114781)
- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L114782)
- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L114783)
- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L114784)
- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L114786)
- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L114787)
- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L114788)
- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L114790)
- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L114791)
- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L114792)
- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L114793)
- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L114794)
- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L114795)
- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L114804)
- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L114830)
- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L114843)
- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L114909)

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L114709) — Добавить изображение из данных в документ.
- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L114710) — Добавить изображение из файла в документ.
- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L114760)
- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L114855)
- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L114856)
- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L114893)
- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L114894)
- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L114895)
- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L114911)

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L114702) — Добавить закладку в документ.

[Все группы операторов](../operators.ru.md)
