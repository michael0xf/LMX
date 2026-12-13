# netsurf_extra:libsvgtiny — справка по методам

Закреплённая версия исходников: `0.1.8`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `svgtiny_parse`

Подготовим пустой рисунок через `svgtiny_create`. Передадим имя `lmx-test.svg` и 108 байтов текста `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg>`.

```lm2
ReadRectangle:
    @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram
    const: @char: svg
    const: @char: url
    return: image\svg\libsvgtiny\svgtiny_code
    run:
        size_t: length := 108
        int: width := 16
        int: height := 8
        return: image\svg\libsvgtiny\svgtiny_parse(diagram svg length url width height)
```

При коде 0 рисунок размером 16 × 8 содержит один прямоугольник 4 × 2. После работы освободите рисунок через `svgtiny_free`.

[`svgtiny_parse`](#method-capi_58bd4a7e8160fa7a)

## Практические примеры

- [Превратить прямоугольник SVG в контур](#scenario-more_data_svgtiny_rectangle)

## Примеры вызовов

[`svgtiny_create`](#worked-capi_6cf4d2e35be6982c)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_6cf4d2e35be6982c"></a>
## `svgtiny_create`

Создайте новую structure svgtiny_diagram.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_svgtiny_diagram`.

```c
struct svgtiny_diagram * svgtiny_create ( void )
```

**Нативный результат:** `struct svgtiny_diagram *`.

**Форма вызова [`svgtiny_create`](../image.lm2#L79699):**

```lm2
image\svg\libsvgtiny\svgtiny_create()
```

<a id="worked-capi_6cf4d2e35be6982c"></a>
**Пример на LMX · `svgtiny_create`**

Сохраним адрес, возвращённый `svgtiny_create`, и проверим его перед обращением к данным.

```lm2
@image\svg\libsvgtiny\struct_svgtiny_diagram: address := image\svg\libsvgtiny\svgtiny_create()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [svgtiny.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1300)

Источник: [svgtiny.c:1297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1297) · [svgtiny.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:79693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79693)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Исходник C: svgtiny.h:66 (libsvgtiny: svgtiny_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:79693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79693)


<a id="method-capi_352a1c0fb5fe6ac7"></a>
## `svgtiny_free`

Освободите всю memory, используемую диаграммой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `svg` | `@struct_svgtiny_diagram` | Разобранная диаграмма SVG с фигурами, путями, текстом и выделенной памятью для освобождения. † |

```c
void svgtiny_free ( struct svgtiny_diagram * svg )
```

**Нативный результат:** `void`.

**Форма вызова [`svgtiny_free`](../image.lm2#L79710):**

```lm2
image\svg\libsvgtiny\svgtiny_free(input_svg)
```

**Реализация C:** [svgtiny.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1356)

Источник: [svgtiny.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1353) · [svgtiny.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-70) · [Адаптер LMX: image.lm2:79704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79704) · [svgtiny.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1353)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Исходник C: svgtiny.h:70 (libsvgtiny: svgtiny_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-70) · [Адаптер LMX: image.lm2:79704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79704)


<a id="method-capi_58bd4a7e8160fa7a"></a>
## `svgtiny_parse`

Разобрать блок memory на svgtiny_diagram.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `diagram` | `@struct_svgtiny_diagram` | Объект диаграммы, принимающий разобранные фигуры и геометрию SVG. † |
| `buffer` | `const: @char` | Входные байты документа SVG. † |
| `size` | `size_t` | Длина входа SVG в байтах. † |
| `url` | `const: @char` | URI или URL ресурса, используемого операцией. † |
| `width` | `int` | Доступная ширина области отображения для разрешения размеров SVG. † |
| `height` | `int` | Доступная высота области отображения для разрешения размеров SVG. † |

**Тип результата LMX:** `svgtiny_code`.

```c
svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )
```

**Нативный результат:** `svgtiny_code`.

**Форма вызова [`svgtiny_parse`](../image.lm2#L79689):**

```lm2
image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
```

**Реализация C:** [svgtiny.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1313)

Источник: [svgtiny.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1310) · [svgtiny.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-67) · [Адаптер LMX: image.lm2:79673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79673) · [svgtiny.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1310)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Исходник C: svgtiny.h:67 (libsvgtiny: svgtiny_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-67) · [Адаптер LMX: image.lm2:79673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79673)

<a id="scenario-more_data_svgtiny_rectangle"></a>
**Превратить прямоугольник SVG в контур**

Разберём SVG с красным прямоугольником. libsvgtiny выдаёт геометрические контуры и цвет заполнения, которые можно передать собственному рисующему коду.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libsvgtiny.lm2"

SvgtinyRectangle:
    return: int
    run:
        []char: svgSource := "<svg xmlns='http://www.w3.org/2000/svg' width='100' height='50'><rect x='1' y='2' width='10' height='20' fill='red'/></svg>\0"
        @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram := image\svg\svgtiny_create()
        Standard\assert(diagram != 0)
        Standard\assert(image\svg\svgtiny_parse(diagram, @svgSource[0], Standard\strlen(@svgSource[0]), "file:///rectangle.svg", 100, 50) = SvgtinyNative\svgtiny_OK())
        Standard\assert(diagram\width = 100 && diagram\height = 50 && diagram\shape_count = 1)
        Standard\assert(diagram\shape[0]\fill = SvgtinyNative\rgb(255, 0, 0))
        Standard\assert(diagram\shape[0]\path_length > 0 && diagram\shape[0]\path[0] = SvgtinyNative\svgtiny_PATH_MOVE())
        image\svg\svgtiny_free(diagram)
        Standard\puts("SVG 100 x 50: one red rectangle path")
        return: 0
```

Проверим размер рисунка 100×50, единственный контур и красное заполнение. Начальная команда контура — перемещение пера; освобождение диаграммы удаляет все её формы.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.lm3&lang=ru&ref=main#line-1)
