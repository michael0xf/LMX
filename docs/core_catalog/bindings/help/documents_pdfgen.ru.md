# documents:pdfgen — справка по методам

Закреплённая версия исходников: `0.1.0`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `pdf_width`

Создадим документ PDF шириной 300 и высотой 200 пунктов. По краям страницы оставим поля по 20 пунктов.

```lm2
TextWidth:
    const: @document\pdf\pdfgen\struct_pdf_doc: page
    return: float
    run:
        float: width := document\pdf\pdfgen\pdf_width(page)
        return: width - 40.0
```

После вычета обоих полей ширина текста равна 260 пунктам. Размер можно узнать ещё до сохранения файла.

[`pdf_width`](#method-capi_69504dbf1022ce9e)

## Практические примеры

- [Собрать страницу PDF с текстом](#scenario-more_data_pdfgen_page)

## Примеры вызовов

[`pdf_add_bookmark`](#worked-capi_03b8acb9845478f8) · [`pdf_height`](#worked-capi_0664010e65fe2217)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_2c32cb1db1b808a6"></a>
## `pdf_add_barcode`

Добавьте штрих-код в документ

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
| `string` | `const: @char` | Содержимое штрих-кода |
| `colour` | `uint32_t` | Цвет для рисования штрих-кода |

**Тип результата LMX:** `int`.

```c
int pdf_add_barcode ( struct pdf_doc * pdf , struct pdf_object * page , int code , float x , float y , float width , float height , const char * string , uint32_t colour )
```

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_barcode`](../document.lm2#L99898):**

```lm2
document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
```

**Реализация C:** [pdfgen.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2237)

Источник: [pdfgen.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-507) · [Адаптер LMX: document.lm2:99875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99875) · [pdfgen.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:99875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99875)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:520 (pdfgen: pdf_add_barcode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:99875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99875)


<a id="method-capi_03b8acb9845478f8"></a>
## `pdf_add_bookmark`

Добавить закладку в документ

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ, к которому нужно добавить закладку |
| `page` | `@struct_pdf_object` | Страница для перехода к закладке (или NULL для последней добавленной страницы) |
| `parent` | `int` | ID ранее созданной закладки, которая является родительской для этой. -1, если это должна быть закладка верхнего уровня. |
| `name` | `const: @char` | string для связи с закладкой |

**Тип результата LMX:** `int`.

```c
int pdf_add_bookmark ( struct pdf_doc * pdf , struct pdf_object * page , int parent , const char * name )
```

**Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

**Форма вызова [`pdf_add_bookmark`](../document.lm2#L99870):**

```lm2
document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
```

<a id="worked-capi_03b8acb9845478f8"></a>
**Пример на LMX · `pdf_add_bookmark`**

Сверим ответ `pdf_add_bookmark` с контрольным значением `expected` того же типа.

```lm2
int: observed := document\pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pdfgen.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1179)

Источник: [pdfgen.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-486) · [Адаптер LMX: document.lm2:99856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99856) · [pdfgen.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:99856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99856)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:496 (pdfgen: pdf_add_bookmark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:99856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99856)


<a id="method-capi_b30090617c8d9753"></a>
## `pdf_add_circle`

Добавьте круг в документ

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_circle`](../document.lm2#L99851):**

```lm2
document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
```

**Реализация C:** [pdfgen.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1948)

Источник: [pdfgen.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:99830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99830) · [pdfgen.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:99830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99830)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:420 (pdfgen: pdf_add_circle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:99830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99830)


<a id="method-capi_1a17667a1f85af20"></a>
## `pdf_add_cubic_bezier`

Добавьте в документ кубическую кривую Безье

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_cubic_bezier`](../document.lm2#L99624):**

```lm2
document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
```

**Реализация C:** [pdfgen.c:1805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1805)

Источник: [pdfgen.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:99595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99595) · [pdfgen.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:99595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99595)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:351 (pdfgen: pdf_add_cubic_bezier)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:99595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99595)


<a id="method-capi_ca42ffc3b9d6c9a9"></a>
## `pdf_add_custom_path`

Добавьте собственный путь к документу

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_custom_path`](../document.lm2#L99922):**

```lm2
document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
```

**Реализация C:** [pdfgen.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1840)

Источник: [pdfgen.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:99903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99903) · [pdfgen.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:99903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99903)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:386 (pdfgen: pdf_add_custom_path)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:99903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99903)


<a id="method-capi_f413221b3703a0f5"></a>
## `pdf_add_ellipse`

Добавьте эллипс в документ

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_ellipse`](../document.lm2#L99678):**

```lm2
document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
```

**Реализация C:** [pdfgen.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1899)

Источник: [pdfgen.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:99655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99655) · [pdfgen.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:99655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99655)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:404 (pdfgen: pdf_add_ellipse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:99655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99655)


<a id="method-capi_75e90b0934ed70ed"></a>
## `pdf_add_filled_polygon`

Добавьте в документ заполненный многоугольник

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `@[]float` | array offset X точек, составляющих многоугольник |
| `y` | `@[]float` | array offset Y точек, составляющих многоугольник |
| `count` | `int` | Количество точек, составляющих многоугольник |
| `border_width` | `float` | Ширина границы полигона |
| `colour` | `uint32_t` | Цвет для рисования многоугольника |

**Тип результата LMX:** `int`.

```c
int pdf_add_filled_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_filled_polygon`](../document.lm2#L99559):**

```lm2
document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

**Реализация C:** [pdfgen.c:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2013)

Источник: [pdfgen.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540) · [pdfgen.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:482 (pdfgen: pdf_add_filled_polygon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)


<a id="method-capi_b2271a8e19431571"></a>
## `pdf_add_filled_rectangle`

Добавьте в документ закрашенный прямоугольник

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_filled_rectangle`](../document.lm2#L99811):**

```lm2
document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

**Реализация C:** [pdfgen.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1974)

Источник: [pdfgen.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790) · [pdfgen.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:452 (pdfgen: pdf_add_filled_rectangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)


<a id="method-capi_36152f0243ee3de4"></a>
## `pdf_add_image_data`

Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ, в который нужно добавить изображение. |
| `page` | `@struct_pdf_object` | Страница для добавления изображения (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для размещения изображения |
| `y` | `float` | offset по оси Y для размещения изображения |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `data` | `const: @uint8_t` | byte данных изображения |
| `len` | `size_t` | Длина данных |

**Тип результата LMX:** `int`.

```c
int pdf_add_image_data ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , size_t len )
```

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_image_data`](../document.lm2#L99650):**

```lm2
document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
```

**Реализация C:** [pdfgen.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2803)

Источник: [pdfgen.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:99629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99629) · [pdfgen.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:99629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99629)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:537 (pdfgen: pdf_add_image_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:99629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99629)


<a id="method-capi_6f284dd1c94adb4f"></a>
## `pdf_add_image_file`

Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ, к которому нужно добавить закладку |
| `page` | `@struct_pdf_object` | Страница для добавления BMP (NULL => последняя добавленная страница) |
| `x` | `float` | offset X для размещения BMP. |
| `y` | `float` | offset по оси Y для размещения BMP. |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `image_filename` | `const: @char` | Имя файла изображения для отображения |

**Тип результата LMX:** `int`.

```c
int pdf_add_image_file ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const char * image_filename )
```

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_image_file`](../document.lm2#L99760):**

```lm2
document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
```

**Реализация C:** [pdfgen.c:2829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2829)

Источник: [pdfgen.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:99741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741) · [pdfgen.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:99741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:570 (pdfgen: pdf_add_image_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:99741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741)


<a id="method-capi_02378b6a48c3d7be"></a>
## `pdf_add_line`

Добавьте строку в документ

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_line`](../document.lm2#L99786):**

```lm2
document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
```

**Реализация C:** [pdfgen.c:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1786)

Источник: [pdfgen.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:99765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99765) · [pdfgen.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:99765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:332 (pdfgen: pdf_add_line)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:99765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99765)


<a id="method-capi_989a3135dd634eb5"></a>
## `pdf_add_polygon`

Добавьте контурный многоугольник в документ

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `x` | `@[]float` | array offset X для точек, составляющих многоугольник |
| `y` | `@[]float` | array offset Y для точек, составляющих многоугольник |
| `count` | `int` | Количество точек, составляющих многоугольник |
| `border_width` | `float` | Ширина границы полигона |
| `colour` | `uint32_t` | Цвет для рисования многоугольника |

**Тип результата LMX:** `int`.

```c
int pdf_add_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_polygon`](../document.lm2#L99572):**

```lm2
document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

**Реализация C:** [pdfgen.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1992)

Источник: [pdfgen.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540) · [pdfgen.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:467 (pdfgen: pdf_add_polygon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)


<a id="method-capi_7c342e1cfffe64f3"></a>
## `pdf_add_quadratic_bezier`

Добавьте в документ квадратичную кривую Безье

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_quadratic_bezier`](../document.lm2#L99708):**

```lm2
document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
```

**Реализация C:** [pdfgen.c:1827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1827)

Источник: [pdfgen.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:99683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99683) · [pdfgen.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:99683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99683)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:370 (pdfgen: pdf_add_quadratic_bezier)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:99683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99683)


<a id="method-capi_0fc9f8b49fc9e63b"></a>
## `pdf_add_rectangle`

Добавьте контурный прямоугольник в документ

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

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_rectangle`](../document.lm2#L99825):**

```lm2
document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

**Реализация C:** [pdfgen.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1956)

Источник: [pdfgen.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790) · [pdfgen.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:436 (pdfgen: pdf_add_rectangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)


<a id="method-capi_61b9e555f702f33d"></a>
## `pdf_add_rgb24`

Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ, в который нужно добавить изображение. |
| `page` | `@struct_pdf_object` | Страница для добавления изображения (NULL => последняя добавленная страница) |
| `x` | `float` | offset по X для размещения изображения |
| `y` | `float` | offset по оси Y для размещения изображения |
| `display_width` | `float` | Отображаемая ширина изображения |
| `display_height` | `float` | Отображаемая высота изображения |
| `data` | `const: @uint8_t` | RGB данные для добавления |
| `width` | `uint` | ширина изображения в пикселях |
| `height` | `uint` | высота изображения в пикселях |

**Тип результата LMX:** `int`.

```c
int pdf_add_rgb24 ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , unsigned width , unsigned height )
```

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_rgb24`](../document.lm2#L99736):**

```lm2
document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
```

**Реализация C:** [pdfgen.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2502)

Источник: [pdfgen.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:99713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713) · [pdfgen.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:99713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:554 (pdfgen: pdf_add_rgb24)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:99713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713)


<a id="method-capi_030ad8ee2780a076"></a>
## `pdf_add_text`

Добавьте текстовую string в документ

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `text` | `const: @char` | string для отображения |
| `size` | `float` | Размер шрифта |
| `xoff` | `float` | X место, куда его положить |
| `yoff` | `float` | Y место, куда его положить |
| `colour` | `uint32_t` | Цвет для рисования текста |

**Тип результата LMX:** `int`.

```c
int pdf_add_text ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`pdf_add_text`](../document.lm2#L99535):**

```lm2
document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
```

**Реализация C:** [pdfgen.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1338)

Источник: [pdfgen.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:99516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99516) · [pdfgen.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:99516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:296 (pdfgen: pdf_add_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:99516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99516)


<a id="method-capi_8fc3a9675c1fc27c"></a>
## `pdf_add_text_wrap`

Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для добавления |
| `page` | `@struct_pdf_object` | Страница для добавления object (NULL => последняя добавленная страница) |
| `text` | `const: @char` | string для отображения |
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

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_add_text_wrap`](../document.lm2#L99511):**

```lm2
document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
```

**Реализация C:** [pdfgen.c:1675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1675)

Источник: [pdfgen.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:99486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99486) · [pdfgen.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:99486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:315 (pdfgen: pdf_add_text_wrap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:99486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99486)


<a id="method-capi_268c763fd31be329"></a>
## `pdf_append_page`

Добавить новую страницу в данный PDF-файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF Документ, к которому нужно добавить страницу. |

**Тип результата LMX:** `@struct_pdf_object`.

```c
struct pdf_object * pdf_append_page ( struct pdf_doc * pdf )
```

**Результат:** новый object страницы

**Форма вызова [`pdf_append_page`](../document.lm2#L99953):**

```lm2
document\pdf\pdfgen\pdf_append_page(input_pdf)
```

**Реализация C:** [pdfgen.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-816)

Источник: [pdfgen.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:99946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99946) · [pdfgen.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:99946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99946)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:256 (pdfgen: pdf_append_page)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:99946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99946)


<a id="method-capi_b1892ab295be00ea"></a>
## `pdf_clear_err`

Подтвердите выдающуюся ошибку PDF

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | pdf-документ, чтобы удалить сообщение об ошибке |

```c
void pdf_clear_err ( struct pdf_doc * pdf )
```

**Нативный результат:** `void`.

**Форма вызова [`pdf_clear_err`](../document.lm2#L99962):**

```lm2
document\pdf\pdfgen\pdf_clear_err(input_pdf)
```

**Реализация C:** [pdfgen.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-574)

Источник: [pdfgen.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957) · [pdfgen.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:203 (pdfgen: pdf_clear_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)


<a id="method-capi_500e16312f328667"></a>
## `pdf_create`

Создайте новый object PDF с заданной шириной/высотой страницы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `float` | Ширина страницы |
| `height` | `float` | Высота страницы |
| `info` | `const: @struct_pdf_info` | Дополнительная информация, которая должна быть помещена в заголовок PDF. |

**Тип результата LMX:** `@struct_pdf_doc`.

```c
struct pdf_doc * pdf_create ( float width , float height , const struct pdf_info * info )
```

**Результат:** object документа PDF или NULL в случае сбоя.

**Форма вызова [`pdf_create`](../document.lm2#L99401):**

```lm2
document\pdf\pdfgen\pdf_create(input_width input_height input_info)
```

**Реализация C:** [pdfgen.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-686)

Источник: [pdfgen.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:99390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99390) · [pdfgen.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:99390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:182 (pdfgen: pdf_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:99390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99390)

<a id="scenario-more_data_pdfgen_page"></a>
**Собрать страницу PDF с текстом**

Создадим страницу 200 на 100 пунктов и поместим слово Hello шрифтом Courier. Пункт — единица длины PDF, равная 1/72 дюйма; ширину текста вычислим тем же шрифтом.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_pdfgen.lm2"

PdfgenPage:
    return: int
    run:
        @document\pdf\pdfgen\struct_pdf_doc: pdfDocument := document\pdf\pdf_create(200, 100, 0)
        float: width
        [5]char: signature
        @Standard\File: file := Standard\tmpfile()
        Standard\assert(pdfDocument != 0 && file != 0)
        Standard\assert(document\pdf\pdf_set_font(pdfDocument, "Courier") = 0)
        @document\pdf\pdfgen\struct_pdf_object: page := document\pdf\pdf_append_page(pdfDocument)
        Standard\assert(page != 0)
        Standard\assert(document\pdf\pdf_add_text(pdfDocument, page, "Hello", 10, 20, 50, PdfgenNative\PDF_BLACK()) = 0)
        Standard\assert(document\pdf\pdf_get_font_text_width(pdfDocument, "Courier", "Hello", 10, @width) = 0 && width > 29.95 && width < 29.97)
        Standard\assert(document\pdf\pdf_save_file(pdfDocument, file) = 0)
        Standard\rewind(file)
        Standard\assert(Standard\fread(@signature[0], 1, 5, file) = 5 && Standard\memcmp(@signature[0], "%PDF-", 5) = 0)
        Standard\assert(Standard\fclose(file) = 0)
        document\pdf\pdf_destroy(pdfDocument)
        Standard\puts("PDF page: 200 x 100; text width: 29.96")
        return: 0
```

При размере шрифта 10 вычисленная ширина Hello составляет около 29.96 пункта. Записанный поток начинается с %PDF-, после проверки закроем файл и освободим документ.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_3c5cd83b84fc9838"></a>
## `pdf_destroy`

Уничтожить object PDF и всю связанную с ним memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | Документ PDF для очистки. |

```c
void pdf_destroy ( struct pdf_doc * pdf )
```

**Нативный результат:** `void`.

**Форма вызова [`pdf_destroy`](../document.lm2#L99968):**

```lm2
document\pdf\pdfgen\pdf_destroy(input_pdf)
```

**Реализация C:** [pdfgen.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-763)

Источник: [pdfgen.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957) · [pdfgen.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:189 (pdfgen: pdf_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)


<a id="method-capi_fd5d2c46593ba029"></a>
## `pdf_get_err`

Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `const: @struct_pdf_doc` | pdf-документ для получения сообщения об ошибке |
| `errval` | `@int` | необязательный pointer на integer, которое будет установлено в error code |

**Тип результата LMX:** `const: @char`.

```c
const char * pdf_get_err ( const struct pdf_doc * pdf , int * errval )
```

**Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

**Форма вызова [`pdf_get_err`](../document.lm2#L99415):**

```lm2
document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
```

**Реализация C:** [pdfgen.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-563)

Источник: [pdfgen.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:99406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99406) · [pdfgen.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:99406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99406)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:197 (pdfgen: pdf_get_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:99406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99406)


<a id="method-capi_c6041e80ea268b49"></a>
## `pdf_get_font_text_width`

Вычислить ширину заданной string в текущем шрифте

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | Документ PDF |
| `font_name` | `const: @char` | Имя шрифта, ширину которого нужно получить. Это должен быть один из стандартных шрифтов PDF: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Символ или ZapfDingbats |
| `text` | `const: @char` | Текст для определения ширины |
| `size` | `float` | Размер текста, в пунктах |
| `text_width` | `@float` | область для хранения рассчитанной ширины |

**Тип результата LMX:** `int`.

```c
int pdf_get_font_text_width ( struct pdf_doc * pdf , const char * font_name , const char * text , float size , float * text_width )
```

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_get_font_text_width`](../document.lm2#L99467):**

```lm2
document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
```

**Реализация C:** [pdfgen.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1654)

Источник: [pdfgen.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:99450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99450) · [pdfgen.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:99450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:234 (pdfgen: pdf_get_font_text_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:99450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99450)


<a id="method-capi_0664010e65fe2217"></a>
## `pdf_height`

Получает высоту документа PDF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `const: @struct_pdf_doc` | PDF документ, чтобы получить высоту |

**Тип результата LMX:** `float`.

```c
float pdf_height ( const struct pdf_doc * pdf )
```

**Результат:** высота документа PDF (в пунктах)

**Форма вызова [`pdf_height`](../document.lm2#L99934):**

```lm2
document\pdf\pdfgen\pdf_height(input_pdf)
```

<a id="worked-capi_0664010e65fe2217"></a>
**Пример на LMX · `pdf_height`**

Измерим отклонение результата `pdf_height` от опорного значения `reference`.

```lm2
float: observed := document\pdf\pdfgen\pdf_height(pdf)
float: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [pdfgen.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-758)

Источник: [pdfgen.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927) · [pdfgen.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:242 (pdfgen: pdf_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)


<a id="method-capi_6c560ee1679af1ca"></a>
## `pdf_page_set_size`

Отрегулируйте ширину/высоту конкретной страницы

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

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_page_set_size`](../document.lm2#L99590):**

```lm2
document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
```

**Реализация C:** [pdfgen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-831)

Источник: [pdfgen.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:99577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99577) · [pdfgen.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:99577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99577)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:266 (pdfgen: pdf_page_set_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:99577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99577)


<a id="method-capi_eb75225f4319609c"></a>
## `pdf_save`

Сохраните данный PDF-документ с указанным именем файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для сохранения. |
| `filename` | `const: @char` | Имя файла для хранения PDF (NULL для стандартного вывода) |

**Тип результата LMX:** `int`.

```c
int pdf_save ( struct pdf_doc * pdf , const char * filename )
```

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_save`](../document.lm2#L99429):**

```lm2
document\pdf\pdfgen\pdf_save(input_pdf input_filename)
```

**Реализация C:** [pdfgen.c:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1130)

Источник: [pdfgen.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:99420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99420) · [pdfgen.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:99420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99420)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:275 (pdfgen: pdf_save)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:99420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99420)


<a id="method-capi_0d0fae05dbd2b55f"></a>
## `pdf_save_file`

Сохраните данный PDF-документ в указанный вывод FILE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF документ для сохранения. |
| `fp` | `@FILE` | FILE pointer для хранения данных (должен быть доступен для записи) |

**Тип результата LMX:** `int`.

```c
int pdf_save_file ( struct pdf_doc * pdf , FILE * fp )
```

**Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

**Форма вызова [`pdf_save_file`](../document.lm2#L99481):**

```lm2
document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
```

**Реализация C:** [pdfgen.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1080)

Источник: [pdfgen.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:99472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99472) · [pdfgen.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:99472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99472)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:283 (pdfgen: pdf_save_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:99472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99472)


<a id="method-capi_5281e01e5fb4f699"></a>
## `pdf_set_font`

Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | Документ PDF для обновления шрифта |
| `font` | `const: @char` | Новый шрифт для использования. Это должен быть один из стандартных шрифтов PDF: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Символ или ZapfDingbats |

**Тип результата LMX:** `int`.

```c
int pdf_set_font ( struct pdf_doc * pdf , const char * font )
```

**Результат:** < 0 в случае неудачи, 0 в случае успеха.

**Форма вызова [`pdf_set_font`](../document.lm2#L99445):**

```lm2
document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
```

**Реализация C:** [pdfgen.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-789)

Источник: [pdfgen.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:99433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99433) · [pdfgen.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:99433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99433)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:218 (pdfgen: pdf_set_font)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:99433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99433)


<a id="method-capi_69504dbf1022ce9e"></a>
## `pdf_width`

Получает ширину документа PDF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `const: @struct_pdf_doc` | PDF, чтобы получить ширину |

**Тип результата LMX:** `float`.

```c
float pdf_width ( const struct pdf_doc * pdf )
```

**Результат:** ширина документа PDF (в пунктах)

**Форма вызова [`pdf_width`](../document.lm2#L99941):**

```lm2
document\pdf\pdfgen\pdf_width(input_pdf)
```

**Реализация C:** [pdfgen.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-753)

Источник: [pdfgen.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927) · [pdfgen.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:249 (pdfgen: pdf_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)
