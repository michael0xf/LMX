# Векторные изображения SVG

Векторные изображения SVG — библиотека LibSVGTiny.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\svg`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibSVGTiny | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L80350) | Разбор поддерживаемого подмножества SVG в диаграмму путей, текста и цветов с явным владением диаграммой. |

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

- [`image\svg\svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L80379)

  Создайте новую structure svgtiny_diagram.

  **Форма вызова [`svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L80379):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_create()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [svgtiny.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1300)

  Источник: [svgtiny.c:1297](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1297) · [svgtiny.h:66](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_6cf4d2e35be6982c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Репозиторий: libsvgtiny: svgtiny_create](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)

- [`image\svg\svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L80389)

  Освободите всю memory, используемую диаграммой.

  **Форма вызова [`svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L80389):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_free(input_svg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [svgtiny.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1356)

  Источник: [svgtiny.c:1353](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1353) · [svgtiny.h:70](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_352a1c0fb5fe6ac7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Репозиторий: libsvgtiny: svgtiny_free](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)

- [`image\svg\svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L80369)

  Разобрать блок memory на svgtiny_diagram.

  **Форма вызова [`svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L80369):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [svgtiny.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1313)

  Источник: [svgtiny.c:1310](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1310) · [svgtiny.h:67](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#method-capi_58bd4a7e8160fa7a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Репозиторий: libsvgtiny: svgtiny_parse](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)

<a id="example-capi_58bd4a7e8160fa7a"></a>
### Шаблон вызова: `image\svg\svgtiny_parse`

Разбор одного прямоугольника SVG 16 × 8 с получением одной фигуры.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram
        const_char_ptr: buffer
        size_t: size
        const_char_ptr: url
        int: width
        int: height
        return: image\svg\libsvgtiny\svgtiny_code
        run:
            return: image\svg\svgtiny_parse(diagram buffer size url width height)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `diagram` | Fresh diagram from svgtiny_create; require non-null before parsing. |
| `buffer` | Exactly the 108 ASCII bytes: <svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg> |
| `size` | `108` — Actual SVG byte count, excluding any NUL. |
| `url` | NUL-terminated fixture identifier "lmx-test.svg"; the retained implementation does not fetch this URL. |
| `width` | `16` — Viewport fallback width. |
| `height` | `8` — Viewport fallback height. |

Условия этого примера:

- Admit the svgtiny_code enum projection and release the diagram with svgtiny_free after observing its shapes.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe diagram.shape_count after successful parsing. | `1` |
| Observe diagram.width. | `16` |
| Observe diagram.height. | `8` |

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L77) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L113)

Статус исполнения проверок: `NOT_RUN`.
