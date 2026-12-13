# systems:cjson — справка по методам

Закреплённая версия исходников: `v1.7.19`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `cJSON_GetArraySize`

Разберём JSON `[1,2,3]` и убедимся, что получен массив. Найдём индекс последнего элемента, считая с нуля.

```lm2
LastItemIndex:
    const: @document\json\cjson\cJSON: items
    return: int
    run:
        int: length := document\json\cjson\GetArraySize(items)
        return: length - 1
```

В массиве три элемента, поэтому последний индекс равен 2. Для пустого массива метод возвращает −1.

[`cJSON_GetArraySize`](#method-capi_7996a557560719f4)

## Практические примеры

- [Прочитать числовой массив JSON](#scenario-data_json_array_total)
- [Собрать JSON и прочитать его обратно](#scenario-data_json_build_roundtrip)
- [Применить изменения JSON Patch](#scenario-data_json_patch)

## Примеры вызовов

[`cJSONUtils_GeneratePatches`](#worked-capi_da0dc2df211ea13d) · [`cJSON_AddNumberToObject`](#worked-capi_baa5a20a052977bd) · [`cJSON_GetNumberValue`](#worked-capi_298964f847a81abd) · [`cJSON_ParseWithLength`](#worked-capi_38d234b288ea6b0c)

[`cJSON_Print`](#worked-capi_daa1ad85f1c3d335) · [`cJSON_Version`](#worked-capi_f06f233d0a8ebb48)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a07c7d30624aa936"></a>
## `cJSONUtils_AddPatchToArray`

Утилита для создания записей array патчей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `operation` | `const: @char` | Имя операции JSON Patch, например add, remove либо replace. † |
| `path` | `const: @char` | JSON Pointer, указывающий место изменения операцией исправления. † |
| `value` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSONUtils_AddPatchToArray`](../document.lm2#L64080):**

```lm2
document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
```

**Реализация C:** [cJSON_Utils.c:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1136)

Источник: [cJSON_Utils.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:64069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64069) · [cJSON_Utils.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:64069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64069)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:42 (cjson: cJSONUtils_AddPatchToArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:64069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64069)


<a id="method-capi_6f3e6a0190bcb582"></a>
## `cJSONUtils_ApplyPatches`

Возвращает 0 в случае успеха.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patches` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )
```

**Нативный результат:** `int`.

**Форма вызова [`cJSONUtils_ApplyPatches`](../document.lm2#L63960):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
```

**Реализация C:** [cJSON_Utils.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1038)

Источник: [cJSON_Utils.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63952) · [cJSON_Utils.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63952)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:44 (cjson: cJSONUtils_ApplyPatches)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63952)


<a id="method-capi_0d65ca09e311aefb"></a>
## `cJSONUtils_ApplyPatchesCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patches` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )
```

**Нативный результат:** `int`.

**Форма вызова [`cJSONUtils_ApplyPatchesCaseSensitive`](../document.lm2#L63966):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
```

**Реализация C:** [cJSON_Utils.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1067)

Источник: [cJSON_Utils.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63952)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:45 (cjson: cJSONUtils_ApplyPatchesCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63952)

<a id="scenario-data_json_patch"></a>
**Применить изменения JSON Patch**

JSON Patch описывает изменения отдельным массивом операций. Заменим приоритет задачи и добавим ещё одну метку, не собирая всё дерево заново.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JsonPatch:
    return: int
    run:
        []char: taskJson := "{\"priority\":1,\"tags\":[\"todo\"]}\0"
        []char: changesJson := "[{\"op\":\"replace\",\"path\":\"/priority\",\"value\":3},{\"op\":\"add\",\"path\":\"/tags/-\",\"value\":\"review\"}]\0"
        []char: priorityKey := "priority\0"
        []char: tagsKey := "tags\0"
        @document\json\cjson\cJSON: root := document\json\Parse(@taskJson[0])
        @document\json\cjson\cJSON: patch := document\json\Parse(@changesJson[0])
        Standard\assert(root != 0 && patch != 0)
        Standard\assert(document\json\cJSONUtils_ApplyPatchesCaseSensitive(root, patch) = 0)
        Standard\assert(document\json\GetNumberValue(document\json\GetObjectItemCaseSensitive(root, @priorityKey[0])) = 3)
        Standard\assert(document\json\GetArraySize(document\json\GetObjectItemCaseSensitive(root, @tagsKey[0])) = 2)
        @char: encoded := document\json\PrintUnformatted(root)
        Standard\assert(encoded != 0)
        Standard\puts(encoded)
        document\json\free(encoded)
        document\json\Delete(patch)
        document\json\Delete(root)
        return: 0
```

Приоритет становится 3, а массив меток содержит два элемента. Печатаем обновлённый документ и освобождаем как его, так и список изменений.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_49935e5612b8f5ae"></a>
## `cJSONUtils_FindPointerFromObjectTo`

Учитывая корневой object и целевой object, создайте pointer от одного к другому.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `target` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )
```

**Нативный результат:** `char *`.

**Форма вызова [`cJSONUtils_FindPointerFromObjectTo`](../document.lm2#L63887):**

```lm2
document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
```

**Реализация C:** [cJSON_Utils.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-198)

Источник: [cJSON_Utils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:63879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63879) · [cJSON_Utils.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:63879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63879)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:78 (cjson: cJSONUtils_FindPointerFromObjectTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:63879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63879)


<a id="method-capi_fb19933555533426"></a>
## `cJSONUtils_GenerateMergePatch`

примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GenerateMergePatch`](../document.lm2#L63767):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
```

**Реализация C:** [cJSON_Utils.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1473)

Источник: [cJSON_Utils.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759) · [cJSON_Utils.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:74 (cjson: cJSONUtils_GenerateMergePatch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)


<a id="method-capi_fdea25977f4a30bd"></a>
## `cJSONUtils_GenerateMergePatchCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GenerateMergePatchCaseSensitive`](../document.lm2#L63773):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
```

**Реализация C:** [cJSON_Utils.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1478)

Источник: [cJSON_Utils.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:75 (cjson: cJSONUtils_GenerateMergePatchCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)


<a id="method-capi_da0dc2df211ea13d"></a>
## `cJSONUtils_GeneratePatches`

примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GeneratePatches`](../document.lm2#L63780):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
```

<a id="worked-capi_da0dc2df211ea13d"></a>
**Пример на LMX · `cJSONUtils_GeneratePatches`**

Сохраним адрес, возвращённый `cJSONUtils_GeneratePatches`, и проверим его перед обращением к данным.

```lm2
@document\json\cjson\cJSON: address := document\json\cjson\cJSONUtils_GeneratePatches(from to)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [cJSON_Utils.c:1281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1281)

Источник: [cJSON_Utils.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759) · [cJSON_Utils.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:39 (cjson: cJSONUtils_GeneratePatches)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)


<a id="method-capi_c1342475a3494547"></a>
## `cJSONUtils_GeneratePatchesCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `to` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GeneratePatchesCaseSensitive`](../document.lm2#L63786):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
```

**Реализация C:** [cJSON_Utils.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1296)

Источник: [cJSON_Utils.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:40 (cjson: cJSONUtils_GeneratePatchesCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63759)


<a id="method-capi_1489abc5688aab5d"></a>
## `cJSONUtils_GetPointer`

Реализовать спецификацию RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `pointer` | `const: @char` | Путь JSON Pointer, определяющий значение внутри документа. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GetPointer`](../document.lm2#L63979):**

```lm2
document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
```

**Реализация C:** [cJSON_Utils.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-348)

Источник: [cJSON_Utils.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63971) · [cJSON_Utils.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63971)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:34 (cjson: cJSONUtils_GetPointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63971)


<a id="method-capi_1081368bfd397ef5"></a>
## `cJSONUtils_GetPointerCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `pointer` | `const: @char` | Путь JSON Pointer, определяющий значение внутри документа. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_GetPointerCaseSensitive`](../document.lm2#L63985):**

```lm2
document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
```

**Реализация C:** [cJSON_Utils.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-353)

Источник: [cJSON_Utils.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63971)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:35 (cjson: cJSONUtils_GetPointerCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63971)


<a id="method-capi_3027d21dc7dec654"></a>
## `cJSONUtils_MergePatch`

цель будет изменена патчем. return value — новый PTR для цели.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patch` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_MergePatch`](../document.lm2#L64253):**

```lm2
document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
```

**Реализация C:** [cJSON_Utils.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1381)

Источник: [cJSON_Utils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64245) · [cJSON_Utils.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64245)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:70 (cjson: cJSONUtils_MergePatch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64245)


<a id="method-capi_5e58eb7d4eeafcb5"></a>
## `cJSONUtils_MergePatchCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `patch` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSONUtils_MergePatchCaseSensitive`](../document.lm2#L64259):**

```lm2
document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
```

**Реализация C:** [cJSON_Utils.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1386)

Источник: [cJSON_Utils.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64245)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:71 (cjson: cJSONUtils_MergePatchCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64245)


<a id="method-capi_fefb9b455083d88c"></a>
## `cJSONUtils_SortObject`

Сортирует member object в алфавитном порядке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSONUtils_SortObject`](../document.lm2#L63795):**

```lm2
document\json\cjson\cJSONUtils_SortObject(input_object)
```

**Реализация C:** [cJSON_Utils.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1311)

Источник: [cJSON_Utils.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63790) · [cJSON_Utils.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63790)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:81 (cjson: cJSONUtils_SortObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63790)


<a id="method-capi_9981830564d954f0"></a>
## `cJSONUtils_SortObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSONUtils_SortObjectCaseSensitive`](../document.lm2#L63800):**

```lm2
document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
```

**Реализация C:** [cJSON_Utils.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=ru#line-1316)

Источник: [cJSON_Utils.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63790)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON_Utils.h:82 (cjson: cJSONUtils_SortObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63790)


<a id="method-capi_c928ad112b484a48"></a>
## `cJSON_AddArrayToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddArrayToObject`](../document.lm2#L63997):**

```lm2
document\json\cjson\AddArrayToObject(input_object input_name)
```

**Реализация C:** [cJSON.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2231)

Источник: [cJSON.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:278 (cjson: cJSON_AddArrayToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)


<a id="method-capi_ae503c3f6aa00f53"></a>
## `cJSON_AddBoolToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `boolean` | `const: cJSON_bool` | Логическое значение, представляемое создаваемым узлом JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddBoolToObject`](../document.lm2#L64037):**

```lm2
document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
```

**Реализация C:** [cJSON.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2171)

Источник: [cJSON.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:64028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:273 (cjson: cJSON_AddBoolToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:64028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64028)


<a id="method-capi_619bfe8fef63a269"></a>
## `cJSON_AddFalseToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_AddFalseToObject`](../document.lm2#L64003):**

```lm2
document\json\cjson\AddFalseToObject(input_object input_name)
```

**Реализация C:** [cJSON.c:2159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2159)

Источник: [cJSON.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990) · [test.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-174)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:272 (cjson: cJSON_AddFalseToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)


<a id="method-capi_b4e1b120b313bb47"></a>
## `cJSON_AddItemReferenceToArray`

Добавить ссылку на элемент в указанный array/object. Используйте это, если вы хотите добавить существующий cJSON к новому cJSON, но не хотите повредить существующий cJSON.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_AddItemReferenceToArray`](../document.lm2#L64554):**

```lm2
document\json\cjson\AddItemReferenceToArray(input_array input_item)
```

**Реализация C:** [cJSON.c:2115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2115)

Источник: [cJSON.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64545) · [cJSON.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64545)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:235 (cjson: cJSON_AddItemReferenceToArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64545)


<a id="method-capi_ccb9c7b509eb5562"></a>
## `cJSON_AddItemReferenceToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_AddItemReferenceToObject`](../document.lm2#L64319):**

```lm2
document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
```

**Реализация C:** [cJSON.c:2125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2125)

Источник: [cJSON.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:236 (cjson: cJSON_AddItemReferenceToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310)


<a id="method-capi_ef79228db58cf768"></a>
## `cJSON_AddItemToArray`

Добавить элемент в указанный array/object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToArray ( cJSON * array , cJSON * item )
```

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_AddItemToArray`](../document.lm2#L64561):**

```lm2
document\json\cjson\AddItemToArray(input_array input_item)
```

**Реализация C:** [cJSON.c:2046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2046)

Источник: [cJSON.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64545) · [cJSON.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64545) · [test.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-197)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:228 (cjson: cJSON_AddItemToArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64545)


<a id="method-capi_a7bba9352476a968"></a>
## `cJSON_AddItemToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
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

Лицензия примера — MIT.

**Форма вызова [`cJSON_AddItemToObject`](../document.lm2#L64326):**

```lm2
document\json\cjson\AddItemToObject(input_object input_string input_item)
```

**Реализация C:** [cJSON.c:2104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2104)

Источник: [cJSON.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310) · [test.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:229 (cjson: cJSON_AddItemToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310)


<a id="method-capi_8f0b8b8e2e420729"></a>
## `cJSON_AddItemToObjectCS`

Используйте это, когда string определенно является константой (т. е. литералом или почти таким же) и определенно переживет object cJSON. предупреждение: при использовании этой function всегда проверяйте, чтобы (item->type & cJSON_StringIsConst) было равно нулю перед записью в `item->string`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_AddItemToObjectCS`](../document.lm2#L64336):**

```lm2
document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
```

**Реализация C:** [cJSON.c:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2110)

Источник: [cJSON.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310) · [cJSON.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:233 (cjson: cJSON_AddItemToObjectCS)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64310)


<a id="method-capi_0b051d5f7a7d4b73"></a>
## `cJSON_AddNullToObject`

Вспомогательные function для одновременного создания и добавления элементов к object. В случае сбоя они возвращают добавленный элемент или NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddNullToObject`](../document.lm2#L64011):**

```lm2
document\json\cjson\AddNullToObject(input_object input_name)
```

**Реализация C:** [cJSON.c:2135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2135)

Источник: [cJSON.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990) · [cJSON.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:270 (cjson: cJSON_AddNullToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)


<a id="method-capi_baa5a20a052977bd"></a>
## `cJSON_AddNumberToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `number` | `const: double` | Числовое значение, сохраняемое в числовом узле JSON. † |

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_AddNumberToObject`](../document.lm2#L64094):**

```lm2
document\json\cjson\AddNumberToObject(input_object input_name input_number)
```

<a id="worked-capi_baa5a20a052977bd"></a>
**Пример на LMX · `cJSON_AddNumberToObject`**

Сохраним адрес, возвращённый `AddNumberToObject`, и проверим его перед обращением к данным.

```lm2
@document\json\cjson\cJSON: address := document\json\cjson\AddNumberToObject(object name number)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [cJSON.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2183)

Источник: [cJSON.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:64085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64085) · [test.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-172)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:274 (cjson: cJSON_AddNumberToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:64085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64085)


<a id="method-capi_ad1fcafe6f903629"></a>
## `cJSON_AddObjectToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddObjectToObject`](../document.lm2#L64017):**

```lm2
document\json\cjson\AddObjectToObject(input_object input_name)
```

**Реализация C:** [cJSON.c:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2219)

Источник: [cJSON.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:277 (cjson: cJSON_AddObjectToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)


<a id="method-capi_2b2aade8d745c3fa"></a>
## `cJSON_AddRawToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `raw` | `const: @char` | Уже сериализованный фрагмент JSON, сохраняемый без разбора и экранирования. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddRawToObject`](../document.lm2#L64051):**

```lm2
document\json\cjson\AddRawToObject(input_object input_name input_raw)
```

**Реализация C:** [cJSON.c:2207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2207)

Источник: [cJSON.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:64042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64042)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:276 (cjson: cJSON_AddRawToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:64042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64042)


<a id="method-capi_123a39cfe586905a"></a>
## `cJSON_AddStringToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_AddStringToObject`](../document.lm2#L64064):**

```lm2
document\json\cjson\AddStringToObject(input_object input_name input_string)
```

**Реализация C:** [cJSON.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2195)

Источник: [cJSON.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:64055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64055) · [test.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-171)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:275 (cjson: cJSON_AddStringToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:64055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64055)


<a id="method-capi_96b4a336b95e6828"></a>
## `cJSON_AddTrueToObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `name` | `const: @char` | Имя поля объекта, назначаемое добавляемому значению JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_AddTrueToObject`](../document.lm2#L64023):**

```lm2
document\json\cjson\AddTrueToObject(input_object input_name)
```

**Реализация C:** [cJSON.c:2147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2147)

Источник: [cJSON.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:271 (cjson: cJSON_AddTrueToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63990)


<a id="method-capi_8f265bd96daedb57"></a>
## `cJSON_Compare`

Рекурсивно сравнить два элемента cJSON на предмет равенства. Если a или b имеют значение NULL или недействительны, они будут считаться неравными. case_sensitive определяет, обрабатываются ли ключи object с учетом регистра (1) или без учета регистра (0).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `b` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `case_sensitive` | `const: cJSON_bool` | Ненулевое значение сравнивает имена полей объектов с учётом регистра. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_Compare`](../document.lm2#L64110):**

```lm2
document\json\cjson\Compare(input_a input_b input_case_sensitive)
```

**Реализация C:** [cJSON.c:3057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3057)

Источник: [cJSON.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:64099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64099) · [cJSON.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:64099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64099)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:261 (cjson: cJSON_Compare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:64099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64099)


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

Лицензия примера — MIT.

**Форма вызова [`cJSON_CreateArray`](../document.lm2#L64510):**

```lm2
document\json\cjson\CreateArray()
```

**Реализация C:** [cJSON.c:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2583)

Источник: [cJSON.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505) · [test.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-194)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:209 (cjson: cJSON_CreateArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)


<a id="method-capi_12d7a6c318ff6b47"></a>
## `cJSON_CreateArrayReference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `child` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateArrayReference`](../document.lm2#L64612):**

```lm2
document\json\cjson\CreateArrayReference(input_child)
```

**Реализация C:** [cJSON.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2556)

Источник: [cJSON.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64607)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:218 (cjson: cJSON_CreateArrayReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64607)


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

**Форма вызова [`cJSON_CreateBool`](../document.lm2#L63754):**

```lm2
document\json\cjson\CreateBool(input_boolean)
```

**Реализация C:** [cJSON.c:2479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2479)

Источник: [cJSON.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:63749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63749)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:204 (cjson: cJSON_CreateBool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:63749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63749)


<a id="method-capi_6de62591e40aaef6"></a>
## `cJSON_CreateDoubleArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numbers` | `const: @double` | Входной числовой массив для копирования в числовые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateDoubleArray`](../document.lm2#L64201):**

```lm2
document\json\cjson\CreateDoubleArray(input_numbers input_count)
```

**Реализация C:** [cJSON.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2686)

Источник: [cJSON.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:64194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64194)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:224 (cjson: cJSON_CreateDoubleArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:64194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64194)


<a id="method-capi_8d882cbd2e36b344"></a>
## `cJSON_CreateFalse`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateFalse`](../document.lm2#L64515):**

```lm2
document\json\cjson\CreateFalse()
```

**Реализация C:** [cJSON.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2468)

Источник: [cJSON.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:203 (cjson: cJSON_CreateFalse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)


<a id="method-capi_73a73a8a11767810"></a>
## `cJSON_CreateFloatArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numbers` | `const: @float` | Входной числовой массив для копирования в числовые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateFloatArray`](../document.lm2#L64213):**

```lm2
document\json\cjson\CreateFloatArray(input_numbers input_count)
```

**Реализация C:** [cJSON.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2646)

Источник: [cJSON.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:64206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64206)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:223 (cjson: cJSON_CreateFloatArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:64206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64206)


<a id="method-capi_d868d9881e6c8bea"></a>
## `cJSON_CreateIntArray`

Эти утилиты создают array элементов количества. Число parameter не может быть больше количества элементов в числовом array, иначе доступ к array будет за пределами границ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numbers` | `const: @int` | Входной числовой массив для копирования в числовые элементы JSON. † |
| `count` | `int` | Число входных элементов для включения в массив JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateIntArray ( const int * numbers , int count )
```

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_CreateIntArray`](../document.lm2#L64227):**

```lm2
document\json\cjson\CreateIntArray(input_numbers input_count)
```

**Реализация C:** [cJSON.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2606)

Источник: [cJSON.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:64218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64218) · [cJSON.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:64218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64218) · [test.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-197)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:222 (cjson: cJSON_CreateIntArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:64218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64218)


<a id="method-capi_55eb6cb3082f6b16"></a>
## `cJSON_CreateNull`

Эти вызовы создают элемент cJSON соответствующего type.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateNull`](../document.lm2#L64521):**

```lm2
document\json\cjson\CreateNull()
```

**Реализация C:** [cJSON.c:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2446)

Источник: [cJSON.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505) · [cJSON.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:201 (cjson: cJSON_CreateNull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)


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

**Форма вызова [`cJSON_CreateNumber`](../document.lm2#L63933):**

```lm2
document\json\cjson\CreateNumber(input_num)
```

**Реализация C:** [cJSON.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2490)

Источник: [cJSON.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:63928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63928)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:205 (cjson: cJSON_CreateNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:63928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63928)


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

Лицензия примера — MIT.

**Форма вызова [`cJSON_CreateObject`](../document.lm2#L64526):**

```lm2
document\json\cjson\CreateObject()
```

**Реализация C:** [cJSON.c:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2594)

Источник: [cJSON.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505) · [test.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-168)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:210 (cjson: cJSON_CreateObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)


<a id="method-capi_4572a5afe012f72c"></a>
## `cJSON_CreateObjectReference`

Создайте object/array, который ссылается только на его элементы, чтобы они не были освобождены cJSON_Delete.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `child` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateObjectReference`](../document.lm2#L64618):**

```lm2
document\json\cjson\CreateObjectReference(input_child)
```

**Реализация C:** [cJSON.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2545)

Источник: [cJSON.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64607) · [cJSON.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64607)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:217 (cjson: cJSON_CreateObjectReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64607)


<a id="method-capi_15c90a02fae96779"></a>
## `cJSON_CreateRaw`

необработанный JSON

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `raw` | `const: @char` | Уже сериализованный фрагмент JSON, сохраняемый без разбора и экранирования. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateRaw`](../document.lm2#L63898):**

```lm2
document\json\cjson\CreateRaw(input_raw)
```

**Реализация C:** [cJSON.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2566)

Источник: [cJSON.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:63892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63892) · [cJSON.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:63892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63892)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:208 (cjson: cJSON_CreateRaw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:63892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63892)


<a id="method-capi_0896bc4d15671f96"></a>
## `cJSON_CreateString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_CreateString`](../document.lm2#L63907):**

```lm2
document\json\cjson\CreateString(input_string)
```

**Реализация C:** [cJSON.c:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2516)

Источник: [cJSON.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63902) · [test.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:206 (cjson: cJSON_CreateString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63902)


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

Лицензия примера — MIT.

**Форма вызова [`cJSON_CreateStringArray`](../document.lm2#L64159):**

```lm2
document\json\cjson\CreateStringArray(input_strings input_count)
```

**Реализация C:** [cJSON.c:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2726)

Источник: [cJSON.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:64152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64152) · [test.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-185)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:225 (cjson: cJSON_CreateStringArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:64152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64152)


<a id="method-capi_572f2d4478e81705"></a>
## `cJSON_CreateStringReference`

Создайте string, в которой string значений ссылается на string, чтобы она не была освобождена cJSON_Delete.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateStringReference`](../document.lm2#L63913):**

```lm2
document\json\cjson\CreateStringReference(input_string)
```

**Реализация C:** [cJSON.c:2533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2533)

Источник: [cJSON.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63902) · [cJSON.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63902)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:214 (cjson: cJSON_CreateStringReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63902)


<a id="method-capi_c22f956b8c477581"></a>
## `cJSON_CreateTrue`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_CreateTrue`](../document.lm2#L64531):**

```lm2
document\json\cjson\CreateTrue()
```

**Реализация C:** [cJSON.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2457)

Источник: [cJSON.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:202 (cjson: cJSON_CreateTrue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64505)


<a id="method-capi_c285911607d0ab37"></a>
## `cJSON_Delete`

Удалите объект cJSON и все подобъекты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

```c
CJSON_PUBLIC ( void ) cJSON_Delete ( cJSON * item )
```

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_Delete`](../document.lm2#L64570):**

```lm2
document\json\cjson\Delete(input_item)
```

**Реализация C:** [cJSON.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-253)

Источник: [cJSON.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:64565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64565) · [cJSON.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:64565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64565) · [test.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-179)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:171 (cjson: cJSON_Delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:64565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64565)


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

**Форма вызова [`cJSON_DeleteItemFromArray`](../document.lm2#L64391):**

```lm2
document\json\cjson\DeleteItemFromArray(input_array input_which)
```

**Реализация C:** [cJSON.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2289)

Источник: [cJSON.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:64385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64385)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:241 (cjson: cJSON_DeleteItemFromArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:64385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64385)


<a id="method-capi_6a81a6b560582431"></a>
## `cJSON_DeleteItemFromObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_DeleteItemFromObject`](../document.lm2#L64287):**

```lm2
document\json\cjson\DeleteItemFromObject(input_object input_string)
```

**Реализация C:** [cJSON.c:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2308)

Источник: [cJSON.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64281)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:244 (cjson: cJSON_DeleteItemFromObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64281)


<a id="method-capi_0f9e66223f1bfa29"></a>
## `cJSON_DeleteItemFromObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_DeleteItemFromObjectCaseSensitive`](../document.lm2#L64293):**

```lm2
document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
```

**Реализация C:** [cJSON.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2313)

Источник: [cJSON.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64281)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:245 (cjson: cJSON_DeleteItemFromObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64281)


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

**Форма вызова [`cJSON_DetachItemFromArray`](../document.lm2#L64381):**

```lm2
document\json\cjson\DetachItemFromArray(input_array input_which)
```

**Реализация C:** [cJSON.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2279)

Источник: [cJSON.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:64374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64374)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:240 (cjson: cJSON_DetachItemFromArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:64374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64374)


<a id="method-capi_b7e2e074353e57a1"></a>
## `cJSON_DetachItemFromObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemFromObject`](../document.lm2#L64271):**

```lm2
document\json\cjson\DetachItemFromObject(input_object input_string)
```

**Реализация C:** [cJSON.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2294)

Источник: [cJSON.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64264)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:242 (cjson: cJSON_DetachItemFromObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64264)


<a id="method-capi_a7e695f9f8d08be0"></a>
## `cJSON_DetachItemFromObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemFromObjectCaseSensitive`](../document.lm2#L64277):**

```lm2
document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
```

**Реализация C:** [cJSON.c:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2301)

Источник: [cJSON.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64264)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:243 (cjson: cJSON_DetachItemFromObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64264)


<a id="method-capi_c0efa9342246610d"></a>
## `cJSON_DetachItemViaPointer`

Удалить/отсоединить элементы из array/object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_DetachItemViaPointer`](../document.lm2#L64240):**

```lm2
document\json\cjson\DetachItemViaPointer(input_parent input_item)
```

**Реализация C:** [cJSON.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2243)

Источник: [cJSON.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:64232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64232) · [cJSON.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:64232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64232)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:239 (cjson: cJSON_DetachItemViaPointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:64232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64232)


<a id="method-capi_bc19b8166d03b36f"></a>
## `cJSON_Duplicate`

Дублирование элемента cJSON

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `recurse` | `cJSON_bool` | Ненулевое значение рекурсивно копирует дочерние узлы вместе с выбранным узлом. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_Duplicate`](../document.lm2#L64444):**

```lm2
document\json\cjson\Duplicate(input_item input_recurse)
```

**Реализация C:** [cJSON.c:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2769)

Источник: [cJSON.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:64436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64436) · [cJSON.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:64436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64436)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:255 (cjson: cJSON_Duplicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:64436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64436)


<a id="method-capi_7ab11c51415909db"></a>
## `cJSON_GetArrayItem`

Получите номер элемента "index" из array "array". Возвращает NULL в случае неудачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `index` | `int` | Позиция элемента массива JSON для доступа либо изменения, начиная с нуля. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_GetArrayItem`](../document.lm2#L64469):**

```lm2
document\json\cjson\GetArrayItem(input_array input_index)
```

**Реализация C:** [cJSON.c:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1926)

Источник: [cJSON.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:64461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64461) · [cJSON.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:64461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64461)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:176 (cjson: cJSON_GetArrayItem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:64461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64461)

<a id="scenario-data_json_array_total"></a>
**Прочитать числовой массив JSON**

Из документа получим массив цен и обойдём его элементы. Размер берём у самого массива, поэтому тот же цикл подходит для другого числа товаров.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JsonArrayTotal:
    return: int
    run:
        []char: pricesJson := "{\"prices\":[12,18,7]}\0"
        []char: pricesKey := "prices\0"
        @document\json\cjson\cJSON: root := document\json\Parse(@pricesJson[0])
        Standard\assert(root != 0)
        @document\json\cjson\cJSON: prices := document\json\GetObjectItemCaseSensitive(root, @pricesKey[0])
        Standard\assert(document\json\IsArray(prices))
        int: count := document\json\GetArraySize(prices)
        double: total := 0
        int: i := 0
        while: i < count
            total := total + document\json\GetNumberValue(document\json\GetArrayItem(prices, i))
            i := i + 1
        Standard\assert(count = 3 && total = 37)
        document\json\Delete(root)
        Standard\assert(count = 3 && total = 37)
        Standard\puts("prices: 3, total: 37")
        return: 0
```

Сумма 12, 18 и 7 равна 37. Удаление корня освобождает также массив и его элементы; программа печатает prices: 3, total: 37.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7996a557560719f4"></a>
## `cJSON_GetArraySize`

Возвращает количество элементов в array (или object).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `int`.

```c
CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )
```

**Нативный результат:** `int`.

**Форма вызова [`cJSON_GetArraySize`](../document.lm2#L64603):**

```lm2
document\json\cjson\GetArraySize(input_array)
```

**Реализация C:** [cJSON.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1884)

Источник: [cJSON.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:64597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64597) · [cJSON.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:64597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64597)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:174 (cjson: cJSON_GetArraySize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:64597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64597)


<a id="method-capi_34d6625128c4b72a"></a>
## `cJSON_GetErrorPtr`

Для анализа неудачных парсов. Это возвращает pointer на ошибку синтаксического анализа. Вам, вероятно, придется просмотреть несколько символов назад, чтобы понять это. Определяется, когда cJSON_Parse() возвращает 0. 0 , когда cJSON_Parse() завершается успешно.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cJSON_GetErrorPtr`](../document.lm2#L64496):**

```lm2
document\json\cjson\GetErrorPtr()
```

**Реализация C:** [cJSON.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-94)

Источник: [cJSON.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64489) · [cJSON.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64489)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:182 (cjson: cJSON_GetErrorPtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64489)


<a id="method-capi_298964f847a81abd"></a>
## `cJSON_GetNumberValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )
```

**Нативный результат:** `double`.

**Форма вызова [`cJSON_GetNumberValue`](../document.lm2#L63865):**

```lm2
document\json\cjson\GetNumberValue(input_item)
```

<a id="worked-capi_298964f847a81abd"></a>
**Пример на LMX · `cJSON_GetNumberValue`**

В числовом узле item хранится цена 12,5. Найдём стоимость трёх штук.

```lm2
double: unitPrice := document\json\cjson\GetNumberValue(item)
double: total := 3.0 * unitPrice
```

Получим 37,5. Тип узла проверяют до расчёта, поскольку для другого типа функция возвращает NaN.

**Реализация C:** [cJSON.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-109)

Источник: [cJSON.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:63860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63860)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:186 (cjson: cJSON_GetNumberValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:63860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63860)


<a id="method-capi_4fc6f4796a64735d"></a>
## `cJSON_GetObjectItem`

Получите предмет "string" с object. Нечувствителен к регистру.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_GetObjectItem`](../document.lm2#L64123):**

```lm2
document\json\cjson\GetObjectItem(input_object input_string)
```

**Реализация C:** [cJSON.c:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1968)

Источник: [cJSON.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64115) · [cJSON.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64115)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:178 (cjson: cJSON_GetObjectItem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64115)


<a id="method-capi_d0b754680b26cd14"></a>
## `cJSON_GetObjectItemCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_GetObjectItemCaseSensitive`](../document.lm2#L64129):**

```lm2
document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
```

**Реализация C:** [cJSON.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1973)

Источник: [cJSON.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64115)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:179 (cjson: cJSON_GetObjectItemCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64115)


<a id="method-capi_262fa54ff6113e0d"></a>
## `cJSON_GetStringValue`

Проверьте type элемента и верните его значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )
```

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_GetStringValue`](../document.lm2#L63875):**

```lm2
document\json\cjson\GetStringValue(input_item)
```

**Реализация C:** [cJSON.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-99)

Источник: [cJSON.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:63869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63869) · [cJSON.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:63869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63869)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:185 (cjson: cJSON_GetStringValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:63869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63869)


<a id="method-capi_0c8915191b68c279"></a>
## `cJSON_HasObjectItem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_HasObjectItem`](../document.lm2#L64456):**

```lm2
document\json\cjson\HasObjectItem(input_object input_string)
```

**Реализация C:** [cJSON.c:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1978)

Источник: [cJSON.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:64449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64449)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:180 (cjson: cJSON_HasObjectItem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:64449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64449)


<a id="method-capi_df737a5add77b3f8"></a>
## `cJSON_InitHooks`

Предоставьте function malloc, realloc и free для cJSON.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hooks` | `@cJSON_Hooks` | Пара обработчиков выделения и освобождения памяти cJSON. † |

```c
CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_InitHooks`](../document.lm2#L64580):**

```lm2
document\json\cjson\InitHooks(input_hooks)
```

**Реализация C:** [cJSON.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-209)

Источник: [cJSON.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:64575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64575) · [cJSON.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:64575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64575)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:150 (cjson: cJSON_InitHooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:64575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64575)


<a id="method-capi_0f91941d3da3dfc9"></a>
## `cJSON_InsertItemInArray`

Обновить элементы array.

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

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_InsertItemInArray`](../document.lm2#L64406):**

```lm2
document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
```

**Реализация C:** [cJSON.c:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2319)

Источник: [cJSON.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64396) · [cJSON.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64396)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:248 (cjson: cJSON_InsertItemInArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64396)


<a id="method-capi_40f72071b318024b"></a>
## `cJSON_IsArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsArray`](../document.lm2#L63810):**

```lm2
document\json\cjson\IsArray(input_item)
```

**Реализация C:** [cJSON.c:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3027)

Источник: [cJSON.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:196 (cjson: cJSON_IsArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_6a0ddea37a20d74e"></a>
## `cJSON_IsBool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsBool`](../document.lm2#L63815):**

```lm2
document\json\cjson\IsBool(input_item)
```

**Реализация C:** [cJSON.c:2988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2988)

Источник: [cJSON.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:192 (cjson: cJSON_IsBool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_c571cb2e33aa3ded"></a>
## `cJSON_IsFalse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsFalse`](../document.lm2#L63820):**

```lm2
document\json\cjson\IsFalse(input_item)
```

**Реализация C:** [cJSON.c:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2967)

Источник: [cJSON.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:190 (cjson: cJSON_IsFalse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_f6edb7b8f71c3b58"></a>
## `cJSON_IsInvalid`

Эти function проверяют type элемента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsInvalid`](../document.lm2#L63826):**

```lm2
document\json\cjson\IsInvalid(input_item)
```

**Реализация C:** [cJSON.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2957)

Источник: [cJSON.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805) · [cJSON.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:189 (cjson: cJSON_IsInvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_947bbfc53ed53b1c"></a>
## `cJSON_IsNull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsNull`](../document.lm2#L63831):**

```lm2
document\json\cjson\IsNull(input_item)
```

**Реализация C:** [cJSON.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2997)

Источник: [cJSON.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:193 (cjson: cJSON_IsNull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_b9de74b4c3d2ce70"></a>
## `cJSON_IsNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsNumber`](../document.lm2#L63836):**

```lm2
document\json\cjson\IsNumber(input_item)
```

**Реализация C:** [cJSON.c:3007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3007)

Источник: [cJSON.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:194 (cjson: cJSON_IsNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_a563c3dcd6c9d40b"></a>
## `cJSON_IsObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsObject`](../document.lm2#L63841):**

```lm2
document\json\cjson\IsObject(input_item)
```

**Реализация C:** [cJSON.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3037)

Источник: [cJSON.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:197 (cjson: cJSON_IsObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_3c12740fda6d7661"></a>
## `cJSON_IsRaw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsRaw`](../document.lm2#L63846):**

```lm2
document\json\cjson\IsRaw(input_item)
```

**Реализация C:** [cJSON.c:3047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3047)

Источник: [cJSON.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:198 (cjson: cJSON_IsRaw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_cfea6d78c22a84c5"></a>
## `cJSON_IsString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsString`](../document.lm2#L63851):**

```lm2
document\json\cjson\IsString(input_item)
```

**Реализация C:** [cJSON.c:3017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3017)

Источник: [cJSON.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:195 (cjson: cJSON_IsString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_451fad2f91a06a8f"></a>
## `cJSON_IsTrue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_IsTrue`](../document.lm2#L63856):**

```lm2
document\json\cjson\IsTrue(input_item)
```

**Реализация C:** [cJSON.c:2977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2977)

Источник: [cJSON.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:191 (cjson: cJSON_IsTrue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63805)


<a id="method-capi_b9b4174e0abfe58c"></a>
## `cJSON_Minify`

Уменьшите string, удалите из string пустые символы (например, ' ', '\t', '\r', '\n') ). pointer ввода json не может указывать на область адреса, доступную read-only, например строковую константу, но должен указывать на область адреса, доступную для чтения и записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@char` | Изменяемый текст JSON, из которого на месте удаляются незначащие пробелы и поддерживаемые комментарии. † |

```c
CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )
```

**Нативный результат:** `void`.

**Форма вызова [`cJSON_Minify`](../document.lm2#L64592):**

```lm2
document\json\cjson\Minify(input_json)
```

**Реализация C:** [cJSON.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2909)

Источник: [cJSON.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:64585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64585) · [cJSON.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:64585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64585)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:266 (cjson: cJSON_Minify)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:64585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64585)


<a id="method-capi_c222152e596a3f84"></a>
## `cJSON_Parse`

Укажите блок JSON, и он вернет object cJSON, который вы можете запросить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Входной текст JSON для разбора в дерево значений. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_Parse`](../document.lm2#L63923):**

```lm2
document\json\cjson\Parse(input_value)
```

**Реализация C:** [cJSON.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1222)

Источник: [cJSON.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:63917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63917) · [cJSON.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:63917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:154 (cjson: cJSON_Parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:63917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63917)


<a id="method-capi_38d234b288ea6b0c"></a>
## `cJSON_ParseWithLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Входной текст JSON для разбора в дерево значений. † |
| `buffer_length` | `size_t` | Число доступных байтов входного буфера JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_ParseWithLength`](../document.lm2#L64171):**

```lm2
document\json\cjson\ParseWithLength(input_value input_buffer_length)
```

<a id="worked-capi_38d234b288ea6b0c"></a>
**Пример на LMX · `cJSON_ParseWithLength`**

Сохраним адрес, возвращённый `ParseWithLength`, и проверим его перед обращением к данным.

```lm2
@document\json\cjson\cJSON: address := document\json\cjson\ParseWithLength(givenValue buffer_length)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [cJSON.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1227)

Источник: [cJSON.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:64164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64164)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:155 (cjson: cJSON_ParseWithLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:64164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64164)


<a id="method-capi_2f39b2e2b0a8865a"></a>
## `cJSON_ParseWithLengthOpts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Входной текст JSON для разбора в дерево значений. † |
| `buffer_length` | `size_t` | Число доступных байтов входного буфера JSON. † |
| `return_parse_end` | `const: @@char` | Принимает позицию после разобранного значения либо позицию ошибки при неудаче. † |
| `require_null_terminated` | `cJSON_bool` | Ненулевое значение требует завершающего нуля после разобранного значения JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_ParseWithLengthOpts`](../document.lm2#L64189):**

```lm2
document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
```

**Реализация C:** [cJSON.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1142)

Источник: [cJSON.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:64176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64176)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:159 (cjson: cJSON_ParseWithLengthOpts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:64176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64176)


<a id="method-capi_dd90774df991f74c"></a>
## `cJSON_ParseWithOpts`

Если передать pointer в return_parse_end и разбор завершится ошибкой, в return_parse_end будет записан pointer на место ошибки, совпадающий с результатом cJSON_GetErrorPtr().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Входной текст JSON для разбора в дерево значений. † |
| `return_parse_end` | `const: @@char` | Принимает позицию после разобранного значения либо позицию ошибки при неудаче. † |
| `require_null_terminated` | `cJSON_bool` | Ненулевое значение требует завершающего нуля после разобранного значения JSON. † |

**Тип результата LMX:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Нативный результат:** `cJSON *`.

**Форма вызова [`cJSON_ParseWithOpts`](../document.lm2#L64147):**

```lm2
document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
```

**Реализация C:** [cJSON.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1126)

Источник: [cJSON.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:64134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64134) · [cJSON.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:64134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64134)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:158 (cjson: cJSON_ParseWithOpts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:64134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64134)


<a id="method-capi_daa1ad85f1c3d335"></a>
## `cJSON_Print`

Преобразуйте объект cJSON в текст для передачи/хранения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_Print ( const cJSON * item )
```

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_Print`](../document.lm2#L64628):**

```lm2
document\json\cjson\Print(input_item)
```

<a id="worked-capi_daa1ad85f1c3d335"></a>
**Пример на LMX · `cJSON_Print`**

Сохраним адрес, возвращённый `Print`, и проверим его перед обращением к данным.

```lm2
@char: address := document\json\cjson\Print(item)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [cJSON.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1302)

Источник: [cJSON.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64622) · [cJSON.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64622) · [test.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-53)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:162 (cjson: cJSON_Print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64622)


<a id="method-capi_637eec934817bced"></a>
## `cJSON_PrintBuffered`

Преобразуйте объект cJSON в текст, используя стратегию буферизации. prebuffer — это предположение об окончательном размере. хорошее угадывание уменьшает перераспределение. fmt=0 дает неформатированное значение, =1 дает отформатированное

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `prebuffer` | `int` | Начальная оценка вместимости выходного буфера в байтах до автоматического расширения. † |
| `fmt` | `cJSON_bool` | Ненулевое значение запрашивает форматированный вывод с отступами и пробелами. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )
```

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_PrintBuffered`](../document.lm2#L64485):**

```lm2
document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
```

**Реализация C:** [cJSON.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1312)

Источник: [cJSON.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:64474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64474) · [cJSON.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:64474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64474)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:166 (cjson: cJSON_PrintBuffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:64474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64474)


<a id="method-capi_f95daf60173b78e0"></a>
## `cJSON_PrintPreallocated`

примечание: cJSON не всегда дает 100% точную оценку объема memory, который он будет использовать, поэтому в целях безопасности выделяйте 5 byte больше, чем вам действительно нужно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `buffer` | `@char` | Предоставленный вызывающим кодом буфер для сериализованного текста JSON. † |
| `length` | `const: int` | Вместимость предоставленного выходного буфера в байтах. † |
| `format` | `const: cJSON_bool` | Ненулевое значение запрашивает читаемый вывод с отступами. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_PrintPreallocated ( cJSON * item , char * buffer , const int length , const cJSON_bool format )
```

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_PrintPreallocated`](../document.lm2#L64431):**

```lm2
document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
```

**Реализация C:** [cJSON.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1343)

Источник: [cJSON.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:64418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64418) · [cJSON.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:64418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64418) · [test.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-75)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:169 (cjson: cJSON_PrintPreallocated)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:64418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64418)


<a id="method-capi_7a063f6659c8e1d6"></a>
## `cJSON_PrintUnformatted`

Преобразуйте объект cJSON в текст для передачи/хранения без какого-либо форматирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )
```

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_PrintUnformatted`](../document.lm2#L64634):**

```lm2
document\json\cjson\PrintUnformatted(input_item)
```

**Реализация C:** [cJSON.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-1307)

Источник: [cJSON.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64622) · [cJSON.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64622)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:164 (cjson: cJSON_PrintUnformatted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64622)

<a id="scenario-data_json_build_roundtrip"></a>
**Собрать JSON и прочитать его обратно**

Создадим объект из отдельных полей и преобразуем его в строку. Кавычки внутри имени библиотека экранирует сама; повторный разбор позволяет сравнить полученное дерево с исходным.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JsonBuildRoundtrip:
    return: int
    run:
        []char: nameKey := "name\0"
        []char: personName := "Ada \"L.\"\0"
        []char: tasksKey := "tasks\0"
        @document\json\cjson\cJSON: root := document\json\CreateObject()
        Standard\assert(root != 0)
        Standard\assert(document\json\AddStringToObject(root, @nameKey[0], @personName[0]) != 0)
        Standard\assert(document\json\AddNumberToObject(root, @tasksKey[0], 3) != 0)
        @char: encoded := document\json\PrintUnformatted(root)
        Standard\assert(encoded != 0)
        Standard\assert(Standard\strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") = 0)
        @document\json\cjson\cJSON: restored := document\json\Parse(encoded)
        Standard\assert(restored != 0 && document\json\Compare(root, restored, 1))
        Standard\puts(encoded)
        document\json\Delete(restored)
        document\json\free(encoded)
        document\json\Delete(root)
        return: 0
```

Оба дерева совпадают. Строка и деревья имеют отдельное владение, поэтому после вывода освобождаем каждое из них.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`cJSON_ReplaceItemInArray`](../document.lm2#L64413):**

```lm2
document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
```

**Реализация C:** [cJSON.c:2402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2402)

Источник: [cJSON.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64396)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:250 (cjson: cJSON_ReplaceItemInArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64396)


<a id="method-capi_b287c1ebacdd63b8"></a>
## `cJSON_ReplaceItemInObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `newitem` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemInObject`](../document.lm2#L64349):**

```lm2
document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
```

**Реализация C:** [cJSON.c:2435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2435)

Источник: [cJSON.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64340)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:251 (cjson: cJSON_ReplaceItemInObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64340)


<a id="method-capi_91544beecd21763f"></a>
## `cJSON_ReplaceItemInObjectCaseSensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `string` | `const: @char` | Имя поля объекта JSON, выбираемого или записываемого операцией. † |
| `newitem` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemInObjectCaseSensitive`](../document.lm2#L64356):**

```lm2
document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
```

**Реализация C:** [cJSON.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2440)

Источник: [cJSON.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64340)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:252 (cjson: cJSON_ReplaceItemInObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64340)


<a id="method-capi_e6ef052750e8a8e5"></a>
## `cJSON_ReplaceItemViaPointer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parent` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `item` | `const: @cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `replacement` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |

**Тип результата LMX:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )
```

**Нативный результат:** `cJSON_bool`.

**Форма вызова [`cJSON_ReplaceItemViaPointer`](../document.lm2#L63947):**

```lm2
document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
```

**Реализация C:** [cJSON.c:2353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-2353)

Источник: [cJSON.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:63938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63938)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:249 (cjson: cJSON_ReplaceItemViaPointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:63938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63938)


<a id="method-capi_64fd9ff7160b37f2"></a>
## `cJSON_SetNumberHelper`

помощник для макроса cJSON_SetNumberValue

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `number` | `double` | Числовое значение, сохраняемое в числовом узле JSON. † |

**Тип результата LMX:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )
```

**Нативный результат:** `double`.

**Форма вызова [`cJSON_SetNumberHelper`](../document.lm2#L64369):**

```lm2
document\json\cjson\SetNumberHelper(input_object input_number)
```

**Реализация C:** [cJSON.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-411)

Источник: [cJSON.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:64361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64361) · [cJSON.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:64361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64361)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:283 (cjson: cJSON_SetNumberHelper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:64361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64361)


<a id="method-capi_e0fcbbfe16a474bd"></a>
## `cJSON_SetValuestring`

Измените строку значений object cJSON_String, вступает в силу только в том случае, если type object — cJSON_String.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@cJSON` | Узел значения JSON и его связи внутри объекта или массива JSON. † |
| `valuestring` | `const: @char` | Новое строковое значение для копирования в существующий строковый узел JSON. † |

**Тип результата LMX:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )
```

**Нативный результат:** `char *`.

**Форма вызова [`cJSON_SetValuestring`](../document.lm2#L64305):**

```lm2
document\json\cjson\SetValuestring(input_object input_valuestring)
```

**Реализация C:** [cJSON.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-430)

Источник: [cJSON.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:64297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64297) · [cJSON.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:64297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64297)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:286 (cjson: cJSON_SetValuestring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:64297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64297)


<a id="method-capi_f06f233d0a8ebb48"></a>
## `cJSON_Version`

возвращает версию cJSON в виде string

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
CJSON_PUBLIC ( const char * ) cJSON_Version ( void )
```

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

Лицензия примера — MIT.

**Форма вызова [`cJSON_Version`](../document.lm2#L64502):**

```lm2
document\json\cjson\Version()
```

<a id="worked-capi_f06f233d0a8ebb48"></a>
**Пример на LMX · `cJSON_Version`**

Сохраним адрес, возвращённый `Version`, и проверим его перед обращением к данным.

```lm2
const: @char: address := document\json\cjson\Version()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [cJSON.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-124)

Источник: [cJSON.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64489) · [cJSON.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64489) · [test.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=ru#line-262)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:147 (cjson: cJSON_Version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64489)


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

**Форма вызова [`cJSON_free`](../document.lm2#L64540):**

```lm2
document\json\cjson\free(input_object)
```

**Реализация C:** [cJSON.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3187)

Источник: [cJSON.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:64536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64536)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:300 (cjson: cJSON_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:64536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64536)


<a id="method-capi_a969b97d074e0f05"></a>
## `cJSON_malloc`

object malloc/free, использующие function malloc/free, установленные с помощью cJSON_InitHooks.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Число байтов, запрашиваемых у настроенного выделителя cJSON. † |

**Тип результата LMX:** `@`.

```c
CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`cJSON_malloc`](../document.lm2#L64645):**

```lm2
document\json\cjson\malloc(input_size)
```

**Реализация C:** [cJSON.c:3182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=ru#line-3182)

Источник: [cJSON.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:64639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64639) · [cJSON.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:64639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64639)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: cJSON.h:299 (cjson: cJSON_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:64639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64639)
