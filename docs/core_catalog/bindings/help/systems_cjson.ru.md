# systems:cjson — справка по методам

Закреплённая версия исходников: `v1.7.19`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a07c7d30624aa936"></a>
## `cJSONUtils_AddPatchToArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `operation` | `const_char_ptr_const` | Имя операции JSON Patch, например add, remove либо replace. † |
| `path` | `const_char_ptr_const` | JSON Pointer, указывающий место изменения операцией исправления. † |
| `value` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )
```

Утилита для создания записей array патчей.

**Нативный результат:** `void`.

**Форма вызова [`cJSONUtils_AddPatchToArray`](../document.lm2#L64022):**

```lm2
document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1136)

Источник: [cJSON_Utils.h:41](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L41) · [cJSON_Utils.h:42](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_AddPatchToArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)


<a id="method-capi_6f3e6a0190bcb582"></a>
## `cJSONUtils_ApplyPatches`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patches` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )
```

Возвращает 0 в случае успеха.

**Нативный результат:** `int`.

**Форма вызова [`cJSONUtils_ApplyPatches`](../document.lm2#L63902):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1038)

Источник: [cJSON_Utils.h:43](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L43) · [cJSON_Utils.h:44](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_ApplyPatches](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)


<a id="method-capi_0d65ca09e311aefb"></a>
## `cJSONUtils_ApplyPatchesCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patches` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )
```

**Нативный результат:** `int`.

**Форма вызова [`cJSONUtils_ApplyPatchesCaseSensitive`](../document.lm2#L63908):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1067)

Источник: [cJSON_Utils.h:45](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_ApplyPatchesCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)


<a id="method-capi_49935e5612b8f5ae"></a>
## `cJSONUtils_FindPointerFromObjectTo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `target` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )
```

Учитывая корневой object и целевой object, создайте pointer от одного к другому.

**Нативный результат:** `char *`.

**Форма вызова [`cJSONUtils_FindPointerFromObjectTo`](../document.lm2#L63829):**

```lm2
document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-198)

Источник: [cJSON_Utils.h:77](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L77) · [cJSON_Utils.h:78](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_FindPointerFromObjectTo](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)


<a id="method-capi_fb19933555533426"></a>
## `cJSONUtils_GenerateMergePatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )
```

примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GenerateMergePatch`](../document.lm2#L63679):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1473)

Источник: [cJSON_Utils.h:73](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L73) · [cJSON_Utils.h:74](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_GenerateMergePatch](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)


<a id="method-capi_fdea25977f4a30bd"></a>
## `cJSONUtils_GenerateMergePatchCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GenerateMergePatchCaseSensitive`](../document.lm2#L63685):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1478)

Источник: [cJSON_Utils.h:75](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_GenerateMergePatchCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)


<a id="method-capi_da0dc2df211ea13d"></a>
## `cJSONUtils_GeneratePatches`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )
```

примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GeneratePatches`](../document.lm2#L63692):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1281)

Источник: [cJSON_Utils.h:38](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L38) · [cJSON_Utils.h:39](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_GeneratePatches](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)


<a id="method-capi_c1342475a3494547"></a>
## `cJSONUtils_GeneratePatchesCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GeneratePatchesCaseSensitive`](../document.lm2#L63698):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1296)

Источник: [cJSON_Utils.h:40](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_GeneratePatchesCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)


<a id="method-capi_1489abc5688aab5d"></a>
## `cJSONUtils_GetPointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `pointer` | `const_char_ptr` | Путь JSON Pointer, определяющий значение внутри документа. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )
```

Реализовать спецификацию RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GetPointer`](../document.lm2#L63921):**

```lm2
document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-348)

Источник: [cJSON_Utils.h:33](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L33) · [cJSON_Utils.h:34](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_GetPointer](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)


<a id="method-capi_1081368bfd397ef5"></a>
## `cJSONUtils_GetPointerCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `pointer` | `const_char_ptr` | Путь JSON Pointer, определяющий значение внутри документа. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GetPointerCaseSensitive`](../document.lm2#L63927):**

```lm2
document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-353)

Источник: [cJSON_Utils.h:35](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_GetPointerCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)


<a id="method-capi_3027d21dc7dec654"></a>
## `cJSONUtils_MergePatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patch` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )
```

цель будет изменена патчем. return value — новый PTR для цели.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_MergePatch`](../document.lm2#L64191):**

```lm2
document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1381)

Источник: [cJSON_Utils.h:69](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L69) · [cJSON_Utils.h:70](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_MergePatch](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)


<a id="method-capi_5e58eb7d4eeafcb5"></a>
## `cJSONUtils_MergePatchCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patch` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_MergePatchCaseSensitive`](../document.lm2#L64197):**

```lm2
document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1386)

Источник: [cJSON_Utils.h:71](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_MergePatchCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)


<a id="method-capi_fefb9b455083d88c"></a>
## `cJSONUtils_SortObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )
```

Сортирует member object в алфавитном порядке.

**Нативный результат:** `void`.

**Форма вызова [`cJSONUtils_SortObject`](../document.lm2#L63707):**

```lm2
document\json\cjson\cJSONUtils_SortObject(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1311)

Источник: [cJSON_Utils.h:80](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L80) · [cJSON_Utils.h:81](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_SortObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)


<a id="method-capi_9981830564d954f0"></a>
## `cJSONUtils_SortObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSONUtils_SortObjectCaseSensitive`](../document.lm2#L63712):**

```lm2
document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON_Utils.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1316)

Источник: [cJSON_Utils.h:82](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSONUtils_SortObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)


<a id="method-capi_c928ad112b484a48"></a>
## `cJSON_AddArrayToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddArrayToObject`](../document.lm2#L63939):**

```lm2
document\json\cjson\AddArrayToObject(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2231)

Источник: [cJSON.h:278](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddArrayToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)


<a id="method-capi_ae503c3f6aa00f53"></a>
## `cJSON_AddBoolToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `boolean` | `const_cJSON_bool` | Логическое значение, представляемое создаваемым узлом JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddBoolToObject`](../document.lm2#L63979):**

```lm2
document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2171)

Источник: [cJSON.h:273](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddBoolToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)


<a id="method-capi_619bfe8fef63a269"></a>
## `cJSON_AddFalseToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddFalseToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_AddFalseToObject`](../document.lm2#L63945):**

```lm2
document\json\cjson\AddFalseToObject(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2159)

Источник: [cJSON.h:272](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272) · [test.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L174)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddFalseToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272)


<a id="method-capi_b4e1b120b313bb47"></a>
## `cJSON_AddItemReferenceToArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )
```

Добавить ссылку на элемент в указанный array/object. Используйте это, если вы хотите добавить существующий cJSON к новому cJSON, но не хотите повредить существующий cJSON.

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_AddItemReferenceToArray`](../document.lm2#L64492):**

```lm2
document\json\cjson\AddItemReferenceToArray(input_array input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2115)

Источник: [cJSON.h:234](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L234) · [cJSON.h:235](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddItemReferenceToArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)


<a id="method-capi_ccb9c7b509eb5562"></a>
## `cJSON_AddItemReferenceToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_AddItemReferenceToObject`](../document.lm2#L64257):**

```lm2
document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2125)

Источник: [cJSON.h:236](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddItemReferenceToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)


<a id="method-capi_ef79228db58cf768"></a>
## `cJSON_AddItemToArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToArray ( cJSON * array , cJSON * item )
```

Добавить элемент в указанный array/object.

**Нативный результат:** `cJSON_bool`.

**Фрагмент исходного примера:**

```c

/* Our matrix: */
root = cJSON_CreateArray();
for (i = 0; i < 3; i++)
{
    cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
}

/* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_AddItemToArray`](../document.lm2#L64499):**

```lm2
document\json\cjson\AddItemToArray(input_array input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2046)

Источник: [cJSON.h:227](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L227) · [cJSON.h:228](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddItemToArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228)


<a id="method-capi_a7bba9352476a968"></a>
## `cJSON_AddItemToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObject ( cJSON * object , const char * string , cJSON * item )
```

**Нативный результат:** `cJSON_bool`.

**Фрагмент исходного примера:**

```c

/* Here we construct some JSON standards, from the JSON site. */

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_AddItemToObject`](../document.lm2#L64264):**

```lm2
document\json\cjson\AddItemToObject(input_object input_string input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2104)

Источник: [cJSON.h:229](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddItemToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229)


<a id="method-capi_8f0b8b8e2e420729"></a>
## `cJSON_AddItemToObjectCS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )
```

Используйте это, когда string определенно является константой (т. е. литералом или почти таким же) и определенно переживет object cJSON. предупреждение: при использовании этой function всегда проверяйте, чтобы (item->type & cJSON_StringIsConst) было равно нулю перед записью в `item->string`.

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_AddItemToObjectCS`](../document.lm2#L64274):**

```lm2
document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2110)

Источник: [cJSON.h:230](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L230) · [cJSON.h:233](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddItemToObjectCS](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)


<a id="method-capi_0b051d5f7a7d4b73"></a>
## `cJSON_AddNullToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )
```

Вспомогательные function для одновременного создания и добавления элементов к object. В случае сбоя они возвращают добавленный элемент или NULL.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddNullToObject`](../document.lm2#L63953):**

```lm2
document\json\cjson\AddNullToObject(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2135)

Источник: [cJSON.h:268](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L268) · [cJSON.h:270](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddNullToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)


<a id="method-capi_baa5a20a052977bd"></a>
## `cJSON_AddNumberToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `number` | `const_double` | Числовое значение, сохраняемое в числовом узле JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNumberToObject ( cJSON * const object , const char * const name , const double number )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c
/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_AddNumberToObject`](../document.lm2#L64036):**

```lm2
document\json\cjson\AddNumberToObject(input_object input_name input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2183)

Источник: [cJSON.h:274](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274) · [test.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L172)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddNumberToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274)


<a id="method-capi_ad1fcafe6f903629"></a>
## `cJSON_AddObjectToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddObjectToObject`](../document.lm2#L63959):**

```lm2
document\json\cjson\AddObjectToObject(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2219)

Источник: [cJSON.h:277](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddObjectToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)


<a id="method-capi_2b2aade8d745c3fa"></a>
## `cJSON_AddRawToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `raw` | `const_char_ptr_const` | Уже сериализованный фрагмент JSON, сохраняемый без разбора и экранирования. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddRawToObject`](../document.lm2#L63993):**

```lm2
document\json\cjson\AddRawToObject(input_object input_name input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2207)

Источник: [cJSON.h:276](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddRawToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)


<a id="method-capi_123a39cfe586905a"></a>
## `cJSON_AddStringToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `string` | `const_char_ptr_const` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddStringToObject ( cJSON * const object , const char * const name , const char * const string )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_AddStringToObject`](../document.lm2#L64006):**

```lm2
document\json\cjson\AddStringToObject(input_object input_name input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2195)

Источник: [cJSON.h:275](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275) · [test.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L171)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddStringToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275)


<a id="method-capi_96b4a336b95e6828"></a>
## `cJSON_AddTrueToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const_char_ptr_const` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddTrueToObject`](../document.lm2#L63965):**

```lm2
document\json\cjson\AddTrueToObject(input_object input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2147)

Источник: [cJSON.h:271](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_AddTrueToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)


<a id="method-capi_8f265bd96daedb57"></a>
## `cJSON_Compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `b` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `case_sensitive` | `const_cJSON_bool` | Ненулевое значение сравнивает имена полей объектов с учётом регистра. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )
```

Рекурсивно сравнить два элемента cJSON на предмет равенства. Если a или b имеют значение NULL или недействительны, они будут считаться неравными. case_sensitive определяет, обрабатываются ли ключи object с учетом регистра (1) или без учета регистра (0).

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_Compare`](../document.lm2#L64052):**

```lm2
document\json\cjson\Compare(input_a input_b input_case_sensitive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3057)

Источник: [cJSON.h:259](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L259) · [cJSON.h:261](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Compare](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)


<a id="method-capi_ddc3525e2fb4c934"></a>
## `cJSON_CreateArray`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArray ( void )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

/* Our matrix: */
root = cJSON_CreateArray();
for (i = 0; i < 3; i++)
{
    cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
}

/* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_CreateArray`](../document.lm2#L64448):**

```lm2
document\json\cjson\CreateArray()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2583)

Источник: [cJSON.h:209](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209) · [test.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209)


<a id="method-capi_12d7a6c318ff6b47"></a>
## `cJSON_CreateArrayReference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `child` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateArrayReference`](../document.lm2#L64550):**

```lm2
document\json\cjson\CreateArrayReference(input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2556)

Источник: [cJSON.h:218](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateArrayReference](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)


<a id="method-capi_0ec1f23e77ce61c8"></a>
## `cJSON_CreateBool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `boolean` | `cJSON_bool` | Логическое значение, представляемое создаваемым узлом JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateBool ( cJSON_bool boolean )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateBool`](../document.lm2#L63656):**

```lm2
document\json\cjson\CreateBool(input_boolean)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2479)

Источник: [cJSON.h:204](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateBool](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)


<a id="method-capi_6de62591e40aaef6"></a>
## `cJSON_CreateDoubleArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numbers` | `const_double_ptr` | Входной числовой массив для копирования в числовые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateDoubleArray`](../document.lm2#L64139):**

```lm2
document\json\cjson\CreateDoubleArray(input_numbers input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2686)

Источник: [cJSON.h:224](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateDoubleArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)


<a id="method-capi_8d882cbd2e36b344"></a>
## `cJSON_CreateFalse`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateFalse`](../document.lm2#L64453):**

```lm2
document\json\cjson\CreateFalse()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2468)

Источник: [cJSON.h:203](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateFalse](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)


<a id="method-capi_73a73a8a11767810"></a>
## `cJSON_CreateFloatArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numbers` | `const_float_ptr` | Входной числовой массив для копирования в числовые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateFloatArray`](../document.lm2#L64151):**

```lm2
document\json\cjson\CreateFloatArray(input_numbers input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2646)

Источник: [cJSON.h:223](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateFloatArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)


<a id="method-capi_d868d9881e6c8bea"></a>
## `cJSON_CreateIntArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numbers` | `const_int_ptr` | Входной числовой массив для копирования в числовые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateIntArray ( const int * numbers , int count )
```

Эти утилиты создают array элементов количества. Число parameter не может быть больше количества элементов в числовом array, иначе доступ к array будет за пределами границ.

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c

/* Our matrix: */
root = cJSON_CreateArray();
for (i = 0; i < 3; i++)
{
    cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
}

/* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_CreateIntArray`](../document.lm2#L64165):**

```lm2
document\json\cjson\CreateIntArray(input_numbers input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2606)

Источник: [cJSON.h:220](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L220) · [cJSON.h:222](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateIntArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222)


<a id="method-capi_55eb6cb3082f6b16"></a>
## `cJSON_CreateNull`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )
```

Эти вызовы создают элемент cJSON соответствующего type.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateNull`](../document.lm2#L64459):**

```lm2
document\json\cjson\CreateNull()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2446)

Источник: [cJSON.h:200](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L200) · [cJSON.h:201](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateNull](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)


<a id="method-capi_72fec9bea70cfa89"></a>
## `cJSON_CreateNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num` | `double` | Числовое значение, сохраняемое в числовом узле JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNumber ( double num )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateNumber`](../document.lm2#L63875):**

```lm2
document\json\cjson\CreateNumber(input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2490)

Источник: [cJSON.h:205](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateNumber](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)


<a id="method-capi_06f026ea9c0a7001"></a>
## `cJSON_CreateObject`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObject ( void )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c
volatile double zero = 0.0;

/* Here we construct some JSON standards, from the JSON site. */

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_CreateObject`](../document.lm2#L64464):**

```lm2
document\json\cjson\CreateObject()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2594)

Источник: [cJSON.h:210](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210) · [test.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210)


<a id="method-capi_4572a5afe012f72c"></a>
## `cJSON_CreateObjectReference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `child` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )
```

Создайте object/array, который ссылается только на его элементы, чтобы они не были освобождены cJSON_Delete.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateObjectReference`](../document.lm2#L64556):**

```lm2
document\json\cjson\CreateObjectReference(input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2545)

Источник: [cJSON.h:215](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L215) · [cJSON.h:217](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateObjectReference](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)


<a id="method-capi_15c90a02fae96779"></a>
## `cJSON_CreateRaw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `raw` | `const_char_ptr` | Уже сериализованный фрагмент JSON, сохраняемый без разбора и экранирования. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )
```

необработанный JSON

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateRaw`](../document.lm2#L63840):**

```lm2
document\json\cjson\CreateRaw(input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2566)

Источник: [cJSON.h:207](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L207) · [cJSON.h:208](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateRaw](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)


<a id="method-capi_0896bc4d15671f96"></a>
## `cJSON_CreateString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateString ( const char * string )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c

/* Here we construct some JSON standards, from the JSON site. */

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_CreateString`](../document.lm2#L63849):**

```lm2
document\json\cjson\CreateString(input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2516)

Источник: [cJSON.h:206](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateString](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206)


<a id="method-capi_6a4825ad69241e2d"></a>
## `cJSON_CreateStringArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strings` | `const_char_ptr_const_ptr` | Входной массив строк для копирования в строковые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringArray ( const char * const * strings , int count )
```

**Нативный результат:** `cJSON *`.

**Фрагмент исходного примера:**

```c
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

/* Our "days of the week" array: */
root = cJSON_CreateStringArray(strings, 7);

if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_CreateStringArray`](../document.lm2#L64099):**

```lm2
document\json\cjson\CreateStringArray(input_strings input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2726)

Источник: [cJSON.h:225](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225) · [test.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L185)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateStringArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225)


<a id="method-capi_572f2d4478e81705"></a>
## `cJSON_CreateStringReference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )
```

Создайте string, в которой string значений ссылается на string, чтобы она не была освобождена cJSON_Delete.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateStringReference`](../document.lm2#L63855):**

```lm2
document\json\cjson\CreateStringReference(input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2533)

Источник: [cJSON.h:212](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L212) · [cJSON.h:214](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateStringReference](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)


<a id="method-capi_c22f956b8c477581"></a>
## `cJSON_CreateTrue`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateTrue`](../document.lm2#L64469):**

```lm2
document\json\cjson\CreateTrue()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2457)

Источник: [cJSON.h:202](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_CreateTrue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)


<a id="method-capi_c285911607d0ab37"></a>
## `cJSON_Delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSON_Delete ( cJSON * item )
```

Удалите объект cJSON и все подобъекты.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

/* Our "days of the week" array: */
root = cJSON_CreateStringArray(strings, 7);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_Delete`](../document.lm2#L64508):**

```lm2
document\json\cjson\Delete(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-253)

Источник: [cJSON.h:170](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L170) · [cJSON.h:171](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171) · [test.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L179)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Delete](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171)


<a id="method-capi_5516e9f341108c34"></a>
## `cJSON_DeleteItemFromArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `which` | `int` | Позиция элемента массива JSON для доступа либо изменения, начиная с нуля. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromArray ( cJSON * array , int which )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_DeleteItemFromArray`](../document.lm2#L64329):**

```lm2
document\json\cjson\DeleteItemFromArray(input_array input_which)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2289)

Источник: [cJSON.h:241](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DeleteItemFromArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)


<a id="method-capi_6a81a6b560582431"></a>
## `cJSON_DeleteItemFromObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_DeleteItemFromObject`](../document.lm2#L64225):**

```lm2
document\json\cjson\DeleteItemFromObject(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2308)

Источник: [cJSON.h:244](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DeleteItemFromObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)


<a id="method-capi_0f9e66223f1bfa29"></a>
## `cJSON_DeleteItemFromObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_DeleteItemFromObjectCaseSensitive`](../document.lm2#L64231):**

```lm2
document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2313)

Источник: [cJSON.h:245](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DeleteItemFromObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)


<a id="method-capi_96fd59068a047c58"></a>
## `cJSON_DetachItemFromArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `which` | `int` | Позиция элемента массива JSON для доступа либо изменения, начиная с нуля. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromArray ( cJSON * array , int which )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemFromArray`](../document.lm2#L64319):**

```lm2
document\json\cjson\DetachItemFromArray(input_array input_which)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2279)

Источник: [cJSON.h:240](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DetachItemFromArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)


<a id="method-capi_b7e2e074353e57a1"></a>
## `cJSON_DetachItemFromObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemFromObject`](../document.lm2#L64209):**

```lm2
document\json\cjson\DetachItemFromObject(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2294)

Источник: [cJSON.h:242](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DetachItemFromObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)


<a id="method-capi_a7e695f9f8d08be0"></a>
## `cJSON_DetachItemFromObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemFromObjectCaseSensitive`](../document.lm2#L64215):**

```lm2
document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2301)

Источник: [cJSON.h:243](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DetachItemFromObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)


<a id="method-capi_c0efa9342246610d"></a>
## `cJSON_DetachItemViaPointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )
```

Удалить/отсоединить элементы из array/object.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemViaPointer`](../document.lm2#L64178):**

```lm2
document\json\cjson\DetachItemViaPointer(input_parent input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2243)

Источник: [cJSON.h:238](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L238) · [cJSON.h:239](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_DetachItemViaPointer](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)


<a id="method-capi_bc19b8166d03b36f"></a>
## `cJSON_Duplicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `recurse` | `cJSON_bool` | Ненулевое значение рекурсивно копирует дочерние узлы вместе с выбранным узлом. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )
```

Дублирование элемента cJSON

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_Duplicate`](../document.lm2#L64382):**

```lm2
document\json\cjson\Duplicate(input_item input_recurse)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2769)

Источник: [cJSON.h:254](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L254) · [cJSON.h:255](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Duplicate](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)


<a id="method-capi_7ab11c51415909db"></a>
## `cJSON_GetArrayItem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `index` | `int` | Позиция элемента массива JSON для доступа либо изменения, начиная с нуля. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )
```

Получите номер элемента "index" из array "array". Возвращает NULL в случае неудачи.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_GetArrayItem`](../document.lm2#L64407):**

```lm2
document\json\cjson\GetArrayItem(input_array input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1926)

Источник: [cJSON.h:175](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L175) · [cJSON.h:176](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetArrayItem](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)


<a id="method-capi_7996a557560719f4"></a>
## `cJSON_GetArraySize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `int`.

```c
CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )
```

Возвращает количество элементов в array (или object).

**Нативный результат:** `int`.

**Форма вызова [`cJSON_GetArraySize`](../document.lm2#L64541):**

```lm2
document\json\cjson\GetArraySize(input_array)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1884)

Источник: [cJSON.h:173](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L173) · [cJSON.h:174](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetArraySize](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)


<a id="method-capi_34d6625128c4b72a"></a>
## `cJSON_GetErrorPtr`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )
```

Для анализа неудачных парсов. Это возвращает pointer на ошибку синтаксического анализа. Вам, вероятно, придется просмотреть несколько символов назад, чтобы понять это. Определяется, когда cJSON_Parse() возвращает 0. 0 , когда cJSON_Parse() завершается успешно.

**Нативный результат:** `const char *`.

**Форма вызова [`cJSON_GetErrorPtr`](../document.lm2#L64434):**

```lm2
document\json\cjson\GetErrorPtr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-94)

Источник: [cJSON.h:181](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L181) · [cJSON.h:182](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetErrorPtr](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)


<a id="method-capi_298964f847a81abd"></a>
## `cJSON_GetNumberValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )
```

**Нативный результат:** `double`.

**Форма вызова [`cJSON_GetNumberValue`](../document.lm2#L63807):**

```lm2
document\json\cjson\GetNumberValue(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-109)

Источник: [cJSON.h:186](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetNumberValue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)


<a id="method-capi_4fc6f4796a64735d"></a>
## `cJSON_GetObjectItem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr_const` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )
```

Получите предмет "string" с object. Нечувствителен к регистру.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_GetObjectItem`](../document.lm2#L64065):**

```lm2
document\json\cjson\GetObjectItem(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1968)

Источник: [cJSON.h:177](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L177) · [cJSON.h:178](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetObjectItem](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)


<a id="method-capi_d0b754680b26cd14"></a>
## `cJSON_GetObjectItemCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr_const` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_GetObjectItemCaseSensitive`](../document.lm2#L64071):**

```lm2
document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1973)

Источник: [cJSON.h:179](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetObjectItemCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)


<a id="method-capi_262fa54ff6113e0d"></a>
## `cJSON_GetStringValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )
```

Проверьте type элемента и верните его значение

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_GetStringValue`](../document.lm2#L63817):**

```lm2
document\json\cjson\GetStringValue(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-99)

Источник: [cJSON.h:184](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L184) · [cJSON.h:185](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_GetStringValue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)


<a id="method-capi_0c8915191b68c279"></a>
## `cJSON_HasObjectItem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_HasObjectItem`](../document.lm2#L64394):**

```lm2
document\json\cjson\HasObjectItem(input_object input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1978)

Источник: [cJSON.h:180](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_HasObjectItem](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)


<a id="method-capi_df737a5add77b3f8"></a>
## `cJSON_InitHooks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hooks` | `@cJSON_Hooks` | Пара обработчиков выделения и освобождения памяти cJSON. † |

```c
CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )
```

Предоставьте function malloc, realloc и free для cJSON.

**Нативный результат:** `void`.

**Форма вызова [`cJSON_InitHooks`](../document.lm2#L64518):**

```lm2
document\json\cjson\InitHooks(input_hooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-209)

Источник: [cJSON.h:149](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L149) · [cJSON.h:150](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_InitHooks](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)


<a id="method-capi_0f91941d3da3dfc9"></a>
## `cJSON_InsertItemInArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `which` | `int` | Позиция элемента массива JSON для доступа либо изменения, начиная с нуля. † |
| `newitem` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_InsertItemInArray ( cJSON * array , int which , cJSON * newitem )
```

Обновить элементы array.

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_InsertItemInArray`](../document.lm2#L64344):**

```lm2
document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2319)

Источник: [cJSON.h:247](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L247) · [cJSON.h:248](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_InsertItemInArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)


<a id="method-capi_40f72071b318024b"></a>
## `cJSON_IsArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsArray`](../document.lm2#L63752):**

```lm2
document\json\cjson\IsArray(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3027)

Источник: [cJSON.h:196](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)


<a id="method-capi_6a0ddea37a20d74e"></a>
## `cJSON_IsBool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsBool`](../document.lm2#L63757):**

```lm2
document\json\cjson\IsBool(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2988)

Источник: [cJSON.h:192](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsBool](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)


<a id="method-capi_c571cb2e33aa3ded"></a>
## `cJSON_IsFalse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsFalse`](../document.lm2#L63762):**

```lm2
document\json\cjson\IsFalse(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2967)

Источник: [cJSON.h:190](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsFalse](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)


<a id="method-capi_f6edb7b8f71c3b58"></a>
## `cJSON_IsInvalid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )
```

Эти function проверяют type элемента.

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsInvalid`](../document.lm2#L63768):**

```lm2
document\json\cjson\IsInvalid(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2957)

Источник: [cJSON.h:188](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L188) · [cJSON.h:189](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsInvalid](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)


<a id="method-capi_947bbfc53ed53b1c"></a>
## `cJSON_IsNull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsNull`](../document.lm2#L63773):**

```lm2
document\json\cjson\IsNull(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2997)

Источник: [cJSON.h:193](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsNull](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)


<a id="method-capi_b9de74b4c3d2ce70"></a>
## `cJSON_IsNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsNumber`](../document.lm2#L63778):**

```lm2
document\json\cjson\IsNumber(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3007)

Источник: [cJSON.h:194](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsNumber](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)


<a id="method-capi_a563c3dcd6c9d40b"></a>
## `cJSON_IsObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsObject`](../document.lm2#L63783):**

```lm2
document\json\cjson\IsObject(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3037)

Источник: [cJSON.h:197](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)


<a id="method-capi_3c12740fda6d7661"></a>
## `cJSON_IsRaw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsRaw`](../document.lm2#L63788):**

```lm2
document\json\cjson\IsRaw(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3047)

Источник: [cJSON.h:198](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsRaw](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)


<a id="method-capi_cfea6d78c22a84c5"></a>
## `cJSON_IsString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsString`](../document.lm2#L63793):**

```lm2
document\json\cjson\IsString(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3017)

Источник: [cJSON.h:195](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsString](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)


<a id="method-capi_451fad2f91a06a8f"></a>
## `cJSON_IsTrue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsTrue`](../document.lm2#L63798):**

```lm2
document\json\cjson\IsTrue(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2977)

Источник: [cJSON.h:191](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_IsTrue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)


<a id="method-capi_b9b4174e0abfe58c"></a>
## `cJSON_Minify`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@char` | Изменяемый текст JSON, из которого на месте удаляются незначащие пробелы и поддерживаемые комментарии. † |

```c
CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )
```

Уменьшите string, удалите из string пустые символы (например, ' ', '\t', '\r', '\n') ). pointer ввода json не может указывать на область адреса, доступную read-only, например строковую константу, но должен указывать на область адреса, доступную для чтения и записи.

**Нативный результат:** `void`.

**Форма вызова [`cJSON_Minify`](../document.lm2#L64530):**

```lm2
document\json\cjson\Minify(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2909)

Источник: [cJSON.h:263](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L263) · [cJSON.h:266](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Minify](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)


<a id="method-capi_c222152e596a3f84"></a>
## `cJSON_Parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Входной текст JSON для разбора в дерево значений. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )
```

Укажите блок JSON, и он вернет object cJSON, который вы можете запросить.

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_Parse`](../document.lm2#L63865):**

```lm2
document\json\cjson\Parse(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1222)

Источник: [cJSON.h:153](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L153) · [cJSON.h:154](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Parse](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)


<a id="method-capi_38d234b288ea6b0c"></a>
## `cJSON_ParseWithLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Входной текст JSON для разбора в дерево значений. † |
| `buffer_length` | `size_t` | Число доступных байтов входного буфера JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_ParseWithLength`](../document.lm2#L64111):**

```lm2
document\json\cjson\ParseWithLength(input_value input_buffer_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1227)

Источник: [cJSON.h:155](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ParseWithLength](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)


<a id="method-capi_2f39b2e2b0a8865a"></a>
## `cJSON_ParseWithLengthOpts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Входной текст JSON для разбора в дерево значений. † |
| `buffer_length` | `size_t` | Число доступных байтов входного буфера JSON. † |
| `return_parse_end` | `const_char_ptr_ptr` | Принимает позицию после разобранного значения либо позицию ошибки при неудаче. † |
| `require_null_terminated` | `cJSON_bool` | Ненулевое значение требует завершающего нуля после разобранного значения JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_ParseWithLengthOpts`](../document.lm2#L64127):**

```lm2
document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1142)

Источник: [cJSON.h:159](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ParseWithLengthOpts](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)


<a id="method-capi_dd90774df991f74c"></a>
## `cJSON_ParseWithOpts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Входной текст JSON для разбора в дерево значений. † |
| `return_parse_end` | `const_char_ptr_ptr` | Принимает позицию после разобранного значения либо позицию ошибки при неудаче. † |
| `require_null_terminated` | `cJSON_bool` | Ненулевое значение требует завершающего нуля после разобранного значения JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

Если передать pointer в return_parse_end и разбор завершится ошибкой, в return_parse_end будет записан pointer на место ошибки, совпадающий с результатом cJSON_GetErrorPtr().

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_ParseWithOpts`](../document.lm2#L64087):**

```lm2
document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1126)

Источник: [cJSON.h:157](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L157) · [cJSON.h:158](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ParseWithOpts](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)


<a id="method-capi_daa1ad85f1c3d335"></a>
## `cJSON_Print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_Print ( const cJSON * item )
```

Преобразуйте объект cJSON в текст для передачи/хранения.

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
char *buf_fail = NULL;
size_t len = 0;
size_t len_fail = 0;

/* formatted print */
out = cJSON_Print(root);

/* create buffer to succeed */
/* the extra 5 bytes are because of inaccuracies when reserving memory */
len = strlen(out) + 5;
buf = (char*)malloc(len);
if (buf == NULL)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_Print`](../document.lm2#L64566):**

```lm2
document\json\cjson\Print(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1302)

Источник: [cJSON.h:161](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L161) · [cJSON.h:162](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162) · [test.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L53)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Print](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162)


<a id="method-capi_637eec934817bced"></a>
## `cJSON_PrintBuffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `prebuffer` | `int` | Начальная оценка вместимости выходного буфера в байтах до автоматического расширения. † |
| `fmt` | `cJSON_bool` | Ненулевое значение запрашивает форматированный вывод с отступами и пробелами. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )
```

Преобразуйте объект cJSON в текст, используя стратегию буферизации. prebuffer — это предположение об окончательном размере. хорошее угадывание уменьшает перераспределение. fmt=0 дает неформатированное значение, =1 дает отформатированное

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_PrintBuffered`](../document.lm2#L64423):**

```lm2
document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1312)

Источник: [cJSON.h:165](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L165) · [cJSON.h:166](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_PrintBuffered](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)


<a id="method-capi_f95daf60173b78e0"></a>
## `cJSON_PrintPreallocated`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `buffer` | `@char` | Предоставленный вызывающим кодом буфер для сериализованного текста JSON. † |
| `length` | `const_int` | Вместимость предоставленного выходного буфера в байтах. † |
| `format` | `const_cJSON_bool` | Ненулевое значение запрашивает читаемый вывод с отступами. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_PrintPreallocated ( cJSON * item , char * buffer , const int length , const cJSON_bool format )
```

примечание: cJSON не всегда дает 100% точную оценку объема memory, который он будет использовать, поэтому в целях безопасности выделяйте 5 byte больше, чем вам действительно нужно.

**Нативный результат:** `cJSON_bool`.

**Фрагмент исходного примера:**

```c
    printf("Failed to allocate memory.\n");
    exit(1);
}

/* Print to buffer */
if (!cJSON_PrintPreallocated(root, buf, (int)len, 1)) {
    printf("cJSON_PrintPreallocated failed!\n");
    if (strcmp(out, buf) != 0) {
        printf("cJSON_PrintPreallocated not the same as cJSON_Print!\n");
        printf("cJSON_Print result:\n%s\n", out);
        printf("cJSON_PrintPreallocated result:\n%s\n", buf);
    }
    free(out);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_PrintPreallocated`](../document.lm2#L64369):**

```lm2
document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1343)

Источник: [cJSON.h:168](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L168) · [cJSON.h:169](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169) · [test.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L75)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_PrintPreallocated](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169)


<a id="method-capi_7a063f6659c8e1d6"></a>
## `cJSON_PrintUnformatted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@const_cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )
```

Преобразуйте объект cJSON в текст для передачи/хранения без какого-либо форматирования.

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_PrintUnformatted`](../document.lm2#L64572):**

```lm2
document\json\cjson\PrintUnformatted(input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1307)

Источник: [cJSON.h:163](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L163) · [cJSON.h:164](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_PrintUnformatted](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)


<a id="method-capi_e8fcbd1498ab55f2"></a>
## `cJSON_ReplaceItemInArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `which` | `int` | Позиция элемента массива JSON для доступа либо изменения, начиная с нуля. † |
| `newitem` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInArray ( cJSON * array , int which , cJSON * newitem )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemInArray`](../document.lm2#L64351):**

```lm2
document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2402)

Источник: [cJSON.h:250](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ReplaceItemInArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)


<a id="method-capi_b287c1ebacdd63b8"></a>
## `cJSON_ReplaceItemInObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `newitem` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemInObject`](../document.lm2#L64287):**

```lm2
document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2435)

Источник: [cJSON.h:251](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ReplaceItemInObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)


<a id="method-capi_91544beecd21763f"></a>
## `cJSON_ReplaceItemInObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const_char_ptr` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `newitem` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemInObjectCaseSensitive`](../document.lm2#L64294):**

```lm2
document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2440)

Источник: [cJSON.h:252](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ReplaceItemInObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)


<a id="method-capi_e6ef052750e8a8e5"></a>
## `cJSON_ReplaceItemViaPointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `cJSON_ptr_const` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `replacement` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemViaPointer`](../document.lm2#L63889):**

```lm2
document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:2353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2353)

Источник: [cJSON.h:249](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_ReplaceItemViaPointer](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)


<a id="method-capi_64fd9ff7160b37f2"></a>
## `cJSON_SetNumberHelper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `number` | `double` | Числовое значение, сохраняемое в числовом узле JSON. † |

**Тип результата LMX:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )
```

помощник для макроса cJSON_SetNumberValue

**Нативный результат:** `double`.

**Форма вызова [`cJSON_SetNumberHelper`](../document.lm2#L64307):**

```lm2
document\json\cjson\SetNumberHelper(input_object input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-411)

Источник: [cJSON.h:282](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L282) · [cJSON.h:283](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_SetNumberHelper](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)


<a id="method-capi_e0fcbbfe16a474bd"></a>
## `cJSON_SetValuestring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `valuestring` | `const_char_ptr` | Новое строковое значение для копирования в существующий строковый узел JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )
```

Измените строку значений object cJSON_String, вступает в силу только в том случае, если type object — cJSON_String.

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_SetValuestring`](../document.lm2#L64243):**

```lm2
document\json\cjson\SetValuestring(input_object input_valuestring)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-430)

Источник: [cJSON.h:285](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L285) · [cJSON.h:286](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_SetValuestring](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)


<a id="method-capi_f06f233d0a8ebb48"></a>
## `cJSON_Version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
CJSON_PUBLIC ( const char * ) cJSON_Version ( void )
```

возвращает версию cJSON в виде string

**Нативный результат:** `const char *`.

**Фрагмент исходного примера:**

```c
}

int CJSON_CDECL main(void)
{
    /* print the version */
    printf("Version: %s\n", cJSON_Version());

    /* Now some samplecode for building objects concisely: */
    create_objects();

    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`cJSON_Version`](../document.lm2#L64440):**

```lm2
document\json\cjson\Version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [cJSON.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-124)

Источник: [cJSON.h:146](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L146) · [cJSON.h:147](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147) · [test.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L262)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_Version](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147)


<a id="method-capi_82f823ad5301e890"></a>
## `cJSON_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@` | Память настроенного выделителя cJSON для освобождения. † |

```c
CJSON_PUBLIC ( void ) cJSON_free ( void * object )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_free`](../document.lm2#L64478):**

```lm2
document\json\cjson\free(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3187)

Источник: [cJSON.h:300](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_free](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)


<a id="method-capi_a969b97d074e0f05"></a>
## `cJSON_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Число байтов, запрашиваемых у настроенного выделителя cJSON. † |

**Тип результата LMX:** `@`.

```c
CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )
```

object malloc/free, использующие function malloc/free, установленные с помощью cJSON_InitHooks.

**Нативный результат:** `void *`.

**Форма вызова [`cJSON_malloc`](../document.lm2#L64583):**

```lm2
document\json\cjson\malloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cJSON.c:3182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3182)

Источник: [cJSON.h:298](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L298) · [cJSON.h:299](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: cjson: cJSON_malloc](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)
