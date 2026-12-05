# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `filename`, `error_cb`, `error_data`, `fp`, `data`, `datalen`, `buffer`, `bufsize` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `version`, `media_box`, `crop_box`, `encryption`, `permissions`, `owner_password`, `user_password` | Версия PDF, размер страницы/область обрезки и параметры шифрования. Permissions задаёт разрешённые действия, пароли относятся к владельцу и читателю документа. |

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L607) — Сбросить текущую ошибку PDF.
- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L619) — Создать объект PDF с заданной шириной и высотой страницы.
- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L633) — Удалить объект PDF и освободить всю связанную память.
- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L645) — Получить сообщение об ошибке после неудачной операции.
- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L701) — Сохранить документ PDF под указанным именем файла.
- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L714) — Сохранить документ PDF через указанный FILE.
- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3553)
- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3571)
- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3583)
- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3600)
- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3655)
- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3670)
- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3717)
- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3730)
- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3743)
- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3756)
- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3800)
- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3818)
- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3831)
- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3843)
- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3855)
- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3867)
- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3879)
- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3891)
- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3903)
- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3915)
- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3927)
- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3939)
- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3963)
- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3989)
- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4002)
- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4014)
- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4026)
- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4038)
- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4050)
- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4066)
- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4079)
- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4092)
- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4105)
- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4118)
- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4131)
- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4144)
- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4160)
- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4173)
- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4222)
- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4234)
- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4247)
- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4260)
- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4272)
- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4284)
- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4296)
- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4308)
- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4320)
- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4332)
- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4344)
- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4356)

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L1971)
- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L1984)
- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L1998)
- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2011)
- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2024)
- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2037)
- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2050)
- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2063)
- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2089)
- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2102)
- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2193)
- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2206)
- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2220)
- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2233)
- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2246)
- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2259)
- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2272)
- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2285)
- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2323)
- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2336)
- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3162)
- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3175)
- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3188)
- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3200)
- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3213)
- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3227)
- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3240)
- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3253)
- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3266)
- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3279)
- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3292)
- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3304)
- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3317)
- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3357)
- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3370)
- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3384)
- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3398)
- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3413)
- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3427)
- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3441)
- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3455)
- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3469)
- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3482)
- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3496)

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4450)
- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4462)
- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4475)
- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4489)
- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4503)
- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4530)
- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4543)
- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4557)

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L324) — Добавить кубическую кривую Безье в документ.
- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L365) — Добавить эллипс в документ.
- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L478) — Добавить контур многоугольника в документ.
- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L496) — Добавить квадратичную кривую Безье в документ.
- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2349)
- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2393)
- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2431)
- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2457)
- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2471)
- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2603)
- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2615)
- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2727)
- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2779)

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4598)
- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4613)
- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4629)
- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4641)
- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4653)
- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4666)
- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4691)
- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4703)
- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4715)
- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4730)
- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4742)
- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4790)
- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4802)
- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4814)
- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4826)
- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4838)
- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4875)

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L595) — Добавить новую страницу в заданный PDF.
- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L674) — Получить высоту документа PDF.
- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L686) — Изменить ширину и высоту заданной страницы.
- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L740) — Получить ширину документа PDF.
- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2298)
- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2444)
- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3774)
- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3951)
- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3976)
- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4369)
- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4424)
- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4436)
- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4679)
- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4850)
- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4863)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L556) — Добавить текстовую строку в документ.
- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L574) — Добавить текст в документ с переносом слишком длинных строк.
- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L658) — Вычислить ширину заданной строки в текущем шрифте.
- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L727) — Задать шрифт текстовых объектов.
- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2076)
- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2310)
- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2877)
- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2890)
- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2904)
- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2917)
- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2930)
- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2943)
- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2956)
- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2969)
- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2994)
- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3006)
- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3018)
- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3032)
- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3046)
- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3060)
- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3072)
- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3088)
- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3105)
- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3117)
- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3131)
- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3147)
- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3344)
- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3524)
- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3538)
- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3613)
- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3626)
- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3641)
- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3787)
- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4396)
- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4517)
- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4571)
- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4584)
- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4754)
- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4766)
- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4778)

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L270) — Добавить штрихкод в документ.
- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L305) — Добавить окружность в документ.
- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L347) — Добавить произвольный контур в документ.
- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L385) — Добавить закрашенный многоугольник в документ.
- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L403) — Добавить закрашенный прямоугольник в документ.
- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L459) — Добавить линию в документ.
- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L517) — Добавить контур прямоугольника в документ.
- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L536) — Добавить в документ изображение из буфера RGB с 24 битами на пиксель.
- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2114)
- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2127)
- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2143)
- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2157)
- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2179)
- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2363)
- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2405)
- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2418)
- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2485)
- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2497)
- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2515)
- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2531)
- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2547)
- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2559)
- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2573)
- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2587)
- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2627)
- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2642)
- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2658)
- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2671)
- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2686)
- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2699)
- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2714)
- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2740)
- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2753)
- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2766)
- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2792)
- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2808)
- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2821)
- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2836)
- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2849)
- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2864)
- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2982)
- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3330)
- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3510)
- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4382)

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L422) — Добавить изображение из данных в документ.
- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L441) — Добавить изображение из файла в документ.
- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2376)
- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3684)
- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3703)
- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4186)
- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4198)
- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4210)
- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4410)

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L290) — Добавить закладку в документ.

[Все группы операторов](../operators.ru.md)
