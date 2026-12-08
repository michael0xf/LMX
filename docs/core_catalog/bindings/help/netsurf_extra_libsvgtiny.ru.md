# netsurf_extra:libsvgtiny — справка по методам

Закреплённая версия исходников: `0.1.8`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_6cf4d2e35be6982c"></a>
## `svgtiny_create`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_svgtiny_diagram`.

```c
struct svgtiny_diagram * svgtiny_create ( void )
```

Создайте новую structure svgtiny_diagram.

**Нативный результат:** `struct svgtiny_diagram *`.

**Форма вызова [`svgtiny_create`](../image.lm2#L80379):**

```lm2
image\svg\libsvgtiny\svgtiny_create()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [svgtiny.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1300)

Источник: [svgtiny.c:1297](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1297) · [svgtiny.h:66](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Репозиторий: libsvgtiny: svgtiny_create](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)


<a id="method-capi_352a1c0fb5fe6ac7"></a>
## `svgtiny_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `svg` | `@struct_svgtiny_diagram` | Разобранная диаграмма SVG с фигурами, путями, текстом и выделенной памятью для освобождения. † |

```c
void svgtiny_free ( struct svgtiny_diagram * svg )
```

Освободите всю memory, используемую диаграммой.

**Нативный результат:** `void`.

**Форма вызова [`svgtiny_free`](../image.lm2#L80389):**

```lm2
image\svg\libsvgtiny\svgtiny_free(input_svg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [svgtiny.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1356)

Источник: [svgtiny.c:1353](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1353) · [svgtiny.h:70](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70) · [svgtiny.c:1353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsvgtiny/src/svgtiny.c#L1353)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Репозиторий: libsvgtiny: svgtiny_free](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)


<a id="method-capi_58bd4a7e8160fa7a"></a>
## `svgtiny_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `diagram` | `@struct_svgtiny_diagram` | Объект диаграммы, принимающий разобранные фигуры и геометрию SVG. † |
| `buffer` | `const_char_ptr` | Входные байты документа SVG. † |
| `size` | `size_t` | Длина входа SVG в байтах. † |
| `url` | `const_char_ptr` | URI или URL ресурса, используемого операцией. † |
| `width` | `int` | Доступная ширина области отображения для разрешения размеров SVG. † |
| `height` | `int` | Доступная высота области отображения для разрешения размеров SVG. † |

**Тип результата LMX:** `svgtiny_code`.

```c
svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )
```

Разобрать блок memory на svgtiny_diagram.

**Нативный результат:** `svgtiny_code`.

**Форма вызова [`svgtiny_parse`](../image.lm2#L80369):**

```lm2
image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [svgtiny.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=ru#line-1313)

Источник: [svgtiny.c:1310](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1310) · [svgtiny.h:67](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67) · [svgtiny.c:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsvgtiny/src/svgtiny.c#L1310)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: SVG](https://ru.wikipedia.org/wiki/SVG) · [Репозиторий: libsvgtiny: svgtiny_parse](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)
