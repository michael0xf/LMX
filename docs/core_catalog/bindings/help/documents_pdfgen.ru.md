# documents:pdfgen — справка по методам

Закреплённая версия исходников: `0.1.0`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_2c32cb1db1b808a6"></a>
## `pdf_add_barcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF Документ для добавления штрих-кода |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления штрих-кода (NULL => последняя добавленная страница) |
| `code` | `int` | type добавляемого штрих-кода (PDF_BARCODE_xxx) |
| `x` | `float` | offset X для размещения штрих-кода |
| `y` | `float` | offset по оси Y для размещения штрих-кода |
| `width` | `float` | Ширина штрих-кода |
| `height` | `float` | Высота штрих-кода |
| `string` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | Содержимое штрих-кода |
| `colour` | `c.uint32_t` | Цвет для рисования штрих-кода |

```c
int pdf_add_barcode ( struct pdf_doc * pdf , struct pdf_object * page , int code , float x , float y , float width , float height , const char * string , uint32_t colour )
```

Добавьте штрих-код в документ

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_barcode`](../document.lm2#L89747):**

```lm2
document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:507](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L507) · [pdfgen.h:520](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)


<a id="method-capi_03b8acb9845478f8"></a>
## `pdf_add_bookmark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF Документ, к которому нужно добавить закладку |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для перехода к закладке (или NULL для последней добавленной страницы) |
| `parent` | `int` | ID ранее созданной закладки, которая является родительской для этой. -1, если это должна быть закладка верхнего уровня. |
| `name` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | string для связи с закладкой |

```c
int pdf_add_bookmark ( struct pdf_doc * pdf , struct pdf_object * page , int parent , const char * name )
```

Добавить закладку в документ

**Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

**Форма вызова [`pdf_add_bookmark`](../document.lm2#L89654):**

```lm2
document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:486](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L486) · [pdfgen.h:496](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)


<a id="method-capi_b30090617c8d9753"></a>
## `pdf_add_circle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset X центра круга |
| `y` | `float` | offset Y от центра круга |
| `radius` | `float` | Радиус круга |
| `width` | `float` | Ширина обводки контура круга |
| `colour` | `c.uint32_t` | Цвет для рисования контура круга |
| `fill_colour` | `c.uint32_t` | Цвет, чтобы заполнить круг |

```c
int pdf_add_circle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float radius , float width , uint32_t colour , uint32_t fill_colour )
```

Добавьте круг в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_circle`](../document.lm2#L89895):**

```lm2
document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:408](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L408) · [pdfgen.h:420](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)


<a id="method-capi_1a17667a1f85af20"></a>
## `pdf_add_cubic_bezier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x1` | `float` | offset X начальной точки кривой |
| `y1` | `float` | offset по оси Y начальной точки кривой |
| `x2` | `float` | offset X конечной точки кривой |
| `y2` | `float` | offset по оси Y конечной точки кривой |
| `xq1` | `float` | offset X первой контрольной точки кривой |
| `yq1` | `float` | offset по оси Y первой контрольной точки кривой |
| `xq2` | `float` | offset X второго элемента управления кривой |
| `yq2` | `float` | offset Y второго элемента управления кривой |
| `width` | `float` | Ширина кривой |
| `colour` | `c.uint32_t` | Цвет для рисования кривой |

```c
int pdf_add_cubic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float xq2 , float yq2 , float width , uint32_t colour )
```

Добавьте в документ кубическую кривую Безье

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_cubic_bezier`](../document.lm2#L89583):**

```lm2
document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:335](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L335) · [pdfgen.h:351](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)


<a id="method-capi_ca42ffc3b9d6c9a9"></a>
## `pdf_add_custom_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `operations` | `c.lmx_documents_pdfgen_struct_pdf_path_operation_944d11464a` | array операций рисования |
| `operation_count` | `int` | Количество операций |
| `stroke_width` | `float` | Ширина хода |
| `stroke_colour` | `c.uint32_t` | Цвет обводки кривой |
| `fill_colour` | `c.uint32_t` | Цвет для заполнения пути |

```c
int pdf_add_custom_path ( struct pdf_doc * pdf , struct pdf_object * page , struct pdf_path_operation * operations , int operation_count , float stroke_width , uint32_t stroke_colour , uint32_t fill_colour )
```

Добавьте собственный путь к документу

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_custom_path`](../document.lm2#L89821):**

```lm2
document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:375](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L375) · [pdfgen.h:386](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)


<a id="method-capi_f413221b3703a0f5"></a>
## `pdf_add_ellipse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset X центра эллипса |
| `y` | `float` | offset Y центра эллипса |
| `xradius` | `float` | Радиус эллипса по оси X |
| `yradius` | `float` | Радиус эллипса по оси Y |
| `width` | `float` | Ширина контура эллипса |
| `colour` | `c.uint32_t` | Цвет для рисования контура эллипса |
| `fill_colour` | `c.uint32_t` | Цвет для заполнения эллипса |

```c
int pdf_add_ellipse ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float xradius , float yradius , float width , uint32_t colour , uint32_t fill_colour )
```

Добавьте эллипс в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_ellipse`](../document.lm2#L89635):**

```lm2
document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:391](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L391) · [pdfgen.h:404](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)


<a id="method-capi_75e90b0934ed70ed"></a>
## `pdf_add_filled_polygon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `c.lmx_documents_pdfgen_float_1b787d57d0` | array offset X точек, составляющих многоугольник |
| `y` | `c.lmx_documents_pdfgen_float_1b787d57d0` | array offset Y точек, составляющих многоугольник |
| `count` | `int` | Количество точек, составляющих многоугольник |
| `border_width` | `float` | Ширина границы полигона |
| `colour` | `c.uint32_t` | Цвет для рисования многоугольника |

```c
int pdf_add_filled_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

Добавьте в документ заполненный многоугольник

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_filled_polygon`](../document.lm2#L89919):**

```lm2
document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:471](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L471) · [pdfgen.h:482](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)


<a id="method-capi_b2271a8e19431571"></a>
## `pdf_add_filled_rectangle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для начала прямоугольника |
| `y` | `float` | offset по оси Y для начала прямоугольника |
| `width` | `float` | Ширина прямоугольника |
| `height` | `float` | Высота прямоугольника |
| `border_width` | `float` | Ширина границы прямоугольника |
| `colour` | `c.uint32_t` | Цвет для рисования прямоугольника |

```c
int pdf_add_filled_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

Добавьте в документ закрашенный прямоугольник

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_filled_rectangle`](../document.lm2#L89705):**

```lm2
document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:440](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L440) · [pdfgen.h:452](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)


<a id="method-capi_36152f0243ee3de4"></a>
## `pdf_add_image_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ, в который нужно добавить изображение. |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления изображения (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для размещения изображения |
| `y` | `float` | offset по оси Y для размещения изображения |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `data` | `c.lmx_documents_pdfgen_readonly_uint8_t_1c04943b29` | byte данных изображения |
| `len` | `size_t` | Длина данных |

```c
int pdf_add_image_data ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , size_t len )
```

Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_image_data`](../document.lm2#L90018):**

```lm2
document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:524](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L524) · [pdfgen.h:537](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)


<a id="method-capi_6f284dd1c94adb4f"></a>
## `pdf_add_image_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF Документ, к которому нужно добавить закладку |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления BMP (NULL => последняя добавленная страница) |
| `x` | `float` | offset X для размещения BMP. |
| `y` | `float` | offset по оси Y для размещения BMP. |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `image_filename` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | Имя файла изображения для отображения |

```c
int pdf_add_image_file ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const char * image_filename )
```

Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_image_file`](../document.lm2#L90042):**

```lm2
document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:558](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L558) · [pdfgen.h:570](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)


<a id="method-capi_02378b6a48c3d7be"></a>
## `pdf_add_line`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x1` | `float` | offset X начала строки |
| `y1` | `float` | offset Y начала строки |
| `x2` | `float` | offset X конца строки |
| `y2` | `float` | offset Y конца строки |
| `width` | `float` | Ширина линии |
| `colour` | `c.uint32_t` | Цвет для рисования линии |

```c
int pdf_add_line ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float width , uint32_t colour )
```

Добавьте строку в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_line`](../document.lm2#L89680):**

```lm2
document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:320](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L320) · [pdfgen.h:332](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)


<a id="method-capi_989a3135dd634eb5"></a>
## `pdf_add_polygon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `c.lmx_documents_pdfgen_float_1b787d57d0` | array offset X для точек, составляющих многоугольник |
| `y` | `c.lmx_documents_pdfgen_float_1b787d57d0` | array offset Y для точек, составляющих многоугольник |
| `count` | `int` | Количество точек, составляющих многоугольник |
| `border_width` | `float` | Ширина границы полигона |
| `colour` | `c.uint32_t` | Цвет для рисования многоугольника |

```c
int pdf_add_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

Добавьте контурный многоугольник в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_polygon`](../document.lm2#L89932):**

```lm2
document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:456](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L456) · [pdfgen.h:467](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)


<a id="method-capi_7c342e1cfffe64f3"></a>
## `pdf_add_quadratic_bezier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x1` | `float` | offset X начальной точки кривой |
| `y1` | `float` | offset по оси Y начальной точки кривой |
| `x2` | `float` | offset X конечной точки кривой |
| `y2` | `float` | offset по оси Y конечной точки кривой |
| `xq1` | `float` | offset X контрольной точки кривой |
| `yq1` | `float` | offset по оси Y контрольной точки кривой |
| `width` | `float` | Ширина кривой |
| `colour` | `c.uint32_t` | Цвет для рисования кривой |

```c
int pdf_add_quadratic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float width , uint32_t colour )
```

Добавьте в документ квадратичную кривую Безье

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_quadratic_bezier`](../document.lm2#L89869):**

```lm2
document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:356](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L356) · [pdfgen.h:370](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)


<a id="method-capi_0fc9f8b49fc9e63b"></a>
## `pdf_add_rectangle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для начала прямоугольника |
| `y` | `float` | offset по оси Y для начала прямоугольника |
| `width` | `float` | Ширина прямоугольника |
| `height` | `float` | Высота прямоугольника |
| `border_width` | `float` | Ширина границы прямоугольника |
| `colour` | `c.uint32_t` | Цвет для рисования прямоугольника |

```c
int pdf_add_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

Добавьте контурный прямоугольник в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_rectangle`](../document.lm2#L89719):**

```lm2
document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:424](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L424) · [pdfgen.h:436](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)


<a id="method-capi_61b9e555f702f33d"></a>
## `pdf_add_rgb24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ, в который нужно добавить изображение. |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления изображения (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для размещения изображения |
| `y` | `float` | offset по оси Y для размещения изображения |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `data` | `c.lmx_documents_pdfgen_readonly_uint8_t_1c04943b29` | RGB данные для добавления |
| `width` | `unsigned` | ширина изображения в пикселях |
| `height` | `unsigned` | высота изображения в пикселях |

```c
int pdf_add_rgb24 ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , unsigned width , unsigned height )
```

Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_rgb24`](../document.lm2#L89797):**

```lm2
document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:541](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L541) · [pdfgen.h:554](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)


<a id="method-capi_030ad8ee2780a076"></a>
## `pdf_add_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `text` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | string для отображения |
| `size` | `float` | Размер шрифта |
| `xoff` | `float` | X место, куда его положить |
| `yoff` | `float` | Y место, куда его положить |
| `colour` | `c.uint32_t` | Цвет для рисования текста |

```c
int pdf_add_text ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour )
```

Добавьте текстовую string в документ

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_text`](../document.lm2#L89607):**

```lm2
document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:285](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L285) · [pdfgen.h:296](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)


<a id="method-capi_8fc3a9675c1fc27c"></a>
## `pdf_add_text_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для добавления |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | Страница для добавления object (NULL => последняя добавленная страница) |
| `text` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | string для отображения |
| `size` | `float` | Размер шрифта |
| `xoff` | `float` | X место, куда его положить |
| `yoff` | `float` | Y место, куда его положить |
| `colour` | `c.uint32_t` | Цвет для рисования текста |
| `wrap_width` | `float` | Ширина, на которую следует переносить текст |
| `align` | `int` | alignment текста (см. PDF_ALIGN_xxx) |
| `height` | `@float` | Сохраните окончательную высоту завернутого текста здесь (optional). |

```c
int pdf_add_text_wrap ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour , float wrap_width , int align , float * height )
```

Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_text_wrap`](../document.lm2#L89992):**

```lm2
document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:300](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L300) · [pdfgen.h:315](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)


<a id="method-capi_268c763fd31be329"></a>
## `pdf_append_page`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF Документ, к которому нужно добавить страницу. |

```c
struct pdf_object * pdf_append_page ( struct pdf_doc * pdf )
```

Добавить новую страницу в данный PDF-файл

**Результат:** новый object страницы

**Форма вызова [`pdf_append_page`](../document.lm2#L89520):**

```lm2
document\pdf\pdfgen\pdf_append_page(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:251](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L251) · [pdfgen.h:256](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)


<a id="method-capi_b1892ab295be00ea"></a>
## `pdf_clear_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | pdf-документ, чтобы удалить сообщение об ошибке |

```c
void pdf_clear_err ( struct pdf_doc * pdf )
```

Подтвердите выдающуюся ошибку PDF

**Native result:** `void`.

**Форма вызова [`pdf_clear_err`](../document.lm2#L89529):**

```lm2
document\pdf\pdfgen\pdf_clear_err(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:199](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L199) · [pdfgen.h:203](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)


<a id="method-capi_500e16312f328667"></a>
## `pdf_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `float` | Ширина страницы |
| `height` | `float` | Высота страницы |
| `info` | `c.lmx_documents_pdfgen_readonly_struct_pdf_info_567d5b681f` | Дополнительная информация, которая должна быть помещена в заголовок PDF. |

```c
struct pdf_doc * pdf_create ( float width , float height , const struct pdf_info * info )
```

Создайте новый object PDF с заданной шириной/высотой страницы.

**Результат:** object документа PDF или NULL в случае сбоя.

**Форма вызова [`pdf_create`](../document.lm2#L90072):**

```lm2
document\pdf\pdfgen\pdf_create(input_width input_height input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:174](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L174) · [pdfgen.h:182](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)


<a id="method-capi_3c5cd83b84fc9838"></a>
## `pdf_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | Документ PDF для очистки. |

```c
void pdf_destroy ( struct pdf_doc * pdf )
```

Уничтожить object PDF и всю связанную с ним memory.

**Native result:** `void`.

**Форма вызова [`pdf_destroy`](../document.lm2#L89535):**

```lm2
document\pdf\pdfgen\pdf_destroy(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:185](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L185) · [pdfgen.h:189](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)


<a id="method-capi_fd5d2c46593ba029"></a>
## `pdf_get_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_readonly_struct_pdf_doc_fc57d5c53a` | pdf-документ для получения сообщения об ошибке |
| `errval` | `@int` | необязательный pointer на integer, которое будет установлено в error code |

```c
const char * pdf_get_err ( const struct pdf_doc * pdf , int * errval )
```

Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

**Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

**Форма вызова [`pdf_get_err`](../document.lm2#L89549):**

```lm2
document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:191](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L191) · [pdfgen.h:197](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)


<a id="method-capi_c6041e80ea268b49"></a>
## `pdf_get_font_text_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | Документ PDF |
| `font_name` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | Имя шрифта, ширину которого нужно получить. Это должен быть один из стандартных шрифтов PDF: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Символ или ZapfDingbats |
| `text` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | Текст для определения ширины |
| `size` | `float` | Размер текста, в пунктах |
| `text_width` | `@float` | область для хранения рассчитанной ширины |

```c
int pdf_get_font_text_width ( struct pdf_doc * pdf , const char * font_name , const char * text , float size , float * text_width )
```

Вычислить ширину заданной string в текущем шрифте

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_get_font_text_width`](../document.lm2#L89769):**

```lm2
document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:220](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L220) · [pdfgen.h:234](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)


<a id="method-capi_0664010e65fe2217"></a>
## `pdf_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_readonly_struct_pdf_doc_fc57d5c53a` | PDF документ, чтобы получить высоту |

```c
float pdf_height ( const struct pdf_doc * pdf )
```

Получает высоту документа PDF.

**Результат:** высота документа PDF (в пунктах)

**Форма вызова [`pdf_height`](../document.lm2#L89501):**

```lm2
document\pdf\pdfgen\pdf_height(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:237](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L237) · [pdfgen.h:242](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)


<a id="method-capi_6c560ee1679af1ca"></a>
## `pdf_page_set_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ, которому принадлежит страница. |
| `page` | `c.lmx_documents_pdfgen_struct_pdf_object_6c974d6a3e` | object возвращен из `pdf_append_page` |
| `width` | `float` | Ширина страницы в пунктах |
| `height` | `float` | Высота страницы в пунктах |

```c
int pdf_page_set_size ( struct pdf_doc * pdf , struct pdf_object * page , float width , float height )
```

Отрегулируйте ширину/высоту конкретной страницы

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_page_set_size`](../document.lm2#L89839):**

```lm2
document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:258](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L258) · [pdfgen.h:266](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)


<a id="method-capi_eb75225f4319609c"></a>
## `pdf_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для сохранения. |
| `filename` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | Имя файла для хранения PDF (NULL для стандартного вывода) |

```c
int pdf_save ( struct pdf_doc * pdf , const char * filename )
```

Сохраните данный PDF-документ с указанным именем файла.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_save`](../document.lm2#L89946):**

```lm2
document\pdf\pdfgen\pdf_save(input_pdf input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:269](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L269) · [pdfgen.h:275](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)


<a id="method-capi_0d0fae05dbd2b55f"></a>
## `pdf_save_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | PDF документ для сохранения. |
| `fp` | `@c.FILE` | FILE pointer для хранения данных (должен быть доступен для записи) |

```c
int pdf_save_file ( struct pdf_doc * pdf , FILE * fp )
```

Сохраните данный PDF-документ в указанный вывод FILE.

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_save_file`](../document.lm2#L90056):**

```lm2
document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:277](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L277) · [pdfgen.h:283](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)


<a id="method-capi_5281e01e5fb4f699"></a>
## `pdf_set_font`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_struct_pdf_doc_8166b11105` | Документ PDF для обновления шрифта |
| `font` | `c.lmx_documents_pdfgen_readonly_char_c880666b6f` | Новый шрифт для использования. Это должен быть один из стандартных шрифтов PDF: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Символ или ZapfDingbats |

```c
int pdf_set_font ( struct pdf_doc * pdf , const char * font )
```

Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_set_font`](../document.lm2#L89962):**

```lm2
document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:205](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L205) · [pdfgen.h:218](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)


<a id="method-capi_69504dbf1022ce9e"></a>
## `pdf_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `c.lmx_documents_pdfgen_readonly_struct_pdf_doc_fc57d5c53a` | PDF, чтобы получить ширину |

```c
float pdf_width ( const struct pdf_doc * pdf )
```

Получает ширину документа PDF.

**Результат:** ширина документа PDF (в пунктах)

**Форма вызова [`pdf_width`](../document.lm2#L89508):**

```lm2
document\pdf\pdfgen\pdf_width(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfgen.h:244](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L244) · [pdfgen.h:249](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)
