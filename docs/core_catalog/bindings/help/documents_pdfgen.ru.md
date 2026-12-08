# documents:pdfgen — справка по методам

Закреплённая версия исходников: `0.1.0`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_2c32cb1db1b808a6"></a>
## `pdf_add_barcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ для добавления штрих-кода |
| `page` | `@struct_pdf_object` | Страница для добавления штрих-кода (NULL => последняя добавленная страница) |
| `code` | `int` | type добавляемого штрих-кода (PDF_BARCODE_xxx) |
| `x` | `float` | offset X для размещения штрих-кода |
| `y` | `float` | offset по оси Y для размещения штрих-кода |
| `width` | `float` | Ширина штрих-кода |
| `height` | `float` | Высота штрих-кода |
| `string` | `const_char_ptr` | Содержимое штрих-кода |
| `colour` | `uint32_t` | Цвет для рисования штрих-кода |

**Тип результата LMX:** `int`.

```c
int pdf_add_barcode ( struct pdf_doc * pdf , struct pdf_object * page , int code , float x , float y , float width , float height , const char * string , uint32_t colour )
```

Добавьте штрих-код в документ

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_barcode`](../document.lm2#L99928):**

```lm2
document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2237)

Источник: [pdfgen.h:507](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L507) · [pdfgen.h:520](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_barcode](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)


<a id="method-capi_03b8acb9845478f8"></a>
## `pdf_add_bookmark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ, к которому нужно добавить закладку |
| `page` | `@struct_pdf_object` | Страница для перехода к закладке (или NULL для последней добавленной страницы) |
| `parent` | `int` | ID ранее созданной закладки, которая является родительской для этой. -1, если это должна быть закладка верхнего уровня. |
| `name` | `const_char_ptr` | string для связи с закладкой |

**Тип результата LMX:** `int`.

```c
int pdf_add_bookmark ( struct pdf_doc * pdf , struct pdf_object * page , int parent , const char * name )
```

Добавить закладку в документ

**Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

**Форма вызова [`pdf_add_bookmark`](../document.lm2#L99900):**

```lm2
document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1179)

Источник: [pdfgen.h:486](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L486) · [pdfgen.h:496](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_bookmark](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)


<a id="method-capi_b30090617c8d9753"></a>
## `pdf_add_circle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset X центра круга |
| `y` | `float` | offset Y от центра круга |
| `radius` | `float` | Радиус круга |
| `width` | `float` | Ширина обводки контура круга |
| `colour` | `uint32_t` | Цвет для рисования контура круга |
| `fill_colour` | `uint32_t` | Цвет, чтобы заполнить круг |

**Тип результата LMX:** `int`.

```c
int pdf_add_circle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float radius , float width , uint32_t colour , uint32_t fill_colour )
```

Добавьте круг в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_circle`](../document.lm2#L99881):**

```lm2
document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1948)

Источник: [pdfgen.h:408](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L408) · [pdfgen.h:420](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_circle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)


<a id="method-capi_1a17667a1f85af20"></a>
## `pdf_add_cubic_bezier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x1` | `float` | offset X начальной точки кривой |
| `y1` | `float` | offset по оси Y начальной точки кривой |
| `x2` | `float` | offset X конечной точки кривой |
| `y2` | `float` | offset по оси Y конечной точки кривой |
| `xq1` | `float` | offset X первой контрольной точки кривой |
| `yq1` | `float` | offset по оси Y первой контрольной точки кривой |
| `xq2` | `float` | offset X второго элемента управления кривой |
| `yq2` | `float` | offset Y второго элемента управления кривой |
| `width` | `float` | Ширина кривой |
| `colour` | `uint32_t` | Цвет для рисования кривой |

**Тип результата LMX:** `int`.

```c
int pdf_add_cubic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float xq2 , float yq2 , float width , uint32_t colour )
```

Добавьте в документ кубическую кривую Безье

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_cubic_bezier`](../document.lm2#L99654):**

```lm2
document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1805)

Источник: [pdfgen.h:335](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L335) · [pdfgen.h:351](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_cubic_bezier](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)


<a id="method-capi_ca42ffc3b9d6c9a9"></a>
## `pdf_add_custom_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `operations` | `@struct_pdf_path_operation` | array операций рисования |
| `operation_count` | `int` | Количество операций |
| `stroke_width` | `float` | Ширина хода |
| `stroke_colour` | `uint32_t` | Цвет обводки кривой |
| `fill_colour` | `uint32_t` | Цвет для заполнения пути |

**Тип результата LMX:** `int`.

```c
int pdf_add_custom_path ( struct pdf_doc * pdf , struct pdf_object * page , struct pdf_path_operation * operations , int operation_count , float stroke_width , uint32_t stroke_colour , uint32_t fill_colour )
```

Добавьте собственный путь к документу

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_custom_path`](../document.lm2#L99952):**

```lm2
document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1840)

Источник: [pdfgen.h:375](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L375) · [pdfgen.h:386](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_custom_path](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)


<a id="method-capi_f413221b3703a0f5"></a>
## `pdf_add_ellipse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset X центра эллипса |
| `y` | `float` | offset Y центра эллипса |
| `xradius` | `float` | Радиус эллипса по оси X |
| `yradius` | `float` | Радиус эллипса по оси Y |
| `width` | `float` | Ширина контура эллипса |
| `colour` | `uint32_t` | Цвет для рисования контура эллипса |
| `fill_colour` | `uint32_t` | Цвет для заполнения эллипса |

**Тип результата LMX:** `int`.

```c
int pdf_add_ellipse ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float xradius , float yradius , float width , uint32_t colour , uint32_t fill_colour )
```

Добавьте эллипс в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_ellipse`](../document.lm2#L99708):**

```lm2
document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1899)

Источник: [pdfgen.h:391](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L391) · [pdfgen.h:404](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_ellipse](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)


<a id="method-capi_75e90b0934ed70ed"></a>
## `pdf_add_filled_polygon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float_array_parameter` | array offset X точек, составляющих многоугольник |
| `y` | `float_array_parameter` | array offset Y точек, составляющих многоугольник |
| `count` | `int` | Количество точек, составляющих многоугольник |
| `border_width` | `float` | Ширина границы полигона |
| `colour` | `uint32_t` | Цвет для рисования многоугольника |

**Тип результата LMX:** `int`.

```c
int pdf_add_filled_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

Добавьте в документ заполненный многоугольник

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_filled_polygon`](../document.lm2#L99589):**

```lm2
document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2013)

Источник: [pdfgen.h:471](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L471) · [pdfgen.h:482](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_filled_polygon](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)


<a id="method-capi_b2271a8e19431571"></a>
## `pdf_add_filled_rectangle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для начала прямоугольника |
| `y` | `float` | offset по оси Y для начала прямоугольника |
| `width` | `float` | Ширина прямоугольника |
| `height` | `float` | Высота прямоугольника |
| `border_width` | `float` | Ширина границы прямоугольника |
| `colour` | `uint32_t` | Цвет для рисования прямоугольника |

**Тип результата LMX:** `int`.

```c
int pdf_add_filled_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

Добавьте в документ закрашенный прямоугольник

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_filled_rectangle`](../document.lm2#L99841):**

```lm2
document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1974)

Источник: [pdfgen.h:440](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L440) · [pdfgen.h:452](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_filled_rectangle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)


<a id="method-capi_36152f0243ee3de4"></a>
## `pdf_add_image_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ, в который нужно добавить изображение. |
| `page` | `@struct_pdf_object` | Страница для добавления изображения (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для размещения изображения |
| `y` | `float` | offset по оси Y для размещения изображения |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `data` | `const_uint8_t_ptr` | byte данных изображения |
| `len` | `size_t` | Длина данных |

**Тип результата LMX:** `int`.

```c
int pdf_add_image_data ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , size_t len )
```

Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_image_data`](../document.lm2#L99680):**

```lm2
document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2803)

Источник: [pdfgen.h:524](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L524) · [pdfgen.h:537](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_image_data](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)


<a id="method-capi_6f284dd1c94adb4f"></a>
## `pdf_add_image_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ, к которому нужно добавить закладку |
| `page` | `@struct_pdf_object` | Страница для добавления BMP (NULL => последняя добавленная страница) |
| `x` | `float` | offset X для размещения BMP. |
| `y` | `float` | offset по оси Y для размещения BMP. |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `image_filename` | `const_char_ptr` | Имя файла изображения для отображения |

**Тип результата LMX:** `int`.

```c
int pdf_add_image_file ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const char * image_filename )
```

Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_image_file`](../document.lm2#L99790):**

```lm2
document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:2829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2829)

Источник: [pdfgen.h:558](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L558) · [pdfgen.h:570](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_image_file](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)


<a id="method-capi_02378b6a48c3d7be"></a>
## `pdf_add_line`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x1` | `float` | offset X начала строки |
| `y1` | `float` | offset Y начала строки |
| `x2` | `float` | offset X конца строки |
| `y2` | `float` | offset Y конца строки |
| `width` | `float` | Ширина линии |
| `colour` | `uint32_t` | Цвет для рисования линии |

**Тип результата LMX:** `int`.

```c
int pdf_add_line ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float width , uint32_t colour )
```

Добавьте строку в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_line`](../document.lm2#L99816):**

```lm2
document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1786)

Источник: [pdfgen.h:320](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L320) · [pdfgen.h:332](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_line](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)


<a id="method-capi_989a3135dd634eb5"></a>
## `pdf_add_polygon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float_array_parameter` | array offset X для точек, составляющих многоугольник |
| `y` | `float_array_parameter` | array offset Y для точек, составляющих многоугольник |
| `count` | `int` | Количество точек, составляющих многоугольник |
| `border_width` | `float` | Ширина границы полигона |
| `colour` | `uint32_t` | Цвет для рисования многоугольника |

**Тип результата LMX:** `int`.

```c
int pdf_add_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

Добавьте контурный многоугольник в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_polygon`](../document.lm2#L99602):**

```lm2
document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1992)

Источник: [pdfgen.h:456](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L456) · [pdfgen.h:467](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_polygon](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)


<a id="method-capi_7c342e1cfffe64f3"></a>
## `pdf_add_quadratic_bezier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x1` | `float` | offset X начальной точки кривой |
| `y1` | `float` | offset по оси Y начальной точки кривой |
| `x2` | `float` | offset X конечной точки кривой |
| `y2` | `float` | offset по оси Y конечной точки кривой |
| `xq1` | `float` | offset X контрольной точки кривой |
| `yq1` | `float` | offset по оси Y контрольной точки кривой |
| `width` | `float` | Ширина кривой |
| `colour` | `uint32_t` | Цвет для рисования кривой |

**Тип результата LMX:** `int`.

```c
int pdf_add_quadratic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float width , uint32_t colour )
```

Добавьте в документ квадратичную кривую Безье

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_quadratic_bezier`](../document.lm2#L99738):**

```lm2
document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1827)

Источник: [pdfgen.h:356](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L356) · [pdfgen.h:370](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_quadratic_bezier](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)


<a id="method-capi_0fc9f8b49fc9e63b"></a>
## `pdf_add_rectangle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для начала прямоугольника |
| `y` | `float` | offset по оси Y для начала прямоугольника |
| `width` | `float` | Ширина прямоугольника |
| `height` | `float` | Высота прямоугольника |
| `border_width` | `float` | Ширина границы прямоугольника |
| `colour` | `uint32_t` | Цвет для рисования прямоугольника |

**Тип результата LMX:** `int`.

```c
int pdf_add_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

Добавьте контурный прямоугольник в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_rectangle`](../document.lm2#L99855):**

```lm2
document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1956)

Источник: [pdfgen.h:424](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L424) · [pdfgen.h:436](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_rectangle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)


<a id="method-capi_61b9e555f702f33d"></a>
## `pdf_add_rgb24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ, в который нужно добавить изображение. |
| `page` | `@struct_pdf_object` | Страница для добавления изображения (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для размещения изображения |
| `y` | `float` | offset по оси Y для размещения изображения |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `data` | `const_uint8_t_ptr` | RGB данные для добавления |
| `width` | `uint` | ширина изображения в пикселях |
| `height` | `uint` | высота изображения в пикселях |

**Тип результата LMX:** `int`.

```c
int pdf_add_rgb24 ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , unsigned width , unsigned height )
```

Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_rgb24`](../document.lm2#L99766):**

```lm2
document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2502)

Источник: [pdfgen.h:541](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L541) · [pdfgen.h:554](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_rgb24](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)


<a id="method-capi_030ad8ee2780a076"></a>
## `pdf_add_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `text` | `const_char_ptr` | string для отображения |
| `size` | `float` | Размер шрифта |
| `xoff` | `float` | X место, куда его положить |
| `yoff` | `float` | Y место, куда его положить |
| `colour` | `uint32_t` | Цвет для рисования текста |

**Тип результата LMX:** `int`.

```c
int pdf_add_text ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour )
```

Добавьте текстовую string в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_text`](../document.lm2#L99565):**

```lm2
document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1338)

Источник: [pdfgen.h:285](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L285) · [pdfgen.h:296](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_text](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)


<a id="method-capi_8fc3a9675c1fc27c"></a>
## `pdf_add_text_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `text` | `const_char_ptr` | string для отображения |
| `size` | `float` | Размер шрифта |
| `xoff` | `float` | X место, куда его положить |
| `yoff` | `float` | Y место, куда его положить |
| `colour` | `uint32_t` | Цвет для рисования текста |
| `wrap_width` | `float` | Ширина, на которую следует переносить текст |
| `align` | `int` | alignment текста (см. PDF_ALIGN_xxx) |
| `height` | `@float` | Сохраните окончательную высоту завернутого текста здесь (optional). |

**Тип результата LMX:** `int`.

```c
int pdf_add_text_wrap ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour , float wrap_width , int align , float * height )
```

Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_text_wrap`](../document.lm2#L99541):**

```lm2
document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1675)

Источник: [pdfgen.h:300](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L300) · [pdfgen.h:315](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_text_wrap](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)


<a id="method-capi_268c763fd31be329"></a>
## `pdf_append_page`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ, к которому нужно добавить страницу. |

**Тип результата LMX:** `@struct_pdf_object`.

```c
struct pdf_object * pdf_append_page ( struct pdf_doc * pdf )
```

Добавить новую страницу в данный PDF-файл

**Результат:** новый object страницы

**Форма вызова [`pdf_append_page`](../document.lm2#L99983):**

```lm2
document\pdf\pdfgen\pdf_append_page(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-816)

Источник: [pdfgen.h:251](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L251) · [pdfgen.h:256](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_append_page](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)


<a id="method-capi_b1892ab295be00ea"></a>
## `pdf_clear_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | pdf-документ, чтобы удалить сообщение об ошибке |

```c
void pdf_clear_err ( struct pdf_doc * pdf )
```

Подтвердите выдающуюся ошибку PDF

**Нативный результат:** `void`.

**Форма вызова [`pdf_clear_err`](../document.lm2#L99992):**

```lm2
document\pdf\pdfgen\pdf_clear_err(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-574)

Источник: [pdfgen.h:199](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L199) · [pdfgen.h:203](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_clear_err](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)


<a id="method-capi_500e16312f328667"></a>
## `pdf_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `float` | Ширина страницы |
| `height` | `float` | Высота страницы |
| `info` | `@const_struct_pdf_info` | Дополнительная информация, которая должна быть помещена в заголовок PDF. |

**Тип результата LMX:** `@struct_pdf_doc`.

```c
struct pdf_doc * pdf_create ( float width , float height , const struct pdf_info * info )
```

Создайте новый object PDF с заданной шириной/высотой страницы.

**Результат:** object документа PDF или NULL в случае сбоя.

**Форма вызова [`pdf_create`](../document.lm2#L99431):**

```lm2
document\pdf\pdfgen\pdf_create(input_width input_height input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-686)

Источник: [pdfgen.h:174](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L174) · [pdfgen.h:182](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_create](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)


<a id="method-capi_3c5cd83b84fc9838"></a>
## `pdf_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | Документ PDF для очистки. |

```c
void pdf_destroy ( struct pdf_doc * pdf )
```

Уничтожить object PDF и всю связанную с ним memory.

**Нативный результат:** `void`.

**Форма вызова [`pdf_destroy`](../document.lm2#L99998):**

```lm2
document\pdf\pdfgen\pdf_destroy(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-763)

Источник: [pdfgen.h:185](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L185) · [pdfgen.h:189](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_destroy](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)


<a id="method-capi_fd5d2c46593ba029"></a>
## `pdf_get_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@const_struct_pdf_doc` | pdf-документ для получения сообщения об ошибке |
| `errval` | `@int` | необязательный pointer на integer, которое будет установлено в error code |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * pdf_get_err ( const struct pdf_doc * pdf , int * errval )
```

Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

**Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

**Форма вызова [`pdf_get_err`](../document.lm2#L99445):**

```lm2
document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-563)

Источник: [pdfgen.h:191](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L191) · [pdfgen.h:197](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_get_err](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)


<a id="method-capi_c6041e80ea268b49"></a>
## `pdf_get_font_text_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | Документ PDF |
| `font_name` | `const_char_ptr` | Имя шрифта, ширину которого нужно получить. Это должен быть один из стандартных шрифтов PDF: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Символ или ZapfDingbats |
| `text` | `const_char_ptr` | Текст для определения ширины |
| `size` | `float` | Размер текста, в пунктах |
| `text_width` | `@float` | область для хранения рассчитанной ширины |

**Тип результата LMX:** `int`.

```c
int pdf_get_font_text_width ( struct pdf_doc * pdf , const char * font_name , const char * text , float size , float * text_width )
```

Вычислить ширину заданной string в текущем шрифте

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_get_font_text_width`](../document.lm2#L99497):**

```lm2
document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1654)

Источник: [pdfgen.h:220](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L220) · [pdfgen.h:234](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_get_font_text_width](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)


<a id="method-capi_0664010e65fe2217"></a>
## `pdf_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@const_struct_pdf_doc` | PDF документ, чтобы получить высоту |

**Тип результата LMX:** `float`.

```c
float pdf_height ( const struct pdf_doc * pdf )
```

Получает высоту документа PDF.

**Результат:** высота документа PDF (в пунктах)

**Форма вызова [`pdf_height`](../document.lm2#L99964):**

```lm2
document\pdf\pdfgen\pdf_height(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-758)

Источник: [pdfgen.h:237](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L237) · [pdfgen.h:242](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_height](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)


<a id="method-capi_6c560ee1679af1ca"></a>
## `pdf_page_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ, которому принадлежит страница. |
| `page` | `@struct_pdf_object` | object возвращен из `pdf_append_page` |
| `width` | `float` | Ширина страницы в пунктах |
| `height` | `float` | Высота страницы в пунктах |

**Тип результата LMX:** `int`.

```c
int pdf_page_set_size ( struct pdf_doc * pdf , struct pdf_object * page , float width , float height )
```

Отрегулируйте ширину/высоту конкретной страницы

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_page_set_size`](../document.lm2#L99620):**

```lm2
document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-831)

Источник: [pdfgen.h:258](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L258) · [pdfgen.h:266](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_page_set_size](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)


<a id="method-capi_eb75225f4319609c"></a>
## `pdf_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для сохранения. |
| `filename` | `const_char_ptr` | Имя файла для хранения PDF (NULL для стандартного вывода) |

**Тип результата LMX:** `int`.

```c
int pdf_save ( struct pdf_doc * pdf , const char * filename )
```

Сохраните данный PDF-документ с указанным именем файла.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_save`](../document.lm2#L99459):**

```lm2
document\pdf\pdfgen\pdf_save(input_pdf input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1130)

Источник: [pdfgen.h:269](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L269) · [pdfgen.h:275](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_save](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)


<a id="method-capi_0d0fae05dbd2b55f"></a>
## `pdf_save_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для сохранения. |
| `fp` | `@FILE` | FILE pointer для хранения данных (должен быть доступен для записи) |

**Тип результата LMX:** `int`.

```c
int pdf_save_file ( struct pdf_doc * pdf , FILE * fp )
```

Сохраните данный PDF-документ в указанный вывод FILE.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_save_file`](../document.lm2#L99511):**

```lm2
document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1080)

Источник: [pdfgen.h:277](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L277) · [pdfgen.h:283](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_save_file](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)


<a id="method-capi_5281e01e5fb4f699"></a>
## `pdf_set_font`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | Документ PDF для обновления шрифта |
| `font` | `const_char_ptr` | Новый шрифт для использования. Это должен быть один из стандартных шрифтов PDF: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Символ или ZapfDingbats |

**Тип результата LMX:** `int`.

```c
int pdf_set_font ( struct pdf_doc * pdf , const char * font )
```

Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_set_font`](../document.lm2#L99475):**

```lm2
document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-789)

Источник: [pdfgen.h:205](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L205) · [pdfgen.h:218](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_set_font](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)


<a id="method-capi_69504dbf1022ce9e"></a>
## `pdf_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@const_struct_pdf_doc` | PDF, чтобы получить ширину |

**Тип результата LMX:** `float`.

```c
float pdf_width ( const struct pdf_doc * pdf )
```

Получает ширину документа PDF.

**Результат:** ширина документа PDF (в пунктах)

**Форма вызова [`pdf_width`](../document.lm2#L99971):**

```lm2
document\pdf\pdfgen\pdf_width(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfgen.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-753)

Источник: [pdfgen.h:244](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L244) · [pdfgen.h:249](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_width](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)
