# pdf_extra:pdfio — справка по методам

Закреплённая версия исходников: `1.6.6`. Лицензия: Apache-2.0 с необязательными исключениями; уведомления для встроенных MD5 (в стиле Zlib) и SHA-256 (BSD-3-Clause); данные ICC под CC0-1.0.

<a id="example"></a>
## Пример на LMX · `pdfioArrayGetSize`

В открытом PDF создадим массив и добавим в него числа 1 и 2 через `pdfioArrayAppendNumber`. Узнаем, сколько элементов можно прочитать.

```lm2
PdfArraySize:
    @document\pdf\pdfio\pdfio_array_t: numbers
    return: size_t
    run:
        return: document\pdf\pdfio\pdfioArrayGetSize(numbers)
```

Размер равен 2. При нумерации с нуля последний элемент имеет индекс 1.

[`pdfioArrayGetSize`](#method-capi_98004f45defe6c26)

## Практические примеры

- [Сохранить PDF и прочитать его метаданные](#scenario-more_data_pdfio_metadata)

## Примеры вызовов

[`pdfioContentSave`](#worked-capi_4f83d7353c43eb0f) · [`pdfioContentStroke`](#worked-capi_67d88a5d3f4d66eb) · [`pdfioDictGetNumPairs`](#worked-capi_2a874837a6573db7) · [`pdfioImageGetBytesPerLine`](#worked-capi_663a1ea8da87e7af)

[`pdfioObjGetLength`](#worked-capi_b90ea813a21b7f01) · [`pdfioStreamClose`](#worked-capi_b25329a67df41f71) · [`ttfGetNumFonts`](#worked-capi_2dc6f4ffcce21db2) · [`ttfGetVersion`](#worked-capi_fe09e61d9d12d481)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_1b3155b96ef3418e"></a>
## `pdfioArrayAppendArray`

function...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `@pdfio_array_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendArray`](../document.lm2#L102106):**

```lm2
document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
```

**Реализация C:** [pdfio-array.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-25)

Источник: [pdfio.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:102098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098) · [pdfio.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:102098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098) · [pdfio-array.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-26) · [pdfio-array.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-27)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:132 (pdfio: pdfioArrayAppendArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:102098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098)


<a id="method-capi_a3a65ca1df58d5a9"></a>
## `pdfioArrayAppendBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `const: @uchar` | [in] Значение. |
| `valuelen` | `size_t` | [in] Длина value. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendBinary`](../document.lm2#L100212):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
```

**Реализация C:** [pdfio-array.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-49)

Источник: [pdfio.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100203) · [pdfio-array.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-50) · [pdfio-array.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-51) · [pdfio-array.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:133 (pdfio: pdfioArrayAppendBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100203)


<a id="method-capi_f12ec090c48c204c"></a>
## `pdfioArrayAppendBoolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `native_bool` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendBoolean ( pdfio_array_t * a , bool value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendBoolean`](../document.lm2#L100236):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
```

**Реализация C:** [pdfio-array.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-87)

Источник: [pdfio.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100229) · [pdfio-array.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-88) · [pdfio-array.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:134 (pdfio: pdfioArrayAppendBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100229)


<a id="method-capi_49584214d88253d8"></a>
## `pdfioArrayAppendDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `time_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendDate ( pdfio_array_t * a , time_t value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendDate`](../document.lm2#L100387):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
```

**Реализация C:** [pdfio-array.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-111)

Источник: [pdfio.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100380) · [pdfio-array.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-112) · [pdfio-array.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:135 (pdfio: pdfioArrayAppendDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100380)


<a id="method-capi_e09a975179ac17a8"></a>
## `pdfioArrayAppendDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `@pdfio_dict_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendDict ( pdfio_array_t * a , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendDict`](../document.lm2#L100248):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
```

**Реализация C:** [pdfio-array.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-135)

Источник: [pdfio.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100241) · [pdfio-array.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-136) · [pdfio-array.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:136 (pdfio: pdfioArrayAppendDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100241)


<a id="method-capi_13175d3256cdc4bb"></a>
## `pdfioArrayAppendName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `const: @char` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendName`](../document.lm2#L100192):**

```lm2
document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
```

**Реализация C:** [pdfio-array.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-159)

Источник: [pdfio.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185) · [pdfio-array.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-160) · [pdfio-array.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:137 (pdfio: pdfioArrayAppendName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185)


<a id="method-capi_e52d5a6fcb4db201"></a>
## `pdfioArrayAppendNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `double` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendNumber ( pdfio_array_t * a , double value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendNumber`](../document.lm2#L100224):**

```lm2
document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
```

**Реализация C:** [pdfio-array.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-183)

Источник: [pdfio.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100217) · [pdfio-array.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-184) · [pdfio-array.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-185)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:138 (pdfio: pdfioArrayAppendNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100217)


<a id="method-capi_0659fad67cedef73"></a>
## `pdfioArrayAppendObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `@pdfio_obj_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendObj ( pdfio_array_t * a , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendObj`](../document.lm2#L100260):**

```lm2
document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
```

**Реализация C:** [pdfio-array.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-207)

Источник: [pdfio.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100253) · [pdfio-array.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-208) · [pdfio-array.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:139 (pdfio: pdfioArrayAppendObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100253)


<a id="method-capi_d88155222432ef01"></a>
## `pdfioArrayAppendString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `const: @char` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendString`](../document.lm2#L100198):**

```lm2
document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
```

**Реализация C:** [pdfio-array.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-232)

Источник: [pdfio.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185) · [pdfio-array.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-233) · [pdfio-array.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:140 (pdfio: pdfioArrayAppendString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185)


<a id="method-capi_9b6df76da86683ba"></a>
## `pdfioArrayCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `a` | `@pdfio_array_t` | [in] Исходный array. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCopy ( pdfio_file_t * pdf , pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCopy`](../document.lm2#L100956):**

```lm2
document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
```

**Реализация C:** [pdfio-array.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

Источник: [pdfio.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:100949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100949) · [pdfio-array.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-257) · [pdfio-array.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:141 (pdfio: pdfioArrayCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:100949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100949)


<a id="method-capi_0a9d87dfcc2ecb2b"></a>
## `pdfioArrayCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreate`](../document.lm2#L102184):**

```lm2
document\pdf\pdfio\pdfioArrayCreate(input_pdf)
```

**Реализация C:** [pdfio-array.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-301)

Источник: [pdfio.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:142 (pdfio: pdfioArrayCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)


<a id="method-capi_6a19a7e1fd01e939"></a>
## `pdfioArrayCreateColorFromICCObj`

function...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `icc_object` | `@pdfio_obj_t` | [in] Object ICC profile. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromICCObj`](../document.lm2#L101027):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function цветового array...

</details>

**Реализация C:** [pdfio-content.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-200)

Источник: [pdfio-content.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:101019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101019) · [pdfio-content.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:101019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101019) · [pdfio-content.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-202) · [pdfio-content.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:65 (pdfio: pdfioArrayCreateColorFromICCObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:101019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101019)


<a id="method-capi_0cc06e5fcf141931"></a>
## `pdfioArrayCreateColorFromMatrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `num_colors` | `size_t` | [in] Число colors: 1 или 3. |
| `gamma` | `double` | [in] Значение gamma. |
| `matrix` | `const: @[][3]double` | [in] XYZ transform. |
| `white_point` | `const: @[]double` | [in] White point. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromMatrix`](../document.lm2#L101110):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
```

**Реализация C:** [pdfio-content.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-227)

Источник: [pdfio-content.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:101097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101097) · [pdfio-content.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-230) · [pdfio-content.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-231) · [pdfio-content.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-229) · [pdfio-content.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-228) · [pdfio-content.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:66 (pdfio: pdfioArrayCreateColorFromMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:101097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101097)


<a id="method-capi_d8c292ef14facb46"></a>
## `pdfioArrayCreateColorFromPalette`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `num_colors` | `size_t` | [in] Число colors. |
| `colors` | `const: @uchar` | [in] RGB values цветов. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromPalette`](../document.lm2#L101092):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
```

**Реализация C:** [pdfio-content.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-313)

Источник: [pdfio-content.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:101083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101083) · [pdfio-content.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-316) · [pdfio-content.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-315) · [pdfio-content.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:67 (pdfio: pdfioArrayCreateColorFromPalette)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:101083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101083)


<a id="method-capi_c0d0ef9dd3498f50"></a>
## `pdfioArrayCreateColorFromPrimaries`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `num_colors` | `size_t` | [in] Число colors: 1 или 3. |
| `gamma` | `double` | [in] Значение gamma. |
| `wx` | `double` | [in] X chromaticity white point. |
| `wy` | `double` | [in] Y chromaticity white point. |
| `rx` | `double` | [in] X chromaticity красного цвета. |
| `ry` | `double` | [in] Y chromaticity красного цвета. |
| `gx` | `double` | [in] X chromaticity зелёного цвета. |
| `gy` | `double` | [in] Y chromaticity зелёного цвета. |
| `bx` | `double` | [in] X chromaticity blue primary. |
| `by` | `double` | [in] Y chromaticity blue primary. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPrimaries ( pdfio_file_t * pdf , size_t num_colors , double gamma , double wx , double wy , double rx , double ry , double gx , double gy , double bx , double by ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromPrimaries`](../document.lm2#L101140):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
```

**Реализация C:** [pdfio-content.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-343)

Источник: [pdfio-content.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:101115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101115) · [pdfio-content.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-353) · [pdfio-content.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-354) · [pdfio-content.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-346) · [pdfio-content.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-351) · [pdfio-content.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-352) · [pdfio-content.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-345) · [pdfio-content.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-344) · [pdfio-content.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-349) · [pdfio-content.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-350) · [pdfio-content.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-347) · [pdfio-content.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-348)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:68 (pdfio: pdfioArrayCreateColorFromPrimaries)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:101115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101115)


<a id="method-capi_b18764a8e7aae02e"></a>
## `pdfioArrayCreateColorFromStandard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `num_colors` | `size_t` | [in] Число colors: 1, 3 или 4. |
| `cs` | `pdfio_cs_t` | [in] Color space enum. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromStandard ( pdfio_file_t * pdf , size_t num_colors , pdfio_cs_t cs )
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromStandard`](../document.lm2#L101154):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
```

**Реализация C:** [pdfio-content.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-419)

Источник: [pdfio-content.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:101145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101145) · [pdfio-content.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-422) · [pdfio-content.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-421) · [pdfio-content.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-420)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:69 (pdfio: pdfioArrayCreateColorFromStandard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:101145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101145)


<a id="method-capi_ed3b6f95970ba498"></a>
## `pdfioArrayGetArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayGetArray ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayGetArray`](../document.lm2#L100272):**

```lm2
document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
```

**Реализация C:** [pdfio-array.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

Источник: [pdfio.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:100265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100265) · [pdfio-array.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406) · [pdfio-array.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-407)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:143 (pdfio: pdfioArrayGetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:100265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100265)


<a id="method-capi_d4c001a8b27eb874"></a>
## `pdfioArrayGetBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |
| `length` | `@size_t` | [out] Длина string. |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * pdfioArrayGetBinary ( pdfio_array_t * a , size_t n , size_t * length ) _PDFIO_PUBLIC
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`pdfioArrayGetBinary`](../document.lm2#L100375):**

```lm2
document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
```

**Реализация C:** [pdfio-array.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-421)

Источник: [pdfio.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:100366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100366) · [pdfio-array.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-422) · [pdfio-array.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-424) · [pdfio-array.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-423)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:144 (pdfio: pdfioArrayGetBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:100366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100366)


<a id="method-capi_855bfcc9408afd67"></a>
## `pdfioArrayGetBoolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayGetBoolean ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayGetBoolean`](../document.lm2#L100311):**

```lm2
document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
```

**Реализация C:** [pdfio-array.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

Источник: [pdfio.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304) · [pdfio-array.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455) · [pdfio-array.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-456)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:145 (pdfio: pdfioArrayGetBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304)


<a id="method-capi_ba3175cdd74c1cd2"></a>
## `pdfioArrayGetDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `time_t`.

```c
extern time_t pdfioArrayGetDate ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `time_t`.

**Форма вызова [`pdfioArrayGetDate`](../document.lm2#L100361):**

```lm2
document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
```

**Реализация C:** [pdfio-array.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

Источник: [pdfio.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100354) · [pdfio-array.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470) · [pdfio-array.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-471)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:146 (pdfio: pdfioArrayGetDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100354)


<a id="method-capi_0013afe182a653e5"></a>
## `pdfioArrayGetDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioArrayGetDict ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioArrayGetDict`](../document.lm2#L100339):**

```lm2
document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
```

**Реализация C:** [pdfio-array.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

Источник: [pdfio.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100332) · [pdfio-array.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485) · [pdfio-array.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:147 (pdfio: pdfioArrayGetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100332)


<a id="method-capi_b42190da4c35685d"></a>
## `pdfioArrayGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioArrayGetName`](../document.lm2#L100283):**

```lm2
document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
```

**Реализация C:** [pdfio-array.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

Источник: [pdfio.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276) · [pdfio-array.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500) · [pdfio-array.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:148 (pdfio: pdfioArrayGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276)


<a id="method-capi_644109ee9227e8f5"></a>
## `pdfioArrayGetNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `double`.

```c
extern double pdfioArrayGetNumber ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioArrayGetNumber`](../document.lm2#L100300):**

```lm2
document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
```

**Реализация C:** [pdfio-array.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

Источник: [pdfio.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100293) · [pdfio-array.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515) · [pdfio-array.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:149 (pdfio: pdfioArrayGetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100293)


<a id="method-capi_5a377cfc177162a5"></a>
## `pdfioArrayGetObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioArrayGetObj ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioArrayGetObj`](../document.lm2#L100350):**

```lm2
document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
```

**Реализация C:** [pdfio-array.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

Источник: [pdfio.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100343) · [pdfio-array.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530) · [pdfio-array.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-531)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:150 (pdfio: pdfioArrayGetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100343)


<a id="method-capi_98004f45defe6c26"></a>
## `pdfioArrayGetSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | Массив PDF, для которого запрашивается число сохранённых значений. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioArrayGetSize ( pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioArrayGetSize`](../document.lm2#L102094):**

```lm2
document\pdf\pdfio\pdfioArrayGetSize(input_a)
```

**Реализация C:** [pdfio-array.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-545)

Источник: [pdfio.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:102089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102089)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:151 (pdfio: pdfioArrayGetSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:102089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102089)


<a id="method-capi_ad8f8df992374a2f"></a>
## `pdfioArrayGetString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioArrayGetString`](../document.lm2#L100289):**

```lm2
document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
```

**Реализация C:** [pdfio-array.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

Источник: [pdfio.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276) · [pdfio-array.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580) · [pdfio-array.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-581)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:152 (pdfio: pdfioArrayGetString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276)


<a id="method-capi_1a762650a2955b6b"></a>
## `pdfioArrayGetType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `pdfio_valtype_t`.

```c
extern pdfio_valtype_t pdfioArrayGetType ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_valtype_t`.

**Форма вызова [`pdfioArrayGetType`](../document.lm2#L100328):**

```lm2
document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
```

**Реализация C:** [pdfio-array.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

Источник: [pdfio.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:100321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100321) · [pdfio-array.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595) · [pdfio-array.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-596)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:153 (pdfio: pdfioArrayGetType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:100321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100321)


<a id="method-capi_8d8fa98a07dbc8d8"></a>
## `pdfioArrayRemove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayRemove ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayRemove`](../document.lm2#L100317):**

```lm2
document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
```

**Реализация C:** [pdfio-array.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

Источник: [pdfio.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304) · [pdfio-array.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675) · [pdfio-array.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-676)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:154 (pdfio: pdfioArrayRemove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304)


<a id="method-capi_fe05d65dab9bdebe"></a>
## `pdfioContentBeginMarked`

PDF function рисования контента...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `tag` | `const: @char` | [in] Имя tag для marked content. |
| `dict` | `@pdfio_dict_t` | [in] Dictionary parameters либо `NULL`, если их нет. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentBeginMarked`](../document.lm2#L101301):**

```lm2
document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
```

**Реализация C:** [pdfio-content.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-484)

Источник: [pdfio-content.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:101291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101291) · [pdfio-content.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:101291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101291) · [pdfio-content.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-487) · [pdfio-content.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-485) · [pdfio-content.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:72 (pdfio: pdfioContentBeginMarked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:101291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101291)


<a id="method-capi_736ccbbdc5748892"></a>
## `pdfioContentClip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `even_odd` | `native_bool` | [in] Выбор even/odd fill вместо non-zero winding rule. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentClip ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentClip`](../document.lm2#L101697):**

```lm2
document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
```

**Реализация C:** [pdfio-content.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-529)

Источник: [pdfio-content.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690) · [pdfio-content.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-531) · [pdfio-content.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-530)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:73 (pdfio: pdfioContentClip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690)


<a id="method-capi_f804db2d77f5232a"></a>
## `pdfioContentDrawImage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const: @char` | [in] Имя image. |
| `x` | `double` | [in] X offset image. |
| `y` | `double` | [in] Y offset image. |
| `w` | `double` | [in] Ширина image. |
| `h` | `double` | [in] Высота image. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentDrawImage`](../document.lm2#L101286):**

```lm2
document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
```

**Реализация C:** [pdfio-content.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-545)

Источник: [pdfio-content.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:101271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101271) · [pdfio-content.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-551) · [pdfio-content.c:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-547) · [pdfio-content.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-546) · [pdfio-content.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-550) · [pdfio-content.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-548) · [pdfio-content.c:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:74 (pdfio: pdfioContentDrawImage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:101271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101271)


<a id="method-capi_2931cb3a9b38fa9b"></a>
## `pdfioContentEndMarked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentEndMarked ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentEndMarked`](../document.lm2#L102340):**

```lm2
document\pdf\pdfio\pdfioContentEndMarked(input_st)
```

**Реализация C:** [pdfio-content.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-567)

Источник: [pdfio-content.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-568)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:75 (pdfio: pdfioContentEndMarked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_62290b2cd4956539"></a>
## `pdfioContentFill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `even_odd` | `native_bool` | [in] Выбор even/odd fill вместо non-zero winding rule. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentFill ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentFill`](../document.lm2#L101703):**

```lm2
document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
```

**Реализация C:** [pdfio-content.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-579)

Источник: [pdfio-content.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690) · [pdfio-content.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-581) · [pdfio-content.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-580)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:76 (pdfio: pdfioContentFill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690)


<a id="method-capi_8a825eddf831991a"></a>
## `pdfioContentFillAndStroke`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `even_odd` | `native_bool` | [in] Выбор even/odd fill вместо non-zero winding. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentFillAndStroke ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentFillAndStroke`](../document.lm2#L101709):**

```lm2
document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
```

**Реализация C:** [pdfio-content.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-592)

Источник: [pdfio-content.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690) · [pdfio-content.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-594) · [pdfio-content.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-593)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:77 (pdfio: pdfioContentFillAndStroke)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690)


<a id="method-capi_e76f9d4d5575d852"></a>
## `pdfioContentMatrixConcat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `m` | `pdfio_matrix_t` | [in] Transform matrix. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentMatrixConcat ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentMatrixConcat`](../document.lm2#L101777):**

```lm2
document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
```

**Реализация C:** [pdfio-content.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-606)

Источник: [pdfio-content.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770) · [pdfio-content.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-608) · [pdfio-content.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-607)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:78 (pdfio: pdfioContentMatrixConcat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770)


<a id="method-capi_2403ecd85f2ab93d"></a>
## `pdfioContentMatrixRotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `degrees` | `double` | [in] Угол rotation в градусах против часовой стрелки. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentMatrixRotate ( pdfio_stream_t * st , double degrees ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentMatrixRotate`](../document.lm2#L101327):**

```lm2
document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
```

**Реализация C:** [pdfio-content.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-619)

Источник: [pdfio-content.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:101320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101320) · [pdfio-content.c:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-621) · [pdfio-content.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-620)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:79 (pdfio: pdfioContentMatrixRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:101320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101320)


<a id="method-capi_a35cc59cd2011c96"></a>
## `pdfioContentMatrixScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `sx` | `double` | [in] X scale. |
| `sy` | `double` | [in] Y scale. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentMatrixScale ( pdfio_stream_t * st , double sx , double sy ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentMatrixScale`](../document.lm2#L101453):**

```lm2
document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
```

**Реализация C:** [pdfio-content.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-638)

Источник: [pdfio-content.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:101444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101444) · [pdfio-content.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-639) · [pdfio-content.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-640) · [pdfio-content.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:80 (pdfio: pdfioContentMatrixScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:101444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101444)


<a id="method-capi_f3e2895601f52d91"></a>
## `pdfioContentMatrixTranslate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `tx` | `double` | [in] X offset. |
| `ty` | `double` | [in] Y offset. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentMatrixTranslate ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentMatrixTranslate`](../document.lm2#L101466):**

```lm2
document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
```

**Реализация C:** [pdfio-content.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-652)

Источник: [pdfio-content.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457) · [pdfio-content.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-653) · [pdfio-content.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-654) · [pdfio-content.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-655)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:81 (pdfio: pdfioContentMatrixTranslate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457)


<a id="method-capi_2b074edc7cba1d7b"></a>
## `pdfioContentPathClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathClose`](../document.lm2#L102345):**

```lm2
document\pdf\pdfio\pdfioContentPathClose(input_st)
```

**Реализация C:** [pdfio-content.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-666)

Источник: [pdfio-content.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-667)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:82 (pdfio: pdfioContentPathClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_2400790a543ab6c5"></a>
## `pdfioContentPathCurve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `x1` | `double` | [in] X position 1. |
| `y1` | `double` | [in] Y position 1. |
| `x2` | `double` | [in] X position 2. |
| `y2` | `double` | [in] Y position 2. |
| `x3` | `double` | [in] X position 3. |
| `y3` | `double` | [in] Y position 3. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathCurve ( pdfio_stream_t * st , double x1 , double y1 , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathCurve`](../document.lm2#L101655):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
```

**Реализация C:** [pdfio-content.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-678)

Источник: [pdfio-content.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101638) · [pdfio-content.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-679) · [pdfio-content.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-680) · [pdfio-content.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-682) · [pdfio-content.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-684) · [pdfio-content.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-681) · [pdfio-content.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-683) · [pdfio-content.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-685)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:83 (pdfio: pdfioContentPathCurve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101638)


<a id="method-capi_05c139fa17f813f9"></a>
## `pdfioContentPathCurve13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `x1` | `double` | [in] X position 1. |
| `y1` | `double` | [in] Y position 1. |
| `x3` | `double` | [in] X position 3. |
| `y3` | `double` | [in] Y position 3. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathCurve13 ( pdfio_stream_t * st , double x1 , double y1 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathCurve13`](../document.lm2#L101599):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
```

**Реализация C:** [pdfio-content.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-696)

Источник: [pdfio-content.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:101586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101586) · [pdfio-content.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-697) · [pdfio-content.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-698) · [pdfio-content.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-700) · [pdfio-content.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-699) · [pdfio-content.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-701)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:84 (pdfio: pdfioContentPathCurve13)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:101586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101586)


<a id="method-capi_59db04057fa6c94d"></a>
## `pdfioContentPathCurve23`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `x2` | `double` | [in] X position 2. |
| `y2` | `double` | [in] Y position 2. |
| `x3` | `double` | [in] X position 3. |
| `y3` | `double` | [in] Y position 3. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathCurve23 ( pdfio_stream_t * st , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathCurve23`](../document.lm2#L101616):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
```

**Реализация C:** [pdfio-content.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-712)

Источник: [pdfio-content.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101603) · [pdfio-content.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-713) · [pdfio-content.c:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-714) · [pdfio-content.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-716) · [pdfio-content.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-715) · [pdfio-content.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-717)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:85 (pdfio: pdfioContentPathCurve23)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101603)


<a id="method-capi_142547a1f5f81c48"></a>
## `pdfioContentPathEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | Записываемый поток содержимого PDF для операторов рисования либо текста и их операндов. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathEnd`](../document.lm2#L102350):**

```lm2
document\pdf\pdfio\pdfioContentPathEnd(input_st)
```

**Реализация C:** [pdfio-content.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-730)

Источник: [pdfio-content.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:86 (pdfio: pdfioContentPathEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_6dc1da7d167950b7"></a>
## `pdfioContentPathLineTo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `x` | `double` | [in] X position. |
| `y` | `double` | [in] Y position. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathLineTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathLineTo`](../document.lm2#L101493):**

```lm2
document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
```

**Реализация C:** [pdfio-content.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-741)

Источник: [pdfio-content.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484) · [pdfio-content.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-742) · [pdfio-content.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-743) · [pdfio-content.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-744)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:87 (pdfio: pdfioContentPathLineTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484)


<a id="method-capi_7151ed5598ab2762"></a>
## `pdfioContentPathMoveTo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `x` | `double` | [in] X position. |
| `y` | `double` | [in] Y position. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathMoveTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathMoveTo`](../document.lm2#L101500):**

```lm2
document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
```

**Реализация C:** [pdfio-content.c:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-755)

Источник: [pdfio-content.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484) · [pdfio-content.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-756) · [pdfio-content.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-757) · [pdfio-content.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-758)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:88 (pdfio: pdfioContentPathMoveTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484)


<a id="method-capi_21145a614bd24101"></a>
## `pdfioContentPathRect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `x` | `double` | [in] X offset. |
| `y` | `double` | [in] Y offset. |
| `width` | `double` | [in] Ширина. |
| `height` | `double` | [in] Высота. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentPathRect ( pdfio_stream_t * st , double x , double y , double width , double height ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentPathRect`](../document.lm2#L101633):**

```lm2
document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
```

**Реализация C:** [pdfio-content.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-769)

Источник: [pdfio-content.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:101620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101620) · [pdfio-content.c:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-774) · [pdfio-content.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-770) · [pdfio-content.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-773) · [pdfio-content.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-771) · [pdfio-content.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-772)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:89 (pdfio: pdfioContentPathRect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:101620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101620)


<a id="method-capi_b98461d5b6852b6d"></a>
## `pdfioContentRestore`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentRestore ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentRestore`](../document.lm2#L102355):**

```lm2
document\pdf\pdfio\pdfioContentRestore(input_st)
```

**Реализация C:** [pdfio-content.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-785)

Источник: [pdfio-content.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-786)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:90 (pdfio: pdfioContentRestore)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_4f83d7353c43eb0f"></a>
## `pdfioContentSave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | Записываемый поток содержимого PDF для операторов рисования либо текста и их операндов. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSave ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSave`](../document.lm2#L102360):**

```lm2
document\pdf\pdfio\pdfioContentSave(input_st)
```

<a id="worked-capi_4f83d7353c43eb0f"></a>
**Пример на LMX · `pdfioContentSave`**

Сохраним ответ `pdfioContentSave` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\pdf\pdfio\pdfioContentSave(st)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [pdfio-content.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-797)

Источник: [pdfio-content.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:91 (pdfio: pdfioContentSave)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_69971e4747beb8d0"></a>
## `pdfioContentSetDashPattern`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `phase` | `double` | [in] Phase — offset внутри pattern. |
| `on` | `double` | [in] Длина штриха (on). |
| `off` | `double` | [in] Длина пропуска (off). |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetDashPattern ( pdfio_stream_t * st , double phase , double on , double off ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetDashPattern`](../document.lm2#L101516):**

```lm2
document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
```

**Реализация C:** [pdfio-content.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-811)

Источник: [pdfio-content.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101505) · [pdfio-content.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-815) · [pdfio-content.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-814) · [pdfio-content.c:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-813) · [pdfio-content.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-812)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:92 (pdfio: pdfioContentSetDashPattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101505)


<a id="method-capi_f23cadd76c510abc"></a>
## `pdfioContentSetFillColorDeviceCMYK`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `c` | `double` | [in] Cyan component от 0.0 до 1.0. |
| `m` | `double` | [in] Значение magenta от 0.0 до 1.0. |
| `y` | `double` | [in] Значение yellow от 0.0 до 1.0. |
| `k` | `double` | [in] Black component от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorDeviceCMYK`](../document.lm2#L101573):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

**Реализация C:** [pdfio-content.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-831)

Источник: [pdfio-content.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560) · [pdfio-content.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-833) · [pdfio-content.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-836) · [pdfio-content.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-834) · [pdfio-content.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-832) · [pdfio-content.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-835)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:93 (pdfio: pdfioContentSetFillColorDeviceCMYK)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560)


<a id="method-capi_5c45572c435e16bc"></a>
## `pdfioContentSetFillColorDeviceGray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `g` | `double` | [in] Значение gray от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorDeviceGray`](../document.lm2#L101349):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
```

**Реализация C:** [pdfio-content.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-847)

Источник: [pdfio-content.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-849) · [pdfio-content.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-848)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:94 (pdfio: pdfioContentSetFillColorDeviceGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)


<a id="method-capi_0941b04df0008f97"></a>
## `pdfioContentSetFillColorDeviceRGB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `r` | `double` | [in] Значение red от 0.0 до 1.0. |
| `g` | `double` | [in] Значение green от 0.0 до 1.0. |
| `b` | `double` | [in] Blue component от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorDeviceRGB`](../document.lm2#L101531):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
```

**Реализация C:** [pdfio-content.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-860)

Источник: [pdfio-content.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-864) · [pdfio-content.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-863) · [pdfio-content.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-862) · [pdfio-content.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-861)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:95 (pdfio: pdfioContentSetFillColorDeviceRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)


<a id="method-capi_3617514c1a1f72d2"></a>
## `pdfioContentSetFillColorGray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `g` | `double` | [in] Значение gray от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorGray`](../document.lm2#L101355):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
```

**Реализация C:** [pdfio-content.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-875)

Источник: [pdfio-content.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-877) · [pdfio-content.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-876)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:96 (pdfio: pdfioContentSetFillColorGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)


<a id="method-capi_6fa5184ba3e03fa0"></a>
## `pdfioContentSetFillColorRGB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `r` | `double` | [in] Значение red от 0.0 до 1.0. |
| `g` | `double` | [in] Значение green от 0.0 до 1.0. |
| `b` | `double` | [in] Blue component от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorRGB`](../document.lm2#L101539):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
```

**Реализация C:** [pdfio-content.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-888)

Источник: [pdfio-content.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-892) · [pdfio-content.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-891) · [pdfio-content.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-890) · [pdfio-content.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-889)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:97 (pdfio: pdfioContentSetFillColorRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)


<a id="method-capi_14e2a08904d3f6f9"></a>
## `pdfioContentSetFillColorSpace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const: @char` | [in] Имя color space. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorSpace`](../document.lm2#L101235):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
```

**Реализация C:** [pdfio-content.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-903)

Источник: [pdfio-content.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228) · [pdfio-content.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-905) · [pdfio-content.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-904)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:98 (pdfio: pdfioContentSetFillColorSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228)


<a id="method-capi_717bc506cd33f850"></a>
## `pdfioContentSetFlatness`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `f` | `double` | [in] Значение flatness от 0.0 до 100.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFlatness ( pdfio_stream_t * st , double f ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFlatness`](../document.lm2#L101338):**

```lm2
document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
```

**Реализация C:** [pdfio-content.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-916)

Источник: [pdfio-content.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101331) · [pdfio-content.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-918) · [pdfio-content.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:99 (pdfio: pdfioContentSetFlatness)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101331)


<a id="method-capi_a1aa5ddfe4ff2e85"></a>
## `pdfioContentSetLineCap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `lc` | `pdfio_linecap_t` | [in] Значение line cap. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetLineCap ( pdfio_stream_t * st , pdfio_linecap_t lc ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetLineCap`](../document.lm2#L101753):**

```lm2
document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
```

**Реализация C:** [pdfio-content.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-929)

Источник: [pdfio-content.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:101746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101746) · [pdfio-content.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-931) · [pdfio-content.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-930)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:100 (pdfio: pdfioContentSetLineCap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:101746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101746)


<a id="method-capi_71e76462834d4d55"></a>
## `pdfioContentSetLineJoin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `lj` | `pdfio_linejoin_t` | [in] Значение line join. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetLineJoin ( pdfio_stream_t * st , pdfio_linejoin_t lj ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetLineJoin`](../document.lm2#L101765):**

```lm2
document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
```

**Реализация C:** [pdfio-content.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-942)

Источник: [pdfio-content.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101758) · [pdfio-content.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-944) · [pdfio-content.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-943)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:101 (pdfio: pdfioContentSetLineJoin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101758)


<a id="method-capi_eb2a06a86ad24845"></a>
## `pdfioContentSetLineWidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `width` | `double` | [in] Ширина линии. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetLineWidth ( pdfio_stream_t * st , double width ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetLineWidth`](../document.lm2#L101439):**

```lm2
document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
```

**Реализация C:** [pdfio-content.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-955)

Источник: [pdfio-content.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101432) · [pdfio-content.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-956) · [pdfio-content.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:102 (pdfio: pdfioContentSetLineWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101432)


<a id="method-capi_6dbd35187854ac98"></a>
## `pdfioContentSetMiterLimit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `limit` | `double` | [in] Значение miter limit. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetMiterLimit ( pdfio_stream_t * st , double limit ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetMiterLimit`](../document.lm2#L101389):**

```lm2
document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
```

**Реализация C:** [pdfio-content.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-968)

Источник: [pdfio-content.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:101382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101382) · [pdfio-content.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-970) · [pdfio-content.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-969)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:103 (pdfio: pdfioContentSetMiterLimit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:101382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101382)


<a id="method-capi_326b2d5f095e7a9d"></a>
## `pdfioContentSetStrokeColorDeviceCMYK`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `c` | `double` | [in] Cyan component от 0.0 до 1.0. |
| `m` | `double` | [in] Значение magenta от 0.0 до 1.0. |
| `y` | `double` | [in] Значение yellow от 0.0 до 1.0. |
| `k` | `double` | [in] Black component от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorDeviceCMYK`](../document.lm2#L101582):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

**Реализация C:** [pdfio-content.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-981)

Источник: [pdfio-content.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560) · [pdfio-content.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-983) · [pdfio-content.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-986) · [pdfio-content.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-984) · [pdfio-content.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-982) · [pdfio-content.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-985)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:104 (pdfio: pdfioContentSetStrokeColorDeviceCMYK)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560)


<a id="method-capi_8edeff5831e9d58b"></a>
## `pdfioContentSetStrokeColorDeviceGray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `g` | `double` | [in] Значение gray от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorDeviceGray`](../document.lm2#L101361):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
```

**Реализация C:** [pdfio-content.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-997)

Источник: [pdfio-content.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-999) · [pdfio-content.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-998)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:105 (pdfio: pdfioContentSetStrokeColorDeviceGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)


<a id="method-capi_453b81892e90f9cf"></a>
## `pdfioContentSetStrokeColorDeviceRGB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `r` | `double` | [in] Значение red от 0.0 до 1.0. |
| `g` | `double` | [in] Значение green от 0.0 до 1.0. |
| `b` | `double` | [in] Blue component от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorDeviceRGB`](../document.lm2#L101547):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
```

**Реализация C:** [pdfio-content.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1010)

Источник: [pdfio-content.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1014) · [pdfio-content.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1013) · [pdfio-content.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1012) · [pdfio-content.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1011)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:106 (pdfio: pdfioContentSetStrokeColorDeviceRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)


<a id="method-capi_8e84516cba91447b"></a>
## `pdfioContentSetStrokeColorGray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `g` | `double` | [in] Значение gray от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorGray`](../document.lm2#L101367):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
```

**Реализация C:** [pdfio-content.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1025)

Источник: [pdfio-content.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1027) · [pdfio-content.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1026)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:107 (pdfio: pdfioContentSetStrokeColorGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)


<a id="method-capi_c4ab5b17c9b3613d"></a>
## `pdfioContentSetStrokeColorRGB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `r` | `double` | [in] Значение red от 0.0 до 1.0. |
| `g` | `double` | [in] Значение green от 0.0 до 1.0. |
| `b` | `double` | [in] Blue component от 0.0 до 1.0. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorRGB`](../document.lm2#L101555):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
```

**Реализация C:** [pdfio-content.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1038)

Источник: [pdfio-content.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1042) · [pdfio-content.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1041) · [pdfio-content.c:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1040) · [pdfio-content.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1039)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:108 (pdfio: pdfioContentSetStrokeColorRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)


<a id="method-capi_fe6fac3cc55937cb"></a>
## `pdfioContentSetStrokeColorSpace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const: @char` | [in] Имя color space. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorSpace`](../document.lm2#L101241):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
```

**Реализация C:** [pdfio-content.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1053)

Источник: [pdfio-content.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228) · [pdfio-content.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1055) · [pdfio-content.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1054)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:109 (pdfio: pdfioContentSetStrokeColorSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228)


<a id="method-capi_6401884f7c91839b"></a>
## `pdfioContentSetTextCharacterSpacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `spacing` | `double` | [in] Character spacing. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextCharacterSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextCharacterSpacing`](../document.lm2#L101422):**

```lm2
document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
```

**Реализация C:** [pdfio-content.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1066)

Источник: [pdfio-content.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415) · [pdfio-content.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1068) · [pdfio-content.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1067)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:110 (pdfio: pdfioContentSetTextCharacterSpacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415)


<a id="method-capi_03b7d4f811c0fc36"></a>
## `pdfioContentSetTextFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const: @char` | [in] Имя font. |
| `size` | `double` | [in] Размер font. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextFont`](../document.lm2#L101266):**

```lm2
document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
```

**Реализация C:** [pdfio-content.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1079)

Источник: [pdfio-content.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:101257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101257) · [pdfio-content.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1081) · [pdfio-content.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1082) · [pdfio-content.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1080)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:111 (pdfio: pdfioContentSetTextFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:101257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101257)


<a id="method-capi_29f7c0baad9d8d47"></a>
## `pdfioContentSetTextLeading`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `leading` | `double` | [in] Значение leading — высота строки. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextLeading ( pdfio_stream_t * st , double leading ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextLeading`](../document.lm2#L101378):**

```lm2
document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
```

**Реализация C:** [pdfio-content.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1093)

Источник: [pdfio-content.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:101371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101371) · [pdfio-content.c:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1095) · [pdfio-content.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1094)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:112 (pdfio: pdfioContentSetTextLeading)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:101371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101371)


<a id="method-capi_4da7e77588c4850a"></a>
## `pdfioContentSetTextMatrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `m` | `pdfio_matrix_t` | [in] Transform matrix. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextMatrix ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextMatrix`](../document.lm2#L101783):**

```lm2
document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
```

**Реализация C:** [pdfio-content.c:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1106)

Источник: [pdfio-content.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770) · [pdfio-content.c:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1108) · [pdfio-content.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1107)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:113 (pdfio: pdfioContentSetTextMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770)


<a id="method-capi_3f51cac8b6bee61d"></a>
## `pdfioContentSetTextRenderingMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `mode` | `pdfio_textrendering_t` | [in] Text rendering mode. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextRenderingMode ( pdfio_stream_t * st , pdfio_textrendering_t mode ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextRenderingMode`](../document.lm2#L101795):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
```

**Реализация C:** [pdfio-content.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1119)

Источник: [pdfio-content.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101788) · [pdfio-content.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1121) · [pdfio-content.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:114 (pdfio: pdfioContentSetTextRenderingMode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101788)


<a id="method-capi_50dd6ba19cf64f1c"></a>
## `pdfioContentSetTextRise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `rise` | `double` | [in] Y offset. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextRise ( pdfio_stream_t * st , double rise ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextRise`](../document.lm2#L101411):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
```

**Реализация C:** [pdfio-content.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1132)

Источник: [pdfio-content.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:101404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101404) · [pdfio-content.c:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1134) · [pdfio-content.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:115 (pdfio: pdfioContentSetTextRise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:101404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101404)


<a id="method-capi_27099eb5337c6964"></a>
## `pdfioContentSetTextWordSpacing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `spacing` | `double` | [in] Расстояние между словами. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextWordSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextWordSpacing`](../document.lm2#L101428):**

```lm2
document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
```

**Реализация C:** [pdfio-content.c:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1145)

Источник: [pdfio-content.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415) · [pdfio-content.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1147) · [pdfio-content.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:116 (pdfio: pdfioContentSetTextWordSpacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415)


<a id="method-capi_2ba44347923507e0"></a>
## `pdfioContentSetTextXScaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `percent` | `double` | [in] Горизонтальный scale в процентах. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextXScaling ( pdfio_stream_t * st , double percent ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextXScaling`](../document.lm2#L101400):**

```lm2
document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
```

**Реализация C:** [pdfio-content.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1158)

Источник: [pdfio-content.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:101393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101393) · [pdfio-content.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1160) · [pdfio-content.c:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:117 (pdfio: pdfioContentSetTextXScaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:101393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101393)


<a id="method-capi_67d88a5d3f4d66eb"></a>
## `pdfioContentStroke`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | Записываемый поток содержимого PDF для операторов рисования либо текста и их операндов. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentStroke ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentStroke`](../document.lm2#L102365):**

```lm2
document\pdf\pdfio\pdfioContentStroke(input_st)
```

<a id="worked-capi_67d88a5d3f4d66eb"></a>
**Пример на LMX · `pdfioContentStroke`**

Сохраним ответ `pdfioContentStroke` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\pdf\pdfio\pdfioContentStroke(st)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [pdfio-content.c:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1171)

Источник: [pdfio-content.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:118 (pdfio: pdfioContentStroke)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_bd3e56e483ff65c1"></a>
## `pdfioContentTextBegin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextBegin ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextBegin`](../document.lm2#L102370):**

```lm2
document\pdf\pdfio\pdfioContentTextBegin(input_st)
```

**Реализация C:** [pdfio-content.c:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1182)

Источник: [pdfio-content.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:119 (pdfio: pdfioContentTextBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_08756c8eda5dfd77"></a>
## `pdfioContentTextEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | Записываемый поток содержимого PDF для операторов рисования либо текста и их операндов. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextEnd`](../document.lm2#L102375):**

```lm2
document\pdf\pdfio\pdfioContentTextEnd(input_st)
```

**Реализация C:** [pdfio-content.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1194)

Источник: [pdfio-content.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:120 (pdfio: pdfioContentTextEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_7c49212f4010fba2"></a>
## `pdfioContentTextMeasure`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@pdfio_obj_t` | [in] Font object, созданный @link pdfioFileCreateFontObjFromFile@. |
| `s` | `const: @char` | [in] UTF-8 string. |
| `size` | `double` | [in] Размер/высота font. |

**Тип результата LMX:** `double`.

```c
extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioContentTextMeasure`](../document.lm2#L101185):**

```lm2
document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
```

**Реализация C:** [pdfio-content.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1211)

Источник: [pdfio-content.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:101176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101176) · [pdfio-content.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1212) · [pdfio-content.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1213) · [pdfio-content.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1214)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:121 (pdfio: pdfioContentTextMeasure)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:101176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101176)


<a id="method-capi_2a9729c147729077"></a>
## `pdfioContentTextMoveLine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `tx` | `double` | [in] X offset. |
| `ty` | `double` | [in] Y offset. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextMoveLine ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextMoveLine`](../document.lm2#L101473):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
```

**Реализация C:** [pdfio-content.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1339)

Источник: [pdfio-content.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457) · [pdfio-content.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1340) · [pdfio-content.c:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1341) · [pdfio-content.c:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1342)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:122 (pdfio: pdfioContentTextMoveLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457)


<a id="method-capi_103b6013ebcf958c"></a>
## `pdfioContentTextMoveTo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `tx` | `double` | [in] X offset. |
| `ty` | `double` | [in] Y offset. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextMoveTo ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextMoveTo`](../document.lm2#L101480):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
```

**Реализация C:** [pdfio-content.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1353)

Источник: [pdfio-content.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457) · [pdfio-content.c:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1354) · [pdfio-content.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1355) · [pdfio-content.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1356)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:123 (pdfio: pdfioContentTextMoveTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457)


<a id="method-capi_24b7490dcaf81833"></a>
## `pdfioContentTextNewLine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextNewLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextNewLine`](../document.lm2#L102380):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLine(input_st)
```

**Реализация C:** [pdfio-content.c:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1369)

Источник: [pdfio-content.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1370)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:124 (pdfio: pdfioContentTextNewLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_239f77af6a6b69bf"></a>
## `pdfioContentTextNewLineShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `ws` | `double` | [in] Word spacing либо `0.0`, если его нет. |
| `cs` | `double` | [in] Character spacing; 0.0 отключает дополнительный интервал. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `s` | `const: @char` | [in] String для отображения. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextNewLineShow`](../document.lm2#L101673):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
```

**Реализация C:** [pdfio-content.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1402)

Источник: [pdfio-content.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:101660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101660) · [pdfio-content.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1405) · [pdfio-content.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1407) · [pdfio-content.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1403) · [pdfio-content.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1406) · [pdfio-content.c:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1404)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:125 (pdfio: pdfioContentTextNewLineShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:101660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101660)


<a id="method-capi_5b95c2427c2d51dc"></a>
## `pdfioContentTextNewLineShowf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `ws` | `double` | [in] Word spacing либо `0.0`, если его нет. |
| `cs` | `double` | [in] Character spacing; 0.0 отключает дополнительный интервал. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `format` | `const: @char` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioContentTextNewLineShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-content.c:1452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1452)

Источник: [pdfio-content.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136) · [pdfio-content.c:1455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1455) · [pdfio-content.c:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1457) · [pdfio-content.c:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1453) · [pdfio-content.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1456) · [pdfio-content.c:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1458) · [pdfio-content.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1454)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:126 (pdfio: pdfioContentTextNewLineShowf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136)


<a id="method-capi_75cd13b37193d279"></a>
## `pdfioContentTextNextLine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextNextLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextNextLine`](../document.lm2#L102385):**

```lm2
document\pdf\pdfio\pdfioContentTextNextLine(input_st)
```

**Реализация C:** [pdfio-content.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1383)

Источник: [pdfio-content.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1384)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:127 (pdfio: pdfioContentTextNextLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_56b6686b30dd04be"></a>
## `pdfioContentTextShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `s` | `const: @char` | [in] String для отображения. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextShow`](../document.lm2#L101723):**

```lm2
document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
```

**Реализация C:** [pdfio-content.c:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1483)

Источник: [pdfio-content.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101714) · [pdfio-content.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1486) · [pdfio-content.c:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1484) · [pdfio-content.c:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1485)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:128 (pdfio: pdfioContentTextShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101714)


<a id="method-capi_55c177b6b7717180"></a>
## `pdfioContentTextShowJustified`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `num_fragments` | `size_t` | [in] Число text fragments. |
| `offsets` | `const: @double` | [in] Text offsets перед fragments. |
| `fragments` | `const_char_ptr_const_ptr` | [in] Text fragments. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextShowJustified`](../document.lm2#L101741):**

```lm2
document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
```

**Реализация C:** [pdfio-content.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1549)

Источник: [pdfio-content.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:101728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101728) · [pdfio-content.c:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1554) · [pdfio-content.c:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1552) · [pdfio-content.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1553) · [pdfio-content.c:1550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1550) · [pdfio-content.c:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1551)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:130 (pdfio: pdfioContentTextShowJustified)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:101728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101728)


<a id="method-capi_65eedb18d8721ca4"></a>
## `pdfioContentTextShowf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `format` | `const: @char` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioContentTextShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-content.c:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1512)

Источник: [pdfio-content.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140) · [pdfio-content.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1515) · [pdfio-content.c:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1513) · [pdfio-content.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1514) · [pdfio-content.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:129 (pdfio: pdfioContentTextShowf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140)


<a id="method-capi_dcea4bff082ebb68"></a>
## `pdfioDictClear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictClear`](../document.lm2#L100438):**

```lm2
document\pdf\pdfio\pdfioDictClear(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

Источник: [pdfio.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431) · [pdfio-dict.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28) · [pdfio-dict.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-29)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:156 (pdfio: pdfioDictClear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431)


<a id="method-capi_28f401304fa125cf"></a>
## `pdfioDictCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `dict` | `@pdfio_dict_t` | [in] Исходный dictionary. |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictCopy ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioDictCopy`](../document.lm2#L100979):**

```lm2
document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
```

**Реализация C:** [pdfio-dict.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

Источник: [pdfio.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:100972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100972) · [pdfio-dict.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-72) · [pdfio-dict.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:157 (pdfio: pdfioDictCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:100972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100972)


<a id="method-capi_e5966116ce8840a5"></a>
## `pdfioDictCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioDictCreate`](../document.lm2#L102198):**

```lm2
document\pdf\pdfio\pdfioDictCreate(input_pdf)
```

**Реализация C:** [pdfio-dict.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-157)

Источник: [pdfio.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:158 (pdfio: pdfioDictCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)


<a id="method-capi_5311a9a5e732262c"></a>
## `pdfioDictGetArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioDictGetArray`](../document.lm2#L100472):**

```lm2
document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

Источник: [pdfio.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:100465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100465) · [pdfio-dict.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267) · [pdfio-dict.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:159 (pdfio: pdfioDictGetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:100465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100465)


<a id="method-capi_ff0235f42d6affb6"></a>
## `pdfioDictGetBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `length` | `@size_t` | [out] Длина value. |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`pdfioDictGetBinary`](../document.lm2#L100676):**

```lm2
document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
```

**Реализация C:** [pdfio-dict.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

Источник: [pdfio.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:100667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100667) · [pdfio-dict.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285) · [pdfio-dict.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-286) · [pdfio-dict.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-287)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:160 (pdfio: pdfioDictGetBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:100667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100667)


<a id="method-capi_9e68e57ff023da41"></a>
## `pdfioDictGetBoolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictGetBoolean`](../document.lm2#L100444):**

```lm2
document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

Источник: [pdfio.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431) · [pdfio-dict.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318) · [pdfio-dict.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:161 (pdfio: pdfioDictGetBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431)


<a id="method-capi_a413c6aa81077318"></a>
## `pdfioDictGetDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `time_t`.

```c
extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `time_t`.

**Форма вызова [`pdfioDictGetDate`](../document.lm2#L100494):**

```lm2
document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

Источник: [pdfio.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:100487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100487) · [pdfio-dict.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336) · [pdfio-dict.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-337)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:162 (pdfio: pdfioDictGetDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:100487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100487)


<a id="method-capi_2e2523a00a02bf11"></a>
## `pdfioDictGetDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioDictGetDict`](../document.lm2#L100399):**

```lm2
document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

Источник: [pdfio.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:100392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100392) · [pdfio-dict.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354) · [pdfio-dict.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:163 (pdfio: pdfioDictGetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:100392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100392)


<a id="method-capi_7f28308c4830d8da"></a>
## `pdfioDictGetKey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `n` | `size_t` | [in] Index пары, начиная с `0`. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioDictGetKey`](../document.lm2#L100715):**

```lm2
document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
```

**Реализация C:** [pdfio-dict.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

Источник: [pdfio.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:100708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100708) · [pdfio-dict.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395) · [pdfio-dict.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:164 (pdfio: pdfioDictGetKey)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:100708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100708)


<a id="method-capi_33a23cff58521e3b"></a>
## `pdfioDictGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioDictGetName`](../document.lm2#L100410):**

```lm2
document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

Источник: [pdfio.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403) · [pdfio-dict.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407) · [pdfio-dict.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:165 (pdfio: pdfioDictGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403)


<a id="method-capi_2a874837a6573db7"></a>
## `pdfioDictGetNumPairs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | Словарь PDF, для которого запрашивается число пар имени и значения. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioDictGetNumPairs ( pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioDictGetNumPairs`](../document.lm2#L102116):**

```lm2
document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
```

<a id="worked-capi_2a874837a6573db7"></a>
**Пример на LMX · `pdfioDictGetNumPairs`**

Сравним результат `pdfioDictGetNumPairs` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\pdf\pdfio\pdfioDictGetNumPairs(dict)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pdfio-dict.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-427)

Источник: [pdfio.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:102111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:166 (pdfio: pdfioDictGetNumPairs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:102111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)


<a id="method-capi_e689e203ad953e3d"></a>
## `pdfioDictGetNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `double`.

```c
extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioDictGetNumber`](../document.lm2#L100427):**

```lm2
document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

Источник: [pdfio.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:100420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100420) · [pdfio-dict.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438) · [pdfio-dict.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-439)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:167 (pdfio: pdfioDictGetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:100420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100420)


<a id="method-capi_8d1da5fc2af4030c"></a>
## `pdfioDictGetObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioDictGetObj`](../document.lm2#L100483):**

```lm2
document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

Источник: [pdfio.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:100476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100476) · [pdfio-dict.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456) · [pdfio-dict.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-457)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:168 (pdfio: pdfioDictGetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:100476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100476)


<a id="method-capi_01ea15476b91ddce"></a>
## `pdfioDictGetRect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `rect` | `@pdfio_rect_t` | [in] Прямоугольник. |

**Тип результата LMX:** `@pdfio_rect_t`.

```c
extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_rect_t *`.

**Форма вызова [`pdfioDictGetRect`](../document.lm2#L100649):**

```lm2
document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
```

**Реализация C:** [pdfio-dict.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

Источник: [pdfio.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:100640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100640) · [pdfio-dict.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474) · [pdfio-dict.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-475) · [pdfio-dict.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:169 (pdfio: pdfioDictGetRect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:100640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100640)


<a id="method-capi_450b4d135b979dfd"></a>
## `pdfioDictGetString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioDictGetString`](../document.lm2#L100416):**

```lm2
document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

Источник: [pdfio.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403) · [pdfio-dict.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523) · [pdfio-dict.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:170 (pdfio: pdfioDictGetString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403)


<a id="method-capi_9495b9dd0e11908c"></a>
## `pdfioDictGetType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `pdfio_valtype_t`.

```c
extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_valtype_t`.

**Форма вызова [`pdfioDictGetType`](../document.lm2#L100461):**

```lm2
document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

Источник: [pdfio.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100454) · [pdfio-dict.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582) · [pdfio-dict.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:171 (pdfio: pdfioDictGetType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100454)


<a id="method-capi_a4de7bb3787b64e7"></a>
## `pdfioDictIterateKeys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `cb` | `pdfio_dict_cb_t` | [in] Callback function |
| `cb_data` | `@` | [in] Callback data. |

```c
extern void pdfioDictIterateKeys ( pdfio_dict_t * dict , pdfio_dict_cb_t cb , void * cb_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioDictIterateKeys`](../document.lm2#L100703):**

```lm2
document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
```

**Реализация C:** [pdfio-dict.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-651)

Источник: [pdfio.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:100695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100695) · [pdfio-dict.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-653) · [pdfio-dict.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-654) · [pdfio-dict.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-652)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:172 (pdfio: pdfioDictIterateKeys)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:100695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100695)


<a id="method-capi_de0f585b6029b62d"></a>
## `pdfioDictSetArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `@pdfio_array_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetArray`](../document.lm2#L100573):**

```lm2
document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

Источник: [pdfio.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:100564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100564) · [pdfio-dict.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744) · [pdfio-dict.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-745) · [pdfio-dict.c:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-746)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:173 (pdfio: pdfioDictSetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:100564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100564)


<a id="method-capi_abd578f3f8cadc6d"></a>
## `pdfioDictSetBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `const: @uchar` | [in] Значение. |
| `valuelen` | `size_t` | [in] Длина value. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetBinary`](../document.lm2#L100531):**

```lm2
document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
```

**Реализация C:** [pdfio-dict.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-769)

Источник: [pdfio.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:100520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100520) · [pdfio-dict.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-770) · [pdfio-dict.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-771) · [pdfio-dict.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-772) · [pdfio-dict.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-773)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:174 (pdfio: pdfioDictSetBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:100520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100520)


<a id="method-capi_75c769e441c49f6c"></a>
## `pdfioDictSetBoolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `native_bool` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetBoolean`](../document.lm2#L100559):**

```lm2
document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

Источник: [pdfio.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100550) · [pdfio-dict.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806) · [pdfio-dict.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-807) · [pdfio-dict.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:175 (pdfio: pdfioDictSetBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100550)


<a id="method-capi_e794d9a2ffe9cea6"></a>
## `pdfioDictSetDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `time_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetDate`](../document.lm2#L100690):**

```lm2
document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

Источник: [pdfio.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:100681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100681) · [pdfio-dict.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830) · [pdfio-dict.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-831) · [pdfio-dict.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-832)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:176 (pdfio: pdfioDictSetDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:100681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100681)


<a id="method-capi_dc5e5c51091c2976"></a>
## `pdfioDictSetDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `@pdfio_dict_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetDict`](../document.lm2#L100601):**

```lm2
document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

Источник: [pdfio.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:100592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100592) · [pdfio-dict.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854) · [pdfio-dict.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-855) · [pdfio-dict.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-856)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:177 (pdfio: pdfioDictSetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:100592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100592)


<a id="method-capi_d6c7b222bb8f3fab"></a>
## `pdfioDictSetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `const: @char` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetName`](../document.lm2#L100508):**

```lm2
document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

Источник: [pdfio.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499) · [pdfio-dict.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878) · [pdfio-dict.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-879) · [pdfio-dict.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-880)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:178 (pdfio: pdfioDictSetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499)


<a id="method-capi_33fedf66778837c9"></a>
## `pdfioDictSetNull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetNull`](../document.lm2#L100450):**

```lm2
document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
```

**Реализация C:** [pdfio-dict.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

Источник: [pdfio.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431) · [pdfio-dict.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902) · [pdfio-dict.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-903)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:179 (pdfio: pdfioDictSetNull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431)


<a id="method-capi_a592f32ef6534d33"></a>
## `pdfioDictSetNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `double` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetNumber`](../document.lm2#L100545):**

```lm2
document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

Источник: [pdfio.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:100536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100536) · [pdfio-dict.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924) · [pdfio-dict.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-925) · [pdfio-dict.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-926)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:180 (pdfio: pdfioDictSetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:100536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100536)


<a id="method-capi_cebb6605eb8c13ba"></a>
## `pdfioDictSetObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `@pdfio_obj_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetObj`](../document.lm2#L100615):**

```lm2
document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

Источник: [pdfio.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:100606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100606) · [pdfio-dict.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948) · [pdfio-dict.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-949) · [pdfio-dict.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:181 (pdfio: pdfioDictSetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:100606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100606)


<a id="method-capi_6091de99c0c3604e"></a>
## `pdfioDictSetRect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `@pdfio_rect_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetRect`](../document.lm2#L100662):**

```lm2
document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

Источник: [pdfio.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:100653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100653) · [pdfio-dict.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973) · [pdfio-dict.c:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-974) · [pdfio-dict.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-975)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:182 (pdfio: pdfioDictSetRect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:100653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100653)


<a id="method-capi_0ca0e8a64b666478"></a>
## `pdfioDictSetString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `value` | `const: @char` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetString`](../document.lm2#L100515):**

```lm2
document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
```

**Реализация C:** [pdfio-dict.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

Источник: [pdfio.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499) · [pdfio-dict.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002) · [pdfio-dict.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1003) · [pdfio-dict.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1004)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:183 (pdfio: pdfioDictSetString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499)


<a id="method-capi_7ded590aebc08b0b"></a>
## `pdfioDictSetStringf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const: @char` | [in] Ключ. |
| `format` | `const: @char` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioDictSetStringf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-dict.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1026)

Источник: [pdfio.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169) · [pdfio-dict.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1027) · [pdfio-dict.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1029) · [pdfio-dict.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1028) · [pdfio-dict.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1030)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:184 (pdfio: pdfioDictSetStringf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169)


<a id="method-capi_7079aad292a6be4e"></a>
## `pdfioFileAddOutputIntent`

Ресурсные помощники...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `subtype` | `const: @char` | [in] Подтип intent (стандарт). |
| `condition` | `const: @char` | [in] Имя condition; NULL означает отсутствие condition. |
| `cond_id` | `const: @char` | [in] Identifier, например registration name, либо `NULL`, если его нет. |
| `reg_name` | `const: @char` | [in] Registry URL либо `NULL`, если его нет. |
| `info` | `const: @char` | [in] Описание либо `NULL`, если его нет. |
| `profile` | `@pdfio_obj_t` | [in] Object ICC profile либо `NULL`, если его нет. |

```c
extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileAddOutputIntent`](../document.lm2#L100817):**

```lm2
document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
```

**Реализация C:** [pdfio-content.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1606)

Источник: [pdfio-content.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:100800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100800) · [pdfio-content.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100800) · [pdfio-content.c:1610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1610) · [pdfio-content.c:1609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1609) · [pdfio-content.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1612) · [pdfio-content.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1607) · [pdfio-content.c:1613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1613) · [pdfio-content.c:1611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1611) · [pdfio-content.c:1608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1608)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:133 (pdfio: pdfioFileAddOutputIntent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100800)


<a id="method-capi_8c7d83320cc8b4b1"></a>
## `pdfioFileClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioFileClose ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioFileClose`](../document.lm2#L102175):**

```lm2
document\pdf\pdfio\pdfioFileClose(input_pdf)
```

**Реализация C:** [pdfio-file.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-113)

Источник: [pdfio.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:102170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102170)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:186 (pdfio: pdfioFileClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:102170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102170)


<a id="method-capi_9bd08d6935a5b5fe"></a>
## `pdfioFileCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | [in] Имя файла. |
| `version` | `const: @char` | [in] Номер версии PDF либо `NULL` для версии по умолчанию (2.0). |
| `media_box` | `@pdfio_rect_t` | [in] MediaBox по умолчанию для страниц. |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox для pages. |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileCreate`](../document.lm2#L100083):**

```lm2
document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
```

**Реализация C:** [pdfio-file.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-224)

Источник: [pdfio.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:100068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100068) · [pdfio-file.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-228) · [pdfio-file.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-229) · [pdfio-file.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-230) · [pdfio-file.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-225) · [pdfio-file.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-227) · [pdfio-file.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-226)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:187 (pdfio: pdfioFileCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:100068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100068)


<a id="method-capi_83678cc67e2bdbe3"></a>
## `pdfioFileCreateArrayObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `array` | `@pdfio_array_t` | [in] Array objects. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateArrayObj ( pdfio_file_t * pdf , pdfio_array_t * array ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateArrayObj`](../document.lm2#L100967):**

```lm2
document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
```

**Реализация C:** [pdfio-file.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-273)

Источник: [pdfio.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:100960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100960) · [pdfio-file.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-275) · [pdfio-file.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-274)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:188 (pdfio: pdfioFileCreateArrayObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:100960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100960)


<a id="method-capi_8970ad8773ffa630"></a>
## `pdfioFileCreateFontObjFromBase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `name` | `const: @char` | [in] Имя font. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateFontObjFromBase`](../document.lm2#L100727):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
```

**Реализация C:** [pdfio-content.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1708)

Источник: [pdfio-content.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720) · [pdfio-content.c:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1710) · [pdfio-content.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1709)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:134 (pdfio: pdfioFileCreateFontObjFromBase)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720)


<a id="method-capi_62d9dbc86026d62f"></a>
## `pdfioFileCreateFontObjFromData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `data` | `const: @` | [in] Данные font в memory. |
| `datasize` | `size_t` | [in] Размер font в memory. |
| `unicode` | `native_bool` | [in] Принудительно использовать Unicode. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateFontObjFromData`](../document.lm2#L100914):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
```

**Реализация C:** [pdfio-content.c:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1768)

Источник: [pdfio-content.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100903) · [pdfio-content.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1770) · [pdfio-content.c:1771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1771) · [pdfio-content.c:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1769) · [pdfio-content.c:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1772)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:135 (pdfio: pdfioFileCreateFontObjFromData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100903)


<a id="method-capi_541b7818418f4d20"></a>
## `pdfioFileCreateFontObjFromFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `filename` | `const: @char` | [in] Имя файла. |
| `unicode` | `native_bool` | [in] Принудительно использовать Unicode. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateFontObjFromFile`](../document.lm2#L100844):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
```

**Реализация C:** [pdfio-content.c:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1843)

Источник: [pdfio-content.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100835) · [pdfio-content.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1845) · [pdfio-content.c:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1844) · [pdfio-content.c:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1846)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:136 (pdfio: pdfioFileCreateFontObjFromFile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100835)


<a id="method-capi_9660ffe5004b27a6"></a>
## `pdfioFileCreateICCObjFromData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `data` | `const: @uchar` | [in] Buffer с ICC profile. |
| `datalen` | `size_t` | [in] Длина ICC profile. |
| `num_colors` | `size_t` | [in] Число color components: 1, 3 или 4. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateICCObjFromData`](../document.lm2#L100874):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
```

**Реализация C:** [pdfio-content.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1927)

Источник: [pdfio-content.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100863) · [pdfio-content.c:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1929) · [pdfio-content.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1930) · [pdfio-content.c:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1931) · [pdfio-content.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1928)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:137 (pdfio: pdfioFileCreateICCObjFromData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100863)


<a id="method-capi_732da73ede054eeb"></a>
## `pdfioFileCreateICCObjFromFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `filename` | `const: @char` | [in] Имя файла. |
| `num_colors` | `size_t` | [in] Число color components: 1, 3 или 4. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateICCObjFromFile`](../document.lm2#L100858):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
```

**Реализация C:** [pdfio-content.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1981)

Источник: [pdfio-content.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849) · [pdfio-content.c:1983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1983) · [pdfio-content.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1984) · [pdfio-content.c:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1982)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:138 (pdfio: pdfioFileCreateICCObjFromFile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849)


<a id="method-capi_bcd8ecace4475d34"></a>
## `pdfioFileCreateImageObjFromData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `data` | `const: @uchar` | [in] Pointer на image data. |
| `width` | `size_t` | [in] Ширина image. |
| `height` | `size_t` | [in] Высота image. |
| `num_colors` | `size_t` | [in] Число colors. |
| `color_data` | `@pdfio_array_t` | [in] Colorspace data; NULL выбирает default. |
| `alpha` | `native_bool` | [in] `true`, если data содержит alpha channel. |
| `interpolate` | `native_bool` | [in] Следует ли интерполировать image data. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t width , size_t height , size_t num_colors , pdfio_array_t * color_data , bool alpha , bool interpolate ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateImageObjFromData`](../document.lm2#L100898):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
```

**Реализация C:** [pdfio-content.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2076)

Источник: [pdfio-content.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100879) · [pdfio-content.c:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2083) · [pdfio-content.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2082) · [pdfio-content.c:2078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2078) · [pdfio-content.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2080) · [pdfio-content.c:2084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2084) · [pdfio-content.c:2081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2081) · [pdfio-content.c:2077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2077) · [pdfio-content.c:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2079)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:139 (pdfio: pdfioFileCreateImageObjFromData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100879)


<a id="method-capi_a680ea7c40fe031f"></a>
## `pdfioFileCreateImageObjFromFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `filename` | `const: @char` | [in] Имя файла. |
| `interpolate` | `native_bool` | [in] Следует ли интерполировать image data. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateImageObjFromFile`](../document.lm2#L100831):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
```

**Реализация C:** [pdfio-content.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2141)

Источник: [pdfio-content.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100822) · [pdfio-content.c:2143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2143) · [pdfio-content.c:2144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2144) · [pdfio-content.c:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2142)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:140 (pdfio: pdfioFileCreateImageObjFromFile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100822)


<a id="method-capi_b0a89d4f8e4e2c25"></a>
## `pdfioFileCreateNameObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `name` | `const: @char` | [in] Значение name. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateNameObj`](../document.lm2#L100733):**

```lm2
document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
```

**Реализация C:** [pdfio-file.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-301)

Источник: [pdfio.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720) · [pdfio-file.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-303) · [pdfio-file.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-302)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:189 (pdfio: pdfioFileCreateNameObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720)


<a id="method-capi_537d048bcaa53a6a"></a>
## `pdfioFileCreateNumberObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `number` | `double` | [in] Числовое значение. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateNumberObj ( pdfio_file_t * pdf , double number ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateNumberObj`](../document.lm2#L100926):**

```lm2
document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
```

**Реализация C:** [pdfio-file.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-332)

Источник: [pdfio.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:100919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100919) · [pdfio-file.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-334) · [pdfio-file.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-333)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:190 (pdfio: pdfioFileCreateNumberObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:100919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100919)


<a id="method-capi_2c92acc93ae015b4"></a>
## `pdfioFileCreateObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `dict` | `@pdfio_dict_t` | [in] Dictionary объекта. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateObj ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateObj`](../document.lm2#L100990):**

```lm2
document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
```

**Реализация C:** [pdfio-file.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-355)

Источник: [pdfio.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:100983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100983) · [pdfio-file.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-357) · [pdfio-file.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-356)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:191 (pdfio: pdfioFileCreateObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:100983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100983)


<a id="method-capi_8bccf6e25ad6ec03"></a>
## `pdfioFileCreateOutput`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_cb` | `pdfio_output_cb_t` | [in] Function output callback. |
| `output_ctx` | `@` | [in] Данные для output callback. |
| `version` | `const: @char` | [in] Номер версии PDF либо `NULL` для версии по умолчанию (2.0). |
| `media_box` | `@pdfio_rect_t` | [in] MediaBox по умолчанию для страниц. |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox для pages. |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileCreateOutput`](../document.lm2#L100158):**

```lm2
document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
```

**Реализация C:** [pdfio-file.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-493)

Источник: [pdfio.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:100141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141) · [pdfio-file.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-498) · [pdfio-file.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-499) · [pdfio-file.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-500) · [pdfio-file.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-497) · [pdfio-file.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-494) · [pdfio-file.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-495) · [pdfio-file.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-496)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:192 (pdfio: pdfioFileCreateOutput)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:100141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141)


<a id="method-capi_74341e051cc26654"></a>
## `pdfioFileCreatePage`

TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |

**Тип результата LMX:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_stream_t *`.

**Форма вызова [`pdfioFileCreatePage`](../document.lm2#L101002):**

```lm2
document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
```

**Реализация C:** [pdfio-file.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

Источник: [pdfio.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:100994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100994) · [pdfio.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:100994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100994) · [pdfio-file.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-514) · [pdfio-file.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:194 (pdfio: pdfioFileCreatePage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:100994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100994)

<a id="scenario-more_data_pdfio_metadata"></a>
**Сохранить PDF и прочитать его метаданные**

Создадим одностраничный PDF с заголовком Field notes и явно заданным размером страницы. Пустой поток страницы тоже нужно закрыть перед закрытием документа.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"

PdfioMetadata:
    return: int
    run:
        document\pdf\pdfio\pdfio_rect_t: box
        box\x1 := 0
        box\y1 := 0
        box\x2 := 200
        box\y2 := 100
        @document\pdf\pdfio\pdfio_file_t: file := document\pdf\pdfioFileCreate("notes.pdf", "1.7", @box, @box, 0, 0)
        Standard\assert(file != 0)
        document\pdf\pdfioFileSetTitle(file, "Field notes")
        @document\pdf\pdfio\pdfio_dict_t: page := document\pdf\pdfioDictCreate(file)
        Standard\assert(page != 0)
        @document\pdf\pdfio\pdfio_stream_t: stream := document\pdf\pdfioFileCreatePage(file, page)
        Standard\assert(stream != 0)
        Standard\assert(document\pdf\pdfioStreamClose(stream))
        Standard\assert(document\pdf\pdfioFileClose(file))
        file := document\pdf\pdfioFileOpen("notes.pdf", 0, 0, 0, 0)
        Standard\assert(file != 0)
        Standard\assert(document\pdf\pdfioFileGetNumPages(file) = 1 && Standard\strcmp(document\pdf\pdfioFileGetTitle(file), "Field notes") = 0)
        Standard\assert(document\pdf\pdfioFileClose(file))
        Standard\assert(Standard\remove("notes.pdf") = 0)
        Standard\puts("PDF title: Field notes; pages: 1")
        return: 0
```

После повторного открытия проверим заголовок и число страниц. Строку заголовка использует сам файл, поэтому сравним её до закрытия и удаления PDF.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_abf103b33629f376"></a>
## `pdfioFileCreateStringObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `s` | `const: @char` | [in] String. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateStringObj`](../document.lm2#L100755):**

```lm2
document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
```

**Реализация C:** [pdfio-file.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-592)

Источник: [pdfio.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:100748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100748) · [pdfio-file.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-593) · [pdfio-file.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-594)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:195 (pdfio: pdfioFileCreateStringObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:100748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100748)


<a id="method-capi_dca4b105afdc5e09"></a>
## `pdfioFileCreateTemporary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | [in] Buffer для имени файла. |
| `bufsize` | `size_t` | [in] Размер buffer для имени файла. |
| `version` | `const: @char` | [in] Номер версии PDF либо `NULL` для версии по умолчанию (2.0). |
| `media_box` | `@pdfio_rect_t` | [in] MediaBox по умолчанию для страниц. |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox для pages. |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileCreateTemporary`](../document.lm2#L100180):**

```lm2
document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
```

**Реализация C:** [pdfio-file.c:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-645)

Источник: [pdfio.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:100163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100163) · [pdfio-file.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-646) · [pdfio-file.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-647) · [pdfio-file.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-650) · [pdfio-file.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-651) · [pdfio-file.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-652) · [pdfio-file.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-649) · [pdfio-file.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-648)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:196 (pdfio: pdfioFileCreateTemporary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:100163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100163)


<a id="method-capi_e47e272a28ab7f2e"></a>
## `pdfioFileFindObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `number` | `size_t` | [in] Номер object от 1 до N. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileFindObj ( pdfio_file_t * pdf , size_t number ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileFindObj`](../document.lm2#L101078):**

```lm2
document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
```

**Реализация C:** [pdfio-file.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-770)

Источник: [pdfio.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:101071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101071) · [pdfio-file.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-772) · [pdfio-file.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-771)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:197 (pdfio: pdfioFileFindObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:101071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101071)


<a id="method-capi_a617f56ae03191bc"></a>
## `pdfioFileGetAuthor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetAuthor`](../document.lm2#L102126):**

```lm2
document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
```

**Реализация C:** [pdfio-file.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-843)

Источник: [pdfio.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:198 (pdfio: pdfioFileGetAuthor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_49b3974d4832d03a"></a>
## `pdfioFileGetCatalog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioFileGetCatalog ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioFileGetCatalog`](../document.lm2#L102203):**

```lm2
document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
```

**Реализация C:** [pdfio-file.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-856)

Источник: [pdfio.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:199 (pdfio: pdfioFileGetCatalog)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)


<a id="method-capi_dda0ee773c21930c"></a>
## `pdfioFileGetCreationDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |

**Тип результата LMX:** `time_t`.

```c
extern time_t pdfioFileGetCreationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `time_t`.

**Форма вызова [`pdfioFileGetCreationDate`](../document.lm2#L102226):**

```lm2
document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
```

**Реализация C:** [pdfio-file.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-867)

Источник: [pdfio.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221) · [pdfio-file.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-868)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:200 (pdfio: pdfioFileGetCreationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221)


<a id="method-capi_0baacf83b9eef2e2"></a>
## `pdfioFileGetCreator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetCreator`](../document.lm2#L102131):**

```lm2
document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
```

**Реализация C:** [pdfio-file.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-879)

Источник: [pdfio.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:201 (pdfio: pdfioFileGetCreator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_81edc6144a9d8934"></a>
## `pdfioFileGetID`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioFileGetID ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioFileGetID`](../document.lm2#L102189):**

```lm2
document\pdf\pdfio\pdfioFileGetID(input_pdf)
```

**Реализация C:** [pdfio-file.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-890)

Источник: [pdfio.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:202 (pdfio: pdfioFileGetID)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)


<a id="method-capi_191cf252350cbe23"></a>
## `pdfioFileGetKeywords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetKeywords`](../document.lm2#L102136):**

```lm2
document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
```

**Реализация C:** [pdfio-file.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-901)

Источник: [pdfio.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:203 (pdfio: pdfioFileGetKeywords)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_2a3154217aa0ede6"></a>
## `pdfioFileGetLanguage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetLanguage`](../document.lm2#L102141):**

```lm2
document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
```

**Реализация C:** [pdfio-file.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-919)

Источник: [pdfio.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:204 (pdfio: pdfioFileGetLanguage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_a2625f64189c0220"></a>
## `pdfioFileGetModificationDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |

**Тип результата LMX:** `time_t`.

```c
extern time_t pdfioFileGetModificationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `time_t`.

**Форма вызова [`pdfioFileGetModificationDate`](../document.lm2#L102231):**

```lm2
document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
```

**Реализация C:** [pdfio-file.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-930)

Источник: [pdfio.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221) · [pdfio-file.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-931)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:205 (pdfio: pdfioFileGetModificationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221)


<a id="method-capi_d2d1e65c257cc68b"></a>
## `pdfioFileGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetName`](../document.lm2#L102146):**

```lm2
document\pdf\pdfio\pdfioFileGetName(input_pdf)
```

**Реализация C:** [pdfio-file.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-942)

Источник: [pdfio.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:206 (pdfio: pdfioFileGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_322089d78a78cf0b"></a>
## `pdfioFileGetNumObjs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioFileGetNumObjs ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioFileGetNumObjs`](../document.lm2#L102212):**

```lm2
document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
```

**Реализация C:** [pdfio-file.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-953)

Источник: [pdfio.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207) · [pdfio-file.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-954)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:207 (pdfio: pdfioFileGetNumObjs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207)


<a id="method-capi_0f84f2a6e707f7fe"></a>
## `pdfioFileGetNumPages`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioFileGetNumPages ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioFileGetNumPages`](../document.lm2#L102217):**

```lm2
document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
```

**Реализация C:** [pdfio-file.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-965)

Источник: [pdfio.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:208 (pdfio: pdfioFileGetNumPages)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207)


<a id="method-capi_32042c636a7f8331"></a>
## `pdfioFileGetObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `n` | `size_t` | [in] Index object, начиная с 0. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileGetObj ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileGetObj`](../document.lm2#L101061):**

```lm2
document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
```

**Реализация C:** [pdfio-file.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

Источник: [pdfio.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054) · [pdfio-file.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-977) · [pdfio-file.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:209 (pdfio: pdfioFileGetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054)


<a id="method-capi_2ab1f53e766b754d"></a>
## `pdfioFileGetPage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `n` | `size_t` | [in] Index страницы, начиная с 0. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileGetPage ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileGetPage`](../document.lm2#L101067):**

```lm2
document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
```

**Реализация C:** [pdfio-file.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

Источник: [pdfio.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054) · [pdfio-file.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-992) · [pdfio-file.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:210 (pdfio: pdfioFileGetPage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054)


<a id="method-capi_2cf55b91a7bd2ac7"></a>
## `pdfioFileGetPermissions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `encryption` | `@pdfio_encryption_t` | [out] Использованный type encryption либо `NULL`, чтобы не получать его. |

**Тип результата LMX:** `pdfio_permission_t`.

```c
extern pdfio_permission_t pdfioFileGetPermissions ( pdfio_file_t * pdf , pdfio_encryption_t * encryption ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_permission_t`.

**Форма вызова [`pdfioFileGetPermissions`](../document.lm2#L101014):**

```lm2
document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
```

**Реализация C:** [pdfio-file.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1009)

Источник: [pdfio.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:101007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101007) · [pdfio-file.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1011) · [pdfio-file.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1010)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:211 (pdfio: pdfioFileGetPermissions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:101007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101007)


<a id="method-capi_f7dd830c197fdd13"></a>
## `pdfioFileGetProducer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetProducer`](../document.lm2#L102151):**

```lm2
document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
```

**Реализация C:** [pdfio-file.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1035)

Источник: [pdfio.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:212 (pdfio: pdfioFileGetProducer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_bc819fc664b890e8"></a>
## `pdfioFileGetSubject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetSubject`](../document.lm2#L102156):**

```lm2
document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
```

**Реализация C:** [pdfio-file.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1046)

Источник: [pdfio.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:213 (pdfio: pdfioFileGetSubject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_5a1d4e5bcf60b5e4"></a>
## `pdfioFileGetTitle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetTitle`](../document.lm2#L102161):**

```lm2
document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
```

**Реализация C:** [pdfio-file.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1057)

Источник: [pdfio.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:214 (pdfio: pdfioFileGetTitle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_091a2bb6edade493"></a>
## `pdfioFileGetVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetVersion`](../document.lm2#L102166):**

```lm2
document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
```

**Реализация C:** [pdfio-file.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1068)

Источник: [pdfio.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121) · [pdfio-file.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1069)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:215 (pdfio: pdfioFileGetVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)


<a id="method-capi_1c0b0a11ed43c41b"></a>
## `pdfioFileOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | [in] Имя файла. |
| `password_cb` | `pdfio_password_cb_t` | [in] Password callback либо `NULL`, если его нет. |
| `password_data` | `@` | Контекст приложения, передаваемый обработчику пароля при открытии зашифрованного PDF. † |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileOpen`](../document.lm2#L100101):**

```lm2
document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
```

**Реализация C:** [pdfio-file.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1113)

Источник: [pdfio.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:100088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100088) · [pdfio-file.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1118) · [pdfio-file.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1119) · [pdfio-file.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1114) · [pdfio-file.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1115)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:216 (pdfio: pdfioFileOpen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:100088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100088)


<a id="method-capi_03fd6e027cc3f3d9"></a>
## `pdfioFileSetAuthor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const: @char` | [in] Значение. |

```c
extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetAuthor`](../document.lm2#L100765):**

```lm2
document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

Источник: [pdfio.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262) · [pdfio-file.c:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1263)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:217 (pdfio: pdfioFileSetAuthor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)


<a id="method-capi_b5e47a2de78ce8d2"></a>
## `pdfioFileSetCreationDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `time_t` | [in] Значение. |

```c
extern void pdfioFileSetCreationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetCreationDate`](../document.lm2#L101165):**

```lm2
document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1275)

Источник: [pdfio.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159) · [pdfio-file.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1276) · [pdfio-file.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1277)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:218 (pdfio: pdfioFileSetCreationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159)


<a id="method-capi_f9f77c374fa85ccd"></a>
## `pdfioFileSetCreator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const: @char` | [in] Значение. |

```c
extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetCreator`](../document.lm2#L100771):**

```lm2
document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

Источник: [pdfio.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289) · [pdfio-file.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:219 (pdfio: pdfioFileSetCreator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)


<a id="method-capi_568f9aab629f302c"></a>
## `pdfioFileSetKeywords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const: @char` | [in] Значение. |

```c
extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetKeywords`](../document.lm2#L100777):**

```lm2
document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1302)

Источник: [pdfio.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1303) · [pdfio-file.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1304)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:220 (pdfio: pdfioFileSetKeywords)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)


<a id="method-capi_f3d58a5d9e760e7e"></a>
## `pdfioFileSetLanguage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const: @char` | [in] Значение. |

```c
extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetLanguage`](../document.lm2#L100783):**

```lm2
document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1323)

Источник: [pdfio.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1324) · [pdfio-file.c:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1325)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:221 (pdfio: pdfioFileSetLanguage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)


<a id="method-capi_e19fdbc3fba785f3"></a>
## `pdfioFileSetModificationDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `time_t` | [in] Значение. |

```c
extern void pdfioFileSetModificationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetModificationDate`](../document.lm2#L101171):**

```lm2
document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1336)

Источник: [pdfio.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159) · [pdfio-file.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1337) · [pdfio-file.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1338)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:222 (pdfio: pdfioFileSetModificationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159)


<a id="method-capi_c8fa7890f1fc5060"></a>
## `pdfioFileSetPermissions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `permissions` | `pdfio_permission_t` | [in] Разрешения использования. |
| `encryption` | `pdfio_encryption_t` | [in] Используемый type encryption. |
| `owner_password` | `const: @char` | [in] Owner password, если есть. |
| `user_password` | `const: @char` | [in] User password, если есть. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioFileSetPermissions`](../document.lm2#L100944):**

```lm2
document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
```

**Реализация C:** [pdfio-file.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1358)

Источник: [pdfio.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:100931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100931) · [pdfio-file.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1361) · [pdfio-file.c:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1362) · [pdfio-file.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1359) · [pdfio-file.c:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1360) · [pdfio-file.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1363)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:223 (pdfio: pdfioFileSetPermissions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:100931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100931)


<a id="method-capi_a83dc8964710e454"></a>
## `pdfioFileSetSubject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const: @char` | [in] Значение. |

```c
extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetSubject`](../document.lm2#L100789):**

```lm2
document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1393)

Источник: [pdfio.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1394) · [pdfio-file.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1395)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:224 (pdfio: pdfioFileSetSubject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)


<a id="method-capi_e0d9dd90df18127f"></a>
## `pdfioFileSetTitle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const: @char` | [in] Значение. |

```c
extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetTitle`](../document.lm2#L100795):**

```lm2
document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
```

**Реализация C:** [pdfio-file.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

Источник: [pdfio.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407) · [pdfio-file.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1408)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:225 (pdfio: pdfioFileSetTitle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)


<a id="method-capi_663a1ea8da87e7af"></a>
## `pdfioImageGetBytesPerLine`

Помощники object изображения...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Image object. |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioImageGetBytesPerLine`](../document.lm2#L102302):**

```lm2
document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
```

<a id="worked-capi_663a1ea8da87e7af"></a>
**Пример на LMX · `pdfioImageGetBytesPerLine`**

Сравним результат `pdfioImageGetBytesPerLine` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\pdf\pdfio\pdfioImageGetBytesPerLine(obj)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pdfio-content.c:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2221)

Источник: [pdfio-content.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296) · [pdfio-content.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296) · [pdfio-content.c:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2222)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:143 (pdfio: pdfioImageGetBytesPerLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)


<a id="method-capi_e08c9a4261551b90"></a>
## `pdfioImageGetHeight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Объект изображения PDF с размерами в пикселях и закодированным потоком изображения. † |

**Тип результата LMX:** `double`.

```c
extern double pdfioImageGetHeight ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioImageGetHeight`](../document.lm2#L102260):**

```lm2
document\pdf\pdfio\pdfioImageGetHeight(input_obj)
```

**Реализация C:** [pdfio-content.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2293)

Источник: [pdfio-content.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:144 (pdfio: pdfioImageGetHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)


<a id="method-capi_a8bfb63f2398818a"></a>
## `pdfioImageGetWidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Объект изображения PDF с размерами в пикселях и закодированным потоком изображения. † |

**Тип результата LMX:** `double`.

```c
extern double pdfioImageGetWidth ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioImageGetWidth`](../document.lm2#L102265):**

```lm2
document\pdf\pdfio\pdfioImageGetWidth(input_obj)
```

**Реализация C:** [pdfio-content.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2307)

Источник: [pdfio-content.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:145 (pdfio: pdfioImageGetWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)


<a id="method-capi_34c9ef56968a2b02"></a>
## `pdfioObjClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioObjClose ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioObjClose`](../document.lm2#L102274):**

```lm2
document\pdf\pdfio\pdfioObjClose(input_obj)
```

**Реализация C:** [pdfio-object.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-19)

Источник: [pdfio.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:102269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102269)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:227 (pdfio: pdfioObjClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:102269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102269)


<a id="method-capi_e7def77c0216898d"></a>
## `pdfioObjCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `srcobj` | `@pdfio_obj_t` | [in] Object для копирования. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioObjCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcobj ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioObjCopy`](../document.lm2#L101038):**

```lm2
document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
```

**Реализация C:** [pdfio-object.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

Источник: [pdfio.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:101031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101031) · [pdfio-object.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62) · [pdfio-object.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-63)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:228 (pdfio: pdfioObjCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:101031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101031)


<a id="method-capi_7a06f2cece8653a8"></a>
## `pdfioObjCreateStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Object. |
| `compression` | `pdfio_filter_t` | [in] Применяемый type compression. |

**Тип результата LMX:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioObjCreateStream ( pdfio_obj_t * obj , pdfio_filter_t compression ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_stream_t *`.

**Форма вызова [`pdfioObjCreateStream`](../document.lm2#L101209):**

```lm2
document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
```

**Реализация C:** [pdfio-object.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-158)

Источник: [pdfio.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:101202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101202) · [pdfio-object.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-160) · [pdfio-object.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:229 (pdfio: pdfioObjCreateStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:101202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101202)


<a id="method-capi_b1d8f3725e17f6ff"></a>
## `pdfioObjGetArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioObjGetArray ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioObjGetArray`](../document.lm2#L102283):**

```lm2
document\pdf\pdfio\pdfioObjGetArray(input_obj)
```

**Реализация C:** [pdfio-object.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-252)

Источник: [pdfio.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:102278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102278)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:230 (pdfio: pdfioObjGetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:102278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102278)


<a id="method-capi_58d42c4a492e5772"></a>
## `pdfioObjGetDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioObjGetDict ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioObjGetDict`](../document.lm2#L102292):**

```lm2
document\pdf\pdfio\pdfioObjGetDict(input_obj)
```

**Реализация C:** [pdfio-object.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-272)

Источник: [pdfio.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:102287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102287)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:231 (pdfio: pdfioObjGetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:102287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102287)


<a id="method-capi_0181f98d2d295c21"></a>
## `pdfioObjGetGeneration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `ushort`.

```c
extern unsigned short pdfioObjGetGeneration ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `unsigned short`.

**Форма вызова [`pdfioObjGetGeneration`](../document.lm2#L102321):**

```lm2
document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
```

**Реализация C:** [pdfio-object.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-303)

Источник: [pdfio.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:102316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102316)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:232 (pdfio: pdfioObjGetGeneration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:102316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102316)


<a id="method-capi_b90ea813a21b7f01"></a>
## `pdfioObjGetLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioObjGetLength ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioObjGetLength`](../document.lm2#L102307):**

```lm2
document\pdf\pdfio\pdfioObjGetLength(input_obj)
```

<a id="worked-capi_b90ea813a21b7f01"></a>
**Пример на LMX · `pdfioObjGetLength`**

Сравним результат `pdfioObjGetLength` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\pdf\pdfio\pdfioObjGetLength(obj)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pdfio-object.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-314)

Источник: [pdfio.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:233 (pdfio: pdfioObjGetLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)


<a id="method-capi_53ab49c41b1c5ba9"></a>
## `pdfioObjGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioObjGetName`](../document.lm2#L102241):**

```lm2
document\pdf\pdfio\pdfioObjGetName(input_obj)
```

**Реализация C:** [pdfio-object.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-359)

Источник: [pdfio.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:234 (pdfio: pdfioObjGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)


<a id="method-capi_6656f1208ec031d1"></a>
## `pdfioObjGetNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioObjGetNumber ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioObjGetNumber`](../document.lm2#L102312):**

```lm2
document\pdf\pdfio\pdfioObjGetNumber(input_obj)
```

**Реализация C:** [pdfio-object.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-379)

Источник: [pdfio.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:235 (pdfio: pdfioObjGetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)


<a id="method-capi_347c30898d7522d0"></a>
## `pdfioObjGetSubtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioObjGetSubtype`](../document.lm2#L102246):**

```lm2
document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
```

**Реализация C:** [pdfio-object.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-403)

Источник: [pdfio.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:236 (pdfio: pdfioObjGetSubtype)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)


<a id="method-capi_407e8f1f96cca2c1"></a>
## `pdfioObjGetType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioObjGetType`](../document.lm2#L102251):**

```lm2
document\pdf\pdfio\pdfioObjGetType(input_obj)
```

**Реализация C:** [pdfio-object.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-433)

Источник: [pdfio.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:237 (pdfio: pdfioObjGetType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)


<a id="method-capi_c66df76a41024d38"></a>
## `pdfioObjOpenStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Object. |
| `decode` | `native_bool` | [in] Нужно ли decode/decompress данные. |

**Тип результата LMX:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioObjOpenStream ( pdfio_obj_t * obj , bool decode ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_stream_t *`.

**Форма вызова [`pdfioObjOpenStream`](../document.lm2#L101197):**

```lm2
document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
```

**Реализация C:** [pdfio-object.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

Источник: [pdfio.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:101190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101190) · [pdfio-object.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-563) · [pdfio-object.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:238 (pdfio: pdfioObjOpenStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:101190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101190)


<a id="method-capi_3083fee127addc05"></a>
## `pdfioPageCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `srcpage` | `@pdfio_obj_t` | [in] Исходная страница. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcpage ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageCopy`](../document.lm2#L101049):**

```lm2
document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
```

**Реализация C:** [pdfio-page.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

Источник: [pdfio.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:101042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101042) · [pdfio-page.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25) · [pdfio-page.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-26)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:240 (pdfio: pdfioPageCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:101042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101042)


<a id="method-capi_0636184d04090281"></a>
## `pdfioPageDictAddColorSpace`

Помощники по словарям страниц...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |
| `name` | `const: @char` | [in] Имя color space. |
| `data` | `@pdfio_array_t` | [in] Color space array. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageDictAddColorSpace`](../document.lm2#L100587):**

```lm2
document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
```

**Реализация C:** [pdfio-content.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2333)

Источник: [pdfio-content.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100577) · [pdfio-content.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100577) · [pdfio-content.c:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2336) · [pdfio-content.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2334) · [pdfio-content.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:148 (pdfio: pdfioPageDictAddColorSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100577)


<a id="method-capi_594e29f8a624b1d9"></a>
## `pdfioPageDictAddFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |
| `name` | `const: @char` | [in] Имя font; не должно содержать пробелы. |
| `obj` | `@pdfio_obj_t` | [in] Font object. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageDictAddFont`](../document.lm2#L100628):**

```lm2
document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
```

**Реализация C:** [pdfio-content.c:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2379)

Источник: [pdfio-content.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619) · [pdfio-content.c:2380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2380) · [pdfio-content.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2381) · [pdfio-content.c:2382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2382)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:149 (pdfio: pdfioPageDictAddFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619)


<a id="method-capi_a7de139d690938e1"></a>
## `pdfioPageDictAddImage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |
| `name` | `const: @char` | [in] Имя image. |
| `obj` | `@pdfio_obj_t` | [in] Image object. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageDictAddImage`](../document.lm2#L100635):**

```lm2
document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
```

**Реализация C:** [pdfio-content.c:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2422)

Источник: [pdfio-content.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619) · [pdfio-content.c:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2423) · [pdfio-content.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2424) · [pdfio-content.c:2425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2425)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:150 (pdfio: pdfioPageDictAddImage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619)


<a id="method-capi_1e072020267469b5"></a>
## `pdfioPageGetNumStreams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `page` | `@pdfio_obj_t` | [in] Object страницы. |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioPageGetNumStreams ( pdfio_obj_t * page ) _PDFIO_PUBLIC
```

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioPageGetNumStreams`](../document.lm2#L102330):**

```lm2
document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
```

**Реализация C:** [pdfio-page.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-141)

Источник: [pdfio.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:102325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102325) · [pdfio-page.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-142)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:241 (pdfio: pdfioPageGetNumStreams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:102325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102325)


<a id="method-capi_efb75499db865525"></a>
## `pdfioPageOpenStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `page` | `@pdfio_obj_t` | [in] Object страницы. |
| `n` | `size_t` | [in] Index stream, начиная с 0. |
| `decode` | `native_bool` | [in] `true` для decode/decompress stream. |

**Тип результата LMX:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioPageOpenStream ( pdfio_obj_t * page , size_t n , bool decode ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_stream_t *`.

**Форма вызова [`pdfioPageOpenStream`](../document.lm2#L101223):**

```lm2
document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
```

**Реализация C:** [pdfio-page.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-162)

Источник: [pdfio.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:101214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101214) · [pdfio-page.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-165) · [pdfio-page.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-164) · [pdfio-page.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-163)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:242 (pdfio: pdfioPageOpenStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:101214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101214)


<a id="method-capi_b25329a67df41f71"></a>
## `pdfioStreamClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | Открытый поток объекта PDF для завершения чтения либо записи и освобождения ресурсов. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamClose`](../document.lm2#L102390):**

```lm2
document\pdf\pdfio\pdfioStreamClose(input_st)
```

<a id="worked-capi_b25329a67df41f71"></a>
**Пример на LMX · `pdfioStreamClose`**

Сохраним ответ `pdfioStreamClose` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\pdf\pdfio\pdfioStreamClose(st)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [pdfio-stream.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-28)

Источник: [pdfio.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:244 (pdfio: pdfioStreamClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)


<a id="method-capi_73b1d76620870f54"></a>
## `pdfioStreamConsume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `bytes` | `size_t` | [in] Число bytes для потребления. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamConsume ( pdfio_stream_t * st , size_t bytes ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamConsume`](../document.lm2#L101842):**

```lm2
document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
```

**Реализация C:** [pdfio-stream.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

Источник: [pdfio.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:101835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101835) · [pdfio-stream.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-348) · [pdfio-stream.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:245 (pdfio: pdfioStreamConsume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:101835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101835)


<a id="method-capi_a2721e1c2d10c5d6"></a>
## `pdfioStreamGetToken`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `buffer` | `@char` | [in] Buffer для string. |
| `bufsize` | `size_t` | [in] Размер string buffer. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamGetToken ( pdfio_stream_t * st , char * buffer , size_t bufsize ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamGetToken`](../document.lm2#L101830):**

```lm2
document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
```

**Реализация C:** [pdfio-stream.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-395)

Источник: [pdfio.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:101821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101821) · [pdfio-stream.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-397) · [pdfio-stream.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-398) · [pdfio-stream.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:246 (pdfio: pdfioStreamGetToken)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:101821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101821)


<a id="method-capi_f1b50d6a0e77034a"></a>
## `pdfioStreamPeek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `buffer` | `@` | [in] Buffer. |
| `bytes` | `size_t` | [in] Размер buffer. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ssize_t pdfioStreamPeek ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`pdfioStreamPeek`](../document.lm2#L101809):**

```lm2
document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
```

**Реализация C:** [pdfio-stream.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

Источник: [pdfio.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800) · [pdfio-stream.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-662) · [pdfio-stream.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-663) · [pdfio-stream.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:247 (pdfio: pdfioStreamPeek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800)


<a id="method-capi_fe9c9099165e144e"></a>
## `pdfioStreamPrintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `format` | `const: @char` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioStreamPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-stream.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-712)

Источник: [pdfio.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242) · [pdfio-stream.c:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-714) · [pdfio-stream.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-713) · [pdfio-stream.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-715)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:248 (pdfio: pdfioStreamPrintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242)


<a id="method-capi_9577cb75de8d6e2a"></a>
## `pdfioStreamPutChar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `ch` | `int` | [in] Character. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamPutChar ( pdfio_stream_t * st , int ch ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamPutChar`](../document.lm2#L101685):**

```lm2
document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
```

**Реализация C:** [pdfio-stream.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

Источник: [pdfio.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:101678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101678) · [pdfio-stream.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-741) · [pdfio-stream.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:249 (pdfio: pdfioStreamPutChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:101678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101678)


<a id="method-capi_be635a34b8fe5100"></a>
## `pdfioStreamPuts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `s` | `const: @char` | [in] Literal string. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamPuts`](../document.lm2#L101252):**

```lm2
document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
```

**Реализация C:** [pdfio-stream.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

Источник: [pdfio.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:101245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101245) · [pdfio-stream.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-761) · [pdfio-stream.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:250 (pdfio: pdfioStreamPuts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:101245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101245)


<a id="method-capi_37f9b05a7022d43a"></a>
## `pdfioStreamRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `buffer` | `@` | [in] Buffer. |
| `bytes` | `size_t` | [in] Число байтов для чтения. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ssize_t pdfioStreamRead ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`pdfioStreamRead`](../document.lm2#L101816):**

```lm2
document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
```

**Реализация C:** [pdfio-stream.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-780)

Источник: [pdfio.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800) · [pdfio-stream.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-782) · [pdfio-stream.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-783) · [pdfio-stream.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-781)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:251 (pdfio: pdfioStreamRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800)


<a id="method-capi_b62dbe94266a35d7"></a>
## `pdfioStreamWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `buffer` | `const: @` | [in] Данные для записи. |
| `bytes` | `size_t` | [in] Число bytes для записи. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamWrite`](../document.lm2#L101315):**

```lm2
document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
```

**Реализация C:** [pdfio-stream.c:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-846)

Источник: [pdfio.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:101306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101306) · [pdfio-stream.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-848) · [pdfio-stream.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-849) · [pdfio-stream.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-847)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:252 (pdfio: pdfioStreamWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:101306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101306)


<a id="method-capi_8f39231666704616"></a>
## `pdfioStringCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `s` | `const: @char` | [in] Nul-terminated string. |

**Тип результата LMX:** `@char`.

```c
extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `char *`.

**Форма вызова [`pdfioStringCreate`](../document.lm2#L100744):**

```lm2
document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
```

**Реализация C:** [pdfio-string.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-717)

Источник: [pdfio.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:100737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100737) · [pdfio-string.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-718) · [pdfio-string.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-719)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:254 (pdfio: pdfioStringCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:100737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100737)


<a id="method-capi_c9bc6f4ed40c468d"></a>
## `pdfioStringCreatef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `format` | `const: @char` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `char *`.

**Форма вызова `pdfioStringCreatef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-string.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-793)

Источник: [pdfio.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248) · [pdfio-string.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-795) · [pdfio-string.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-794) · [pdfio-string.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-796)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:255 (pdfio: pdfioStringCreatef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248)


<a id="method-capi_7cc0b7c7aa248637"></a>
## `ttfCreate`

function...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | [in] Имя файла. |
| `idx` | `size_t` | [in] Номер создаваемого font в collection, начиная с 0. |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback либо `NULL` для записи в stderr. |
| `err_data` | `@` | [in] Данные для error callback. |

**Тип результата LMX:** `@ttf_t`.

```c
extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Нативный результат:** `ttf_t *`.

**Форма вызова [`ttfCreate`](../document.lm2#L100118):**

```lm2
document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
```

**Реализация C:** [ttf.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342)

Источник: [ttf.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:100106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106) · [ttf.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:100106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106) · [ttf.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-344) · [ttf.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-345) · [ttf.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342) · [ttf.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-343)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:83 (pdfio: ttfCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:100106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106)


<a id="method-capi_ca483cd1b5c50341"></a>
## `ttfCreateData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | [in] Buffer. |
| `data_size` | `size_t` | [in] Размер buffer в bytes. |
| `idx` | `size_t` | [in] Номер создаваемого font в collection, начиная с 0. |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback либо `NULL` для записи в stderr. |
| `err_data` | `@` | [in] Данные для error callback. |

**Тип результата LMX:** `@ttf_t`.

```c
extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Нативный результат:** `ttf_t *`.

**Форма вызова [`ttfCreateData`](../document.lm2#L100136):**

```lm2
document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
```

**Реализация C:** [ttf.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

Источник: [ttf.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:100123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100123) · [ttf.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390) · [ttf.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-391) · [ttf.c:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-393) · [ttf.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-394) · [ttf.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:84 (pdfio: ttfCreateData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:100123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100123)


<a id="method-capi_ebe7fc22008a296f"></a>
## `ttfDelete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

```c
extern void ttfDelete ( ttf_t * font )
```

**Нативный результат:** `void`.

**Форма вызова [`ttfDelete`](../document.lm2#L102511):**

```lm2
document\pdf\pdfio\ttfDelete(input_font)
```

**Реализация C:** [ttf.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-415)

Источник: [ttf.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:102507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102507)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:85 (pdfio: ttfDelete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:102507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102507)


<a id="method-capi_507901e4d377d1b0"></a>
## `ttfGetAscent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `int`.

```c
extern int ttfGetAscent ( ttf_t * font )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetAscent`](../document.lm2#L102433):**

```lm2
document\pdf\pdfio\ttfGetAscent(input_font)
```

**Реализация C:** [ttf.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-452)

Источник: [ttf.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:86 (pdfio: ttfGetAscent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)


<a id="method-capi_3a08f36611769fa8"></a>
## `ttfGetBounds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |
| `bounds` | `@ttf_rect_t` | [in] Buffer для bounds. |

**Тип результата LMX:** `@ttf_rect_t`.

```c
extern ttf_rect_t * ttfGetBounds ( ttf_t * font , ttf_rect_t * bounds )
```

**Нативный результат:** `ttf_rect_t *`.

**Форма вызова [`ttfGetBounds`](../document.lm2#L101894):**

```lm2
document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
```

**Реализация C:** [ttf.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

Источник: [ttf.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101887) · [ttf.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-468) · [ttf.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:87 (pdfio: ttfGetBounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101887)


<a id="method-capi_76b2cc8cc8b4439f"></a>
## `ttfGetCMap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |
| `num_cmap` | `@size_t` | [out] Число entries в table. |

**Тип результата LMX:** `const: @int`.

```c
extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )
```

**Нативный результат:** `const int *`.

**Форма вызова [`ttfGetCMap`](../document.lm2#L101882):**

```lm2
document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
```

**Реализация C:** [ttf.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

Источник: [ttf.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101875) · [ttf.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504) · [ttf.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:88 (pdfio: ttfGetCMap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101875)


<a id="method-capi_758866442027eea6"></a>
## `ttfGetCapHeight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `int`.

```c
extern int ttfGetCapHeight ( ttf_t * font )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetCapHeight`](../document.lm2#L102438):**

```lm2
document\pdf\pdfio\ttfGetCapHeight(input_font)
```

**Реализация C:** [ttf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-493)

Источник: [ttf.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:89 (pdfio: ttfGetCapHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)


<a id="method-capi_913a7cbf7661a70c"></a>
## `ttfGetCopyright`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * ttfGetCopyright ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetCopyright`](../document.lm2#L102400):**

```lm2
document\pdf\pdfio\ttfGetCopyright(input_font)
```

**Реализация C:** [ttf.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-526)

Источник: [ttf.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:90 (pdfio: ttfGetCopyright)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)


<a id="method-capi_ea56518d38e0bb4c"></a>
## `ttfGetDescent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `int`.

```c
extern int ttfGetDescent ( ttf_t * font )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetDescent`](../document.lm2#L102443):**

```lm2
document\pdf\pdfio\ttfGetDescent(input_font)
```

**Реализация C:** [ttf.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-537)

Источник: [ttf.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:91 (pdfio: ttfGetDescent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)


<a id="method-capi_486997861e5fab56"></a>
## `ttfGetExtents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |
| `size` | `float` | [in] Размер font. |
| `s` | `const: @char` | [in] String. |
| `extents` | `@ttf_rect_t` | [out] Границы string. |

**Тип результата LMX:** `@ttf_rect_t`.

```c
extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )
```

**Нативный результат:** `ttf_rect_t *`.

**Форма вызова [`ttfGetExtents`](../document.lm2#L101858):**

```lm2
document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
```

**Реализация C:** [ttf.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-554)

Источник: [ttf.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101847) · [ttf.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-558) · [ttf.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-555) · [ttf.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-557) · [ttf.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-556)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:92 (pdfio: ttfGetExtents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101847)


<a id="method-capi_757474180b249c6d"></a>
## `ttfGetFamily`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * ttfGetFamily ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetFamily`](../document.lm2#L102405):**

```lm2
document\pdf\pdfio\ttfGetFamily(input_font)
```

**Реализация C:** [ttf.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-650)

Источник: [ttf.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:93 (pdfio: ttfGetFamily)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)


<a id="method-capi_67c414ed3a794da3"></a>
## `ttfGetItalicAngle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `float`.

```c
extern float ttfGetItalicAngle ( ttf_t * font )
```

**Нативный результат:** `float`.

**Форма вызова [`ttfGetItalicAngle`](../document.lm2#L102424):**

```lm2
document\pdf\pdfio\ttfGetItalicAngle(input_font)
```

**Реализация C:** [ttf.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-661)

Источник: [ttf.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:102419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102419)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:94 (pdfio: ttfGetItalicAngle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:102419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102419)


<a id="method-capi_c1df1181096df88e"></a>
## `ttfGetMaxChar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `int`.

```c
extern int ttfGetMaxChar ( ttf_t * font )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetMaxChar`](../document.lm2#L102448):**

```lm2
document\pdf\pdfio\ttfGetMaxChar(input_font)
```

**Реализация C:** [ttf.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-672)

Источник: [ttf.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:95 (pdfio: ttfGetMaxChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)


<a id="method-capi_80748c972ef52cd0"></a>
## `ttfGetMinChar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `int`.

```c
extern int ttfGetMinChar ( ttf_t * font )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetMinChar`](../document.lm2#L102453):**

```lm2
document\pdf\pdfio\ttfGetMinChar(input_font)
```

**Реализация C:** [ttf.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-683)

Источник: [ttf.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:96 (pdfio: ttfGetMinChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)


<a id="method-capi_2dc6f4ffcce21db2"></a>
## `ttfGetNumFonts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t ttfGetNumFonts ( ttf_t * font )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ttfGetNumFonts`](../document.lm2#L102476):**

```lm2
document\pdf\pdfio\ttfGetNumFonts(input_font)
```

<a id="worked-capi_2dc6f4ffcce21db2"></a>
**Пример на LMX · `ttfGetNumFonts`**

Сравним результат `ttfGetNumFonts` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\pdf\pdfio\ttfGetNumFonts(font)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [ttf.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-694)

Источник: [ttf.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:102471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102471)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:97 (pdfio: ttfGetNumFonts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:102471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102471)


<a id="method-capi_0fc0d18ddc682644"></a>
## `ttfGetPostScriptName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |

**Тип результата LMX:** `const: @char`.

```c
extern const char * ttfGetPostScriptName ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetPostScriptName`](../document.lm2#L102410):**

```lm2
document\pdf\pdfio\ttfGetPostScriptName(input_font)
```

**Реализация C:** [ttf.c:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-705)

Источник: [ttf.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395) · [ttf.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:98 (pdfio: ttfGetPostScriptName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)


<a id="method-capi_5e93d65b5c61f2d6"></a>
## `ttfGetStretch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `ttf_stretch_t`.

```c
extern ttf_stretch_t ttfGetStretch ( ttf_t * font )
```

**Нативный результат:** `ttf_stretch_t`.

**Форма вызова [`ttfGetStretch`](../document.lm2#L102485):**

```lm2
document\pdf\pdfio\ttfGetStretch(input_font)
```

**Реализация C:** [ttf.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-717)

Источник: [ttf.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:102480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:99 (pdfio: ttfGetStretch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:102480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102480)


<a id="method-capi_59d3d98e69266d4c"></a>
## `ttfGetStyle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `ttf_style_t`.

```c
extern ttf_style_t ttfGetStyle ( ttf_t * font )
```

**Нативный результат:** `ttf_style_t`.

**Форма вызова [`ttfGetStyle`](../document.lm2#L102494):**

```lm2
document\pdf\pdfio\ttfGetStyle(input_font)
```

**Реализация C:** [ttf.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-728)

Источник: [ttf.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:102489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102489)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:100 (pdfio: ttfGetStyle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:102489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102489)


<a id="method-capi_fe09e61d9d12d481"></a>
## `ttfGetVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * ttfGetVersion ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetVersion`](../document.lm2#L102415):**

```lm2
document\pdf\pdfio\ttfGetVersion(input_font)
```

<a id="worked-capi_fe09e61d9d12d481"></a>
**Пример на LMX · `ttfGetVersion`**

Сохраним адрес, возвращённый `ttfGetVersion`, и проверим его перед обращением к данным.

```lm2
const: @char: address := document\pdf\pdfio\ttfGetVersion(font)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [ttf.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-739)

Источник: [ttf.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:101 (pdfio: ttfGetVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)


<a id="method-capi_58213007a1871420"></a>
## `ttfGetWeight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `ttf_weight_t`.

```c
extern ttf_weight_t ttfGetWeight ( ttf_t * font )
```

**Нативный результат:** `ttf_weight_t`.

**Форма вызова [`ttfGetWeight`](../document.lm2#L102503):**

```lm2
document\pdf\pdfio\ttfGetWeight(input_font)
```

**Реализация C:** [ttf.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-750)

Источник: [ttf.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:102498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102498)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:103 (pdfio: ttfGetWeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:102498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102498)


<a id="method-capi_50a773a03e338300"></a>
## `ttfGetWidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |
| `ch` | `int` | [in] Unicode character. |

**Тип результата LMX:** `int`.

```c
extern int ttfGetWidth ( ttf_t * font , int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetWidth`](../document.lm2#L101870):**

```lm2
document\pdf\pdfio\ttfGetWidth(input_font input_ch)
```

**Реализация C:** [ttf.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

Источник: [ttf.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101863) · [ttf.c:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-762) · [ttf.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:102 (pdfio: ttfGetWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101863)


<a id="method-capi_46f241ec40a24c41"></a>
## `ttfGetXHeight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `int`.

```c
extern int ttfGetXHeight ( ttf_t * font )
```

**Нативный результат:** `int`.

**Форма вызова [`ttfGetXHeight`](../document.lm2#L102458):**

```lm2
document\pdf\pdfio\ttfGetXHeight(input_font)
```

**Реализация C:** [ttf.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-785)

Источник: [ttf.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:104 (pdfio: ttfGetXHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)


<a id="method-capi_977f09f213b685a7"></a>
## `ttfIsFixedPitch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool ttfIsFixedPitch ( ttf_t * font )
```

**Нативный результат:** `bool`.

**Форма вызова [`ttfIsFixedPitch`](../document.lm2#L102467):**

```lm2
document\pdf\pdfio\ttfIsFixedPitch(input_font)
```

**Реализация C:** [ttf.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-796)

Источник: [ttf.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:102462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102462)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:105 (pdfio: ttfIsFixedPitch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:102462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102462)
