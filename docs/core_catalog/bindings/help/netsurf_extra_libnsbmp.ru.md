# netsurf_extra:libnsbmp — справка по методам

Закреплённая версия исходников: `0.1.7`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_8759baff11e227d5"></a>
## `bmp_analyse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для анализа. |
| `size` | `size_t` | Размер данных в cdata. |
| `data` | `@uint8_t` | Исходные данные растрового изображения. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_analyse ( bmp_image * bmp , size_t size , uint8_t * data )
```

Проанализируйте BMP перед декодированием.

Это позволит отсканировать предоставленные данные и выполнить проверку, чтобы убедиться, что данные являются допустимыми BMP, и подготовит structure растрового изображения, готовую к декодированию.

Эту function необходимо вызвать и вернуть BMP_OK перед bmp_decode(), поскольку она подготавливает внутреннее состояние bmp для процесса декодирования.

экспортированный интерфейс, описанный в libnsbmp.h

**Результат:** BMP_OK в случае успеха или error code в случае сбоя.

**Форма вызова [`bmp_analyse`](../image.lm2#L67149):**

```lm2
image\libnsbmp\bmp_analyse(input_bmp input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1239)

Источник: [libnsbmp.c:1238](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1238) · [libnsbmp.h:161](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L161) · [libnsbmp.h:175](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L175)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_analyse](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L175)


<a id="method-capi_34ba4595c35d5d30"></a>
## `bmp_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | Растровое изображение для инициализации |
| `callbacks` | `@bmp_bitmap_callback_vt` | callback, которые библиотека будет вызывать при операциях. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_create ( bmp_image * bmp , bmp_bitmap_callback_vt * callbacks )
```

Инициализирует растровое изображение, готовое к его анализу.

экспортированный интерфейс, описанный в libnsbmp.h

**Результат:** BMP_OK в случае успеха или соответствующий error code.

**Форма вызова [`bmp_create`](../image.lm2#L67133):**

```lm2
image\libnsbmp\bmp_create(input_bmp input_callbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1215)

Источник: [libnsbmp.c:1213](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1213) · [libnsbmp.h:142](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L142) · [libnsbmp.h:149](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L149)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_create](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L149)


<a id="method-capi_61e3e1c3a25bfd45"></a>
## `bmp_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для декодирования |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_decode ( bmp_image * bmp )
```

Раскодируйте BMP

Эта function декодирует данные BMP так, что bmp->bitmap является допустимым изображением. Состояние bmp->decoded при выходе устанавливается на TRUE, так что можно легко определить, какие BMP находятся в полностью декодированном состоянии.

экспортированный интерфейс, описанный в libnsbmp.h

**Результат:** BMP_OK об успехе

**Форма вызова [`bmp_decode`](../image.lm2#L67220):**

```lm2
image\libnsbmp\bmp_decode(input_bmp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1276)

Источник: [libnsbmp.c:1275](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1275) · [libnsbmp.h:192](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L192) · [libnsbmp.h:202](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L202)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_decode](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L202)


<a id="method-capi_a70ae5a64bd1bfb3"></a>
## `bmp_decode_trans`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для декодирования |
| `transparent_colour` | `uint32_t` | Заменяющий фоновый цвет пикселей, совпадающих с индексом прозрачности первого пикселя, в режиме ограниченной прозрачности. † |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result bmp_decode_trans ( bmp_image * bmp , uint32_t transparent_colour )
```

Декодируйте BMP с помощью "limited transparency".

Растровые изображения не имеют встроенной поддержки прозрачности.  Однако существует "trick", который используется в некоторых случаях, когда первый пиксель растрового изображения становится "transparency index".  Приложение декодирования может заменить этот index любым цветом фона, который оно выберет, чтобы создать иллюзию прозрачности.

Когда использовать прозрачность, остается на усмотрение приложения декодирования.

экспортированный интерфейс, описанный в libnsbmp.h

**Результат:** BMP_OK об успехе

**Форма вызова [`bmp_decode_trans`](../image.lm2#L67163):**

```lm2
image\libnsbmp\bmp_decode_trans(input_bmp input_transparent_colour)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1343)

Источник: [libnsbmp.c:1342](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1342) · [libnsbmp.h:204](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L204) · [libnsbmp.h:220](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L220) · [libnsbmp.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libnsbmp/src/libnsbmp.c#L1342) · [libnsbmp.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L204)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_decode_trans](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L220)


<a id="method-capi_ddb85dd0680666f7"></a>
## `bmp_finalise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bmp` | `@bmp_image` | образ BMP для завершения. |

```c
void bmp_finalise ( bmp_image * bmp )
```

Завершите BMP перед уничтожением.

экспортированный интерфейс, описанный в libnsbmp.h

**Нативный результат:** `void`.

**Форма вызова [`bmp_finalise`](../image.lm2#L67229):**

```lm2
image\libnsbmp\bmp_finalise(input_bmp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1378)

Источник: [libnsbmp.c:1377](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1377) · [libnsbmp.h:234](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L234) · [libnsbmp.h:239](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L239)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_finalise](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L239)


<a id="method-capi_2baf7620b7ee73b3"></a>
## `ico_analyse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | изображение ICO для анализа |
| `size` | `size_t` | Размер данных в cdata. |
| `data` | `@uint8_t` | Исходные данные растрового изображения. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result ico_analyse ( ico_collection * ico , size_t size , uint8_t * data )
```

Проанализируйте ICO перед декодированием.

Эта function просканирует предоставленные данные и выполнит проверку, чтобы убедиться, что данные являются действительными ICO.

Эту function необходимо вызывать до ico_find().

экспортированный интерфейс, описанный в libnsbmp.h

**Результат:** BMP_OK об успехе

**Форма вызова [`ico_analyse`](../image.lm2#L67193):**

```lm2
image\libnsbmp\ico_analyse(input_ico input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1261)

Источник: [libnsbmp.c:1260](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1260) · [libnsbmp.h:177](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L177) · [libnsbmp.h:190](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_analyse](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L190)


<a id="method-capi_f46fc262fa2a4665"></a>
## `ico_collection_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | Предоставленное вызывающей стороной состояние коллекции значков, инициализируемое обработчиками растра. † |
| `callbacks` | `@bmp_bitmap_callback_vt` | callback, которые библиотека будет вызывать при операциях. |

**Тип результата LMX:** `bmp_result`.

```c
bmp_result ico_collection_create ( ico_collection * ico , bmp_bitmap_callback_vt * callbacks )
```

Инициализирует значок, готовый к анализу значка

экспортированный интерфейс, описанный в libnsbmp.h

**Результат:** BMP_OK в случае успеха или соответствующий error code.

**Форма вызова [`ico_collection_create`](../image.lm2#L67177):**

```lm2
image\libnsbmp\ico_collection_create(input_ico input_callbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1227)

Источник: [libnsbmp.c:1225](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1225) · [libnsbmp.h:151](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L151) · [libnsbmp.h:158](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L158) · [libnsbmp.c:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libnsbmp/src/libnsbmp.c#L1225) · [libnsbmp.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_collection_create](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L158)


<a id="method-capi_84657458d9a27d69"></a>
## `ico_finalise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | образ ICO для завершения, |

```c
void ico_finalise ( ico_collection * ico )
```

Завершите ICO перед уничтожением.

экспортированный интерфейс, описанный в libnsbmp.h

**Нативный результат:** `void`.

**Форма вызова [`ico_finalise`](../image.lm2#L67239):**

```lm2
image\libnsbmp\ico_finalise(input_ico)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1390)

Источник: [libnsbmp.c:1389](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1389) · [libnsbmp.h:241](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L241) · [libnsbmp.h:246](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L246)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_finalise](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L246)


<a id="method-capi_f7586062245cbde5"></a>
## `ico_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ico` | `@ico_collection` | коллекция ICO для изучения |
| `width` | `uint16_t` | предпочтительная ширина (0 для использования ширины заголовка ICO) |
| `height` | `uint16_t` | предпочтительная высота (0 для использования высоты заголовка ICO) |

**Тип результата LMX:** `@bmp_image`.

```c
bmp_image * ico_find ( ico_collection * ico , uint16_t width , uint16_t height )
```

Находит ближайший BMP в коллекции ICO.

Эта function находит BMP с размерами, максимально близкими к указанному набору, среди изображений в коллекции.

экспортированный интерфейс, описанный в libnsbmp.h

**Нативный результат:** `bmp_image *`.

**Форма вызова [`ico_find`](../image.lm2#L67208):**

```lm2
image\libnsbmp\ico_find(input_ico input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libnsbmp.c:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1352)

Источник: [libnsbmp.c:1351](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1351) · [libnsbmp.h:222](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L222) · [libnsbmp.h:232](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L232)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_find](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L232)
