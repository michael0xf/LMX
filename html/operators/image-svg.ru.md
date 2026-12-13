# Векторные изображения SVG

Векторные изображения SVG — библиотека LibSVGTiny.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\svg`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibSVGTiny | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L79670) | Разбор поддерживаемого подмножества SVG в диаграмму путей, текста и цветов с явным владением диаграммой. |

<a id="purpose-operations"></a>
## Разбор SVG в векторные фигуры

Парсер SVG создаёт набор векторных фигур и путей. Сначала выделите diagram, разберите текст и используйте полученную геометрию; после обработки освободите diagram вместе с его фигурами.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `width`, `height` | Размер viewport в пикселях, используемый при разборе SVG. |
| `diagram`, `svg` | Описание диаграммы для заполнения или освобождения. |
| `buffer`, `size` | Исходные байты SVG и их длина. |
| `url` | Базовый адрес документа. |

- [`image\svg\svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L79699)

  Создайте новую structure svgtiny_diagram.

  **Форма вызова [`svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L79699):**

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

  **Реализация C:** [svgtiny.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1300)

  Источник: [svgtiny.c:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1297) · [svgtiny.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:79693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79693)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_6cf4d2e35be6982c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Исходник C: svgtiny.h:66 (libsvgtiny: svgtiny_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:79693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79693)

- [`image\svg\svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L79710)

  Освободите всю memory, используемую диаграммой.

  **Форма вызова [`svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L79710):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_free(input_svg)
  ```

  **Реализация C:** [svgtiny.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1356)

  Источник: [svgtiny.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1353) · [svgtiny.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-70) · [Адаптер LMX: image.lm2:79704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79704)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_352a1c0fb5fe6ac7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Исходник C: svgtiny.h:70 (libsvgtiny: svgtiny_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-70) · [Адаптер LMX: image.lm2:79704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79704)

- [`image\svg\svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L79689)

  Разобрать блок memory на svgtiny_diagram.

  **Форма вызова [`svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L79689):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
  ```

  **Реализация C:** [svgtiny.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1313)

  Источник: [svgtiny.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1310) · [svgtiny.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-67) · [Адаптер LMX: image.lm2:79673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79673)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_58bd4a7e8160fa7a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Исходник C: svgtiny.h:67 (libsvgtiny: svgtiny_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=ru#line-67) · [Адаптер LMX: image.lm2:79673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79673)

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_58bd4a7e8160fa7a"></a>
### Пример на LMX · `svgtiny_parse`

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

[`svgtiny_parse`](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_58bd4a7e8160fa7a) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L77) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L113)

**Практические примеры**

- [Превратить прямоугольник SVG в контур](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#scenario-more_data_svgtiny_rectangle)
