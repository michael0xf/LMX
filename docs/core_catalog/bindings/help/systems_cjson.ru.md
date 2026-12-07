# systems:cjson — справка по методам

Закреплённая версия исходников: `v1.7.19`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_a07c7d30624aa936"></a>
## `cJSONUtils_AddPatchToArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON * const` | Параметр исходного C-объявления. |
| `operation` | `const char * const` | Параметр исходного C-объявления. |
| `path` | `const char * const` | Параметр исходного C-объявления. |
| `value` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )
```

Утилита для создания записей array патчей.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_AddPatchToArray(array := input_array; operation := input_operation; path := input_path; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:41](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L41) · [cJSON_Utils.h:42](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)


<a id="method-capi_6f3e6a0190bcb582"></a>
## `cJSONUtils_ApplyPatches`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `patches` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )
```

Возвращает 0 в случае успеха.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_ApplyPatches(object := input_object; patches := input_patches)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:43](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L43) · [cJSON_Utils.h:44](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)


<a id="method-capi_0d65ca09e311aefb"></a>
## `cJSONUtils_ApplyPatchesCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `patches` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(object := input_object; patches := input_patches)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:45](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49935e5612b8f5ae"></a>
## `cJSONUtils_FindPointerFromObjectTo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `const cJSON * const` | Параметр исходного C-объявления. |
| `target` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )
```

Учитывая корневой object и целевой object, создайте pointer от одного к другому.

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_FindPointerFromObjectTo(object := input_object; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:77](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L77) · [cJSON_Utils.h:78](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)


<a id="method-capi_fb19933555533426"></a>
## `cJSONUtils_GenerateMergePatch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `from` | `cJSON * const` | Параметр исходного C-объявления. |
| `to` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )
```

примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatch(from := input_from; to := input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:73](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L73) · [cJSON_Utils.h:74](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)


<a id="method-capi_fdea25977f4a30bd"></a>
## `cJSONUtils_GenerateMergePatchCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `from` | `cJSON * const` | Параметр исходного C-объявления. |
| `to` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(from := input_from; to := input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:75](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da0dc2df211ea13d"></a>
## `cJSONUtils_GeneratePatches`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `from` | `cJSON * const` | Параметр исходного C-объявления. |
| `to` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )
```

примечание: это изменяет object в 'from' и 'to', сортируя элементы по их ключу.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_GeneratePatches(from := input_from; to := input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:38](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L38) · [cJSON_Utils.h:39](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)


<a id="method-capi_c1342475a3494547"></a>
## `cJSONUtils_GeneratePatchesCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `from` | `cJSON * const` | Параметр исходного C-объявления. |
| `to` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(from := input_from; to := input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:40](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1489abc5688aab5d"></a>
## `cJSONUtils_GetPointer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `pointer` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )
```

Реализовать спецификацию RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_GetPointer(object := input_object; pointer := input_pointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:33](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L33) · [cJSON_Utils.h:34](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)


<a id="method-capi_1081368bfd397ef5"></a>
## `cJSONUtils_GetPointerCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `pointer` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_GetPointerCaseSensitive(object := input_object; pointer := input_pointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:35](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3027d21dc7dec654"></a>
## `cJSONUtils_MergePatch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `cJSON *` | Параметр исходного C-объявления. |
| `patch` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )
```

цель будет изменена патчем. return value — новый PTR для цели.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_MergePatch(target := input_target; patch := input_patch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:69](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L69) · [cJSON_Utils.h:70](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)


<a id="method-capi_5e58eb7d4eeafcb5"></a>
## `cJSONUtils_MergePatchCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `cJSON *` | Параметр исходного C-объявления. |
| `patch` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_MergePatchCaseSensitive(target := input_target; patch := input_patch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:71](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fefb9b455083d88c"></a>
## `cJSONUtils_SortObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )
```

Сортирует member object в алфавитном порядке.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_SortObject(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:80](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L80) · [cJSON_Utils.h:81](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)


<a id="method-capi_9981830564d954f0"></a>
## `cJSONUtils_SortObjectCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\cJSONUtils_SortObjectCaseSensitive(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON_Utils.h:82](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c928ad112b484a48"></a>
## `cJSON_AddArrayToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\AddArrayToObject(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:278](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae503c3f6aa00f53"></a>
## `cJSON_AddBoolToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |
| `boolean` | `const cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\AddBoolToObject(object := input_object; name := input_name; boolean := input_boolean)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:273](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_619bfe8fef63a269"></a>
## `cJSON_AddFalseToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddFalseToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\AddFalseToObject(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:272](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272) · [test.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4e1b120b313bb47"></a>
## `cJSON_AddItemReferenceToArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON *` | Параметр исходного C-объявления. |
| `item` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )
```

Добавить ссылку на элемент в указанный array/object. Используйте это, если вы хотите добавить существующий cJSON к новому cJSON, но не хотите повредить существующий cJSON.

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\AddItemReferenceToArray(array := input_array; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:234](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L234) · [cJSON.h:235](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)


<a id="method-capi_ccb9c7b509eb5562"></a>
## `cJSON_AddItemReferenceToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |
| `item` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\AddItemReferenceToObject(object := input_object; string := input_string; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:236](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef79228db58cf768"></a>
## `cJSON_AddItemToArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON *` | Параметр исходного C-объявления. |
| `item` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToArray ( cJSON * array , cJSON * item )
```

Добавить элемент в указанный array/object.

**Native result:** `cJSON_bool`.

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

**Форма вызова:**

```lm2
document\json\cjson\AddItemToArray(array := input_array; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:227](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L227) · [cJSON.h:228](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)


<a id="method-capi_a7bba9352476a968"></a>
## `cJSON_AddItemToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |
| `item` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObject ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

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

**Форма вызова:**

```lm2
document\json\cjson\AddItemToObject(object := input_object; string := input_string; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:229](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f0b8b8e2e420729"></a>
## `cJSON_AddItemToObjectCS`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |
| `item` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )
```

Используйте это, когда string определенно является константой (т. е. литералом или почти таким же) и определенно переживет object cJSON. предупреждение: при использовании этой function всегда проверяйте, чтобы (item->type & cJSON_StringIsConst) было равно нулю перед записью в `item->string`.

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\AddItemToObjectCS(object := input_object; string := input_string; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:230](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L230) · [cJSON.h:233](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)


<a id="method-capi_0b051d5f7a7d4b73"></a>
## `cJSON_AddNullToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )
```

Вспомогательные function для одновременного создания и добавления элементов к object. В случае сбоя они возвращают добавленный элемент или NULL.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\AddNullToObject(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:268](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L268) · [cJSON.h:270](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)


<a id="method-capi_baa5a20a052977bd"></a>
## `cJSON_AddNumberToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |
| `number` | `const double` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNumberToObject ( cJSON * const object , const char * const name , const double number )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\AddNumberToObject(object := input_object; name := input_name; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:274](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274) · [test.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad1fcafe6f903629"></a>
## `cJSON_AddObjectToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\AddObjectToObject(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:277](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b2aade8d745c3fa"></a>
## `cJSON_AddRawToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |
| `raw` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\AddRawToObject(object := input_object; name := input_name; raw := input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:276](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_123a39cfe586905a"></a>
## `cJSON_AddStringToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |
| `string` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddStringToObject ( cJSON * const object , const char * const name , const char * const string )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\AddStringToObject(object := input_object; name := input_name; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:275](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275) · [test.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96b4a336b95e6828"></a>
## `cJSON_AddTrueToObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON * const` | Параметр исходного C-объявления. |
| `name` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\AddTrueToObject(object := input_object; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:271](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f265bd96daedb57"></a>
## `cJSON_Compare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const cJSON * const` | Параметр исходного C-объявления. |
| `b` | `const cJSON * const` | Параметр исходного C-объявления. |
| `case_sensitive` | `const cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )
```

Рекурсивно сравнить два элемента cJSON на предмет равенства. Если a или b имеют значение NULL или недействительны, они будут считаться неравными. case_sensitive определяет, обрабатываются ли ключи object с учетом регистра (1) или без учета регистра (0).

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\Compare(a := input_a; b := input_b; case_sensitive := input_case_sensitive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:259](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L259) · [cJSON.h:261](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)


<a id="method-capi_ddc3525e2fb4c934"></a>
## `cJSON_CreateArray`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArray ( void )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\CreateArray()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:209](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209) · [test.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12d7a6c318ff6b47"></a>
## `cJSON_CreateArrayReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `child` | `const cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateArrayReference(child := input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:218](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ec1f23e77ce61c8"></a>
## `cJSON_CreateBool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `boolean` | `cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateBool ( cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateBool(boolean := input_boolean)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:204](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6de62591e40aaef6"></a>
## `cJSON_CreateDoubleArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `numbers` | `const double *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateDoubleArray(numbers := input_numbers; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:224](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d882cbd2e36b344"></a>
## `cJSON_CreateFalse`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateFalse()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:203](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73a73a8a11767810"></a>
## `cJSON_CreateFloatArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `numbers` | `const float *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateFloatArray(numbers := input_numbers; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:223](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d868d9881e6c8bea"></a>
## `cJSON_CreateIntArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `numbers` | `const int *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateIntArray ( const int * numbers , int count )
```

Эти утилиты создают array элементов количества. Число parameter не может быть больше количества элементов в числовом array, иначе доступ к array будет за пределами границ.

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\CreateIntArray(numbers := input_numbers; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:220](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L220) · [cJSON.h:222](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)


<a id="method-capi_55eb6cb3082f6b16"></a>
## `cJSON_CreateNull`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )
```

Эти вызовы создают элемент cJSON соответствующего type.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateNull()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:200](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L200) · [cJSON.h:201](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)


<a id="method-capi_72fec9bea70cfa89"></a>
## `cJSON_CreateNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `num` | `double` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNumber ( double num )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateNumber(num := input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:205](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06f026ea9c0a7001"></a>
## `cJSON_CreateObject`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObject ( void )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\CreateObject()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:210](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210) · [test.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4572a5afe012f72c"></a>
## `cJSON_CreateObjectReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `child` | `const cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )
```

Создайте object/array, который ссылается только на его элементы, чтобы они не были освобождены cJSON_Delete.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateObjectReference(child := input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:215](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L215) · [cJSON.h:217](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)


<a id="method-capi_15c90a02fae96779"></a>
## `cJSON_CreateRaw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `raw` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )
```

необработанный JSON

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateRaw(raw := input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:207](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L207) · [cJSON.h:208](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)


<a id="method-capi_0896bc4d15671f96"></a>
## `cJSON_CreateString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateString ( const char * string )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\CreateString(string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:206](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a4825ad69241e2d"></a>
## `cJSON_CreateStringArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `strings` | `const char * const *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringArray ( const char * const * strings , int count )
```

**Native result:** `cJSON *`.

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

**Форма вызова:**

```lm2
document\json\cjson\CreateStringArray(strings := input_strings; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:225](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225) · [test.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_572f2d4478e81705"></a>
## `cJSON_CreateStringReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )
```

Создайте string, в которой string значений ссылается на string, чтобы она не была освобождена cJSON_Delete.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateStringReference(string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:212](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L212) · [cJSON.h:214](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)


<a id="method-capi_c22f956b8c477581"></a>
## `cJSON_CreateTrue`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\CreateTrue()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:202](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c285911607d0ab37"></a>
## `cJSON_Delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_Delete ( cJSON * item )
```

Удалите объект cJSON и все подобъекты.

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\json\cjson\Delete(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:170](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L170) · [cJSON.h:171](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171) · [test.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L179)


<a id="method-capi_5516e9f341108c34"></a>
## `cJSON_DeleteItemFromArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON *` | Параметр исходного C-объявления. |
| `which` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromArray ( cJSON * array , int which )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\DeleteItemFromArray(array := input_array; which := input_which)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:241](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a81a6b560582431"></a>
## `cJSON_DeleteItemFromObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\DeleteItemFromObject(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:244](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f9e66223f1bfa29"></a>
## `cJSON_DeleteItemFromObjectCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\DeleteItemFromObjectCaseSensitive(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:245](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96fd59068a047c58"></a>
## `cJSON_DetachItemFromArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON *` | Параметр исходного C-объявления. |
| `which` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromArray ( cJSON * array , int which )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\DetachItemFromArray(array := input_array; which := input_which)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:240](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7e2e074353e57a1"></a>
## `cJSON_DetachItemFromObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\DetachItemFromObject(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:242](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7e695f9f8d08be0"></a>
## `cJSON_DetachItemFromObjectCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\DetachItemFromObjectCaseSensitive(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:243](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0efa9342246610d"></a>
## `cJSON_DetachItemViaPointer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parent` | `cJSON *` | Параметр исходного C-объявления. |
| `item` | `cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )
```

Удалить/отсоединить элементы из array/object.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\DetachItemViaPointer(parent := input_parent; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:238](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L238) · [cJSON.h:239](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)


<a id="method-capi_bc19b8166d03b36f"></a>
## `cJSON_Duplicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON *` | Параметр исходного C-объявления. |
| `recurse` | `cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )
```

Дублирование элемента cJSON

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\Duplicate(item := input_item; recurse := input_recurse)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:254](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L254) · [cJSON.h:255](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)


<a id="method-capi_7ab11c51415909db"></a>
## `cJSON_GetArrayItem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `const cJSON *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )
```

Получите номер элемента "index" из array "array". Возвращает NULL в случае неудачи.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\GetArrayItem(array := input_array; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:175](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L175) · [cJSON.h:176](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)


<a id="method-capi_7996a557560719f4"></a>
## `cJSON_GetArraySize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `const cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )
```

Возвращает количество элементов в array (или object).

**Native result:** `int`.

**Форма вызова:**

```lm2
document\json\cjson\GetArraySize(array := input_array)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:173](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L173) · [cJSON.h:174](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)


<a id="method-capi_34d6625128c4b72a"></a>
## `cJSON_GetErrorPtr`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )
```

Для анализа неудачных парсов. Это возвращает pointer на ошибку синтаксического анализа. Вам, вероятно, придется просмотреть несколько символов назад, чтобы понять это. Определяется, когда cJSON_Parse() возвращает 0. 0 , когда cJSON_Parse() завершается успешно.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\json\cjson\GetErrorPtr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:181](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L181) · [cJSON.h:182](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)


<a id="method-capi_298964f847a81abd"></a>
## `cJSON_GetNumberValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
document\json\cjson\GetNumberValue(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:186](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fc6f4796a64735d"></a>
## `cJSON_GetObjectItem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `const cJSON * const` | Параметр исходного C-объявления. |
| `string` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )
```

Получите предмет "string" с object. Нечувствителен к регистру.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\GetObjectItem(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:177](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L177) · [cJSON.h:178](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)


<a id="method-capi_d0b754680b26cd14"></a>
## `cJSON_GetObjectItemCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `const cJSON * const` | Параметр исходного C-объявления. |
| `string` | `const char * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\GetObjectItemCaseSensitive(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:179](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_262fa54ff6113e0d"></a>
## `cJSON_GetStringValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )
```

Проверьте type элемента и верните его значение

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\json\cjson\GetStringValue(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:184](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L184) · [cJSON.h:185](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)


<a id="method-capi_0c8915191b68c279"></a>
## `cJSON_HasObjectItem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `const cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\HasObjectItem(object := input_object; string := input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:180](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df737a5add77b3f8"></a>
## `cJSON_InitHooks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hooks` | `cJSON_Hooks *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )
```

Предоставьте function malloc, realloc и free для cJSON.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\InitHooks(hooks := input_hooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:149](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L149) · [cJSON.h:150](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)


<a id="method-capi_0f91941d3da3dfc9"></a>
## `cJSON_InsertItemInArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON *` | Параметр исходного C-объявления. |
| `which` | `int` | Параметр исходного C-объявления. |
| `newitem` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_InsertItemInArray ( cJSON * array , int which , cJSON * newitem )
```

Обновить элементы array.

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\InsertItemInArray(array := input_array; which := input_which; newitem := input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:247](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L247) · [cJSON.h:248](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)


<a id="method-capi_40f72071b318024b"></a>
## `cJSON_IsArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsArray(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:196](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a0ddea37a20d74e"></a>
## `cJSON_IsBool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsBool(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:192](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c571cb2e33aa3ded"></a>
## `cJSON_IsFalse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsFalse(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:190](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6edb7b8f71c3b58"></a>
## `cJSON_IsInvalid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )
```

Эти function проверяют type элемента.

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsInvalid(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:188](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L188) · [cJSON.h:189](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)


<a id="method-capi_947bbfc53ed53b1c"></a>
## `cJSON_IsNull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsNull(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:193](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9de74b4c3d2ce70"></a>
## `cJSON_IsNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsNumber(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:194](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a563c3dcd6c9d40b"></a>
## `cJSON_IsObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsObject(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:197](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c12740fda6d7661"></a>
## `cJSON_IsRaw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsRaw(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:198](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfea6d78c22a84c5"></a>
## `cJSON_IsString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsString(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:195](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_451fad2f91a06a8f"></a>
## `cJSON_IsTrue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON * const` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\IsTrue(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:191](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9b4174e0abfe58c"></a>
## `cJSON_Minify`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `json` | `char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )
```

Уменьшите string, удалите из string пустые символы (например, ' ', '\t', '\r', '\n') ). pointer ввода json не может указывать на область адреса, доступную read-only, например строковую константу, но должен указывать на область адреса, доступную для чтения и записи.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\Minify(json := input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:263](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L263) · [cJSON.h:266](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)


<a id="method-capi_c222152e596a3f84"></a>
## `cJSON_Parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )
```

Укажите блок JSON, и он вернет object cJSON, который вы можете запросить.

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\Parse(value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:153](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L153) · [cJSON.h:154](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)


<a id="method-capi_38d234b288ea6b0c"></a>
## `cJSON_ParseWithLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `const char *` | Параметр исходного C-объявления. |
| `buffer_length` | `size_t` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\ParseWithLength(value := input_value; buffer_length := input_buffer_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:155](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f39b2e2b0a8865a"></a>
## `cJSON_ParseWithLengthOpts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `const char *` | Параметр исходного C-объявления. |
| `buffer_length` | `size_t` | Параметр исходного C-объявления. |
| `return_parse_end` | `const char * *` | Параметр исходного C-объявления. |
| `require_null_terminated` | `cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\ParseWithLengthOpts(value := input_value; buffer_length := input_buffer_length; return_parse_end := input_return_parse_end; require_null_terminated := input_require_null_terminated)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:159](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd90774df991f74c"></a>
## `cJSON_ParseWithOpts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `const char *` | Параметр исходного C-объявления. |
| `return_parse_end` | `const char * *` | Параметр исходного C-объявления. |
| `require_null_terminated` | `cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

Если передать pointer в return_parse_end и разбор завершится ошибкой, в return_parse_end будет записан pointer на место ошибки, совпадающий с результатом cJSON_GetErrorPtr().

**Native result:** `cJSON *`.

**Форма вызова:**

```lm2
document\json\cjson\ParseWithOpts(value := input_value; return_parse_end := input_return_parse_end; require_null_terminated := input_require_null_terminated)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:157](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L157) · [cJSON.h:158](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)


<a id="method-capi_daa1ad85f1c3d335"></a>
## `cJSON_Print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( char * ) cJSON_Print ( const cJSON * item )
```

Преобразуйте объект cJSON в текст для передачи/хранения.

**Native result:** `char *`.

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

**Форма вызова:**

```lm2
document\json\cjson\Print(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:161](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L161) · [cJSON.h:162](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162) · [test.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L53)


<a id="method-capi_637eec934817bced"></a>
## `cJSON_PrintBuffered`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON *` | Параметр исходного C-объявления. |
| `prebuffer` | `int` | Параметр исходного C-объявления. |
| `fmt` | `cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )
```

Преобразуйте объект cJSON в текст, используя стратегию буферизации. prebuffer — это предположение об окончательном размере. хорошее угадывание уменьшает перераспределение. fmt=0 дает неформатированное значение, =1 дает отформатированное

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\json\cjson\PrintBuffered(item := input_item; prebuffer := input_prebuffer; fmt := input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:165](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L165) · [cJSON.h:166](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)


<a id="method-capi_f95daf60173b78e0"></a>
## `cJSON_PrintPreallocated`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `cJSON *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `length` | `const int` | Параметр исходного C-объявления. |
| `format` | `const cJSON_bool` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_PrintPreallocated ( cJSON * item , char * buffer , const int length , const cJSON_bool format )
```

примечание: cJSON не всегда дает 100% точную оценку объема memory, который он будет использовать, поэтому в целях безопасности выделяйте 5 byte больше, чем вам действительно нужно.

**Native result:** `cJSON_bool`.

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

**Форма вызова:**

```lm2
document\json\cjson\PrintPreallocated(item := input_item; buffer := input_buffer; length := input_length; format := input_format)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:168](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L168) · [cJSON.h:169](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169) · [test.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L75)


<a id="method-capi_7a063f6659c8e1d6"></a>
## `cJSON_PrintUnformatted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item` | `const cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )
```

Преобразуйте объект cJSON в текст для передачи/хранения без какого-либо форматирования.

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\json\cjson\PrintUnformatted(item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:163](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L163) · [cJSON.h:164](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)


<a id="method-capi_e8fcbd1498ab55f2"></a>
## `cJSON_ReplaceItemInArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `array` | `cJSON *` | Параметр исходного C-объявления. |
| `which` | `int` | Параметр исходного C-объявления. |
| `newitem` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInArray ( cJSON * array , int which , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\ReplaceItemInArray(array := input_array; which := input_which; newitem := input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:250](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b287c1ebacdd63b8"></a>
## `cJSON_ReplaceItemInObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |
| `newitem` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\ReplaceItemInObject(object := input_object; string := input_string; newitem := input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:251](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91544beecd21763f"></a>
## `cJSON_ReplaceItemInObjectCaseSensitive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `string` | `const char *` | Параметр исходного C-объявления. |
| `newitem` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\ReplaceItemInObjectCaseSensitive(object := input_object; string := input_string; newitem := input_newitem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:252](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6ef052750e8a8e5"></a>
## `cJSON_ReplaceItemViaPointer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parent` | `cJSON * const` | Параметр исходного C-объявления. |
| `item` | `cJSON * const` | Параметр исходного C-объявления. |
| `replacement` | `cJSON *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )
```

**Native result:** `cJSON_bool`.

**Форма вызова:**

```lm2
document\json\cjson\ReplaceItemViaPointer(parent := input_parent; item := input_item; replacement := input_replacement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:249](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64fd9ff7160b37f2"></a>
## `cJSON_SetNumberHelper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `number` | `double` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )
```

помощник для макроса cJSON_SetNumberValue

**Native result:** `double`.

**Форма вызова:**

```lm2
document\json\cjson\SetNumberHelper(object := input_object; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:282](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L282) · [cJSON.h:283](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)


<a id="method-capi_e0fcbbfe16a474bd"></a>
## `cJSON_SetValuestring`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `cJSON *` | Параметр исходного C-объявления. |
| `valuestring` | `const char *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )
```

Измените строку значений object cJSON_String, вступает в силу только в том случае, если type object — cJSON_String.

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\json\cjson\SetValuestring(object := input_object; valuestring := input_valuestring)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:285](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L285) · [cJSON.h:286](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)


<a id="method-capi_f06f233d0a8ebb48"></a>
## `cJSON_Version`

### Аргументы

Без аргументов.

```c
CJSON_PUBLIC ( const char * ) cJSON_Version ( void )
```

возвращает версию cJSON в виде string

**Native result:** `const char *`.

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

**Форма вызова:**

```lm2
document\json\cjson\Version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cJSON.h:146](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L146) · [cJSON.h:147](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147) · [test.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L262)


<a id="method-capi_82f823ad5301e890"></a>
## `cJSON_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `object` | `void *` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void ) cJSON_free ( void * object )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\cjson\free(object := input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:300](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a969b97d074e0f05"></a>
## `cJSON_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )
```

object malloc/free, использующие function malloc/free, установленные с помощью cJSON_InitHooks.

**Native result:** `void *`.

**Форма вызова:**

```lm2
document\json\cjson\malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cJSON.h:298](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L298) · [cJSON.h:299](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)
