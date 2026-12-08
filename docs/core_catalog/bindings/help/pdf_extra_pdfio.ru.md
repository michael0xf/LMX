# pdf_extra:pdfio — справка по методам

Закреплённая версия исходников: `1.6.6`. Лицензия: Apache-2.0 с необязательными исключениями; уведомления для встроенных MD5 (в стиле Zlib) и SHA-256 (BSD-3-Clause); данные ICC под CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_1b3155b96ef3418e"></a>
## `pdfioArrayAppendArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `@pdfio_array_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC
```

function...

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendArray`](../document.lm2#L102126):**

```lm2
document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-25)

Источник: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132) · [pdfio-array.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L26) · [pdfio-array.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L27)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)


<a id="method-capi_a3a65ca1df58d5a9"></a>
## `pdfioArrayAppendBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `const_uchar_ptr` | [in] Значение. |
| `valuelen` | `size_t` | [in] Длина value. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendBinary`](../document.lm2#L100232):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-49)

Источник: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133) · [pdfio-array.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L50) · [pdfio-array.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L51) · [pdfio-array.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)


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

**Форма вызова [`pdfioArrayAppendBoolean`](../document.lm2#L100256):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-87)

Источник: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134) · [pdfio-array.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L88) · [pdfio-array.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)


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

**Форма вызова [`pdfioArrayAppendDate`](../document.lm2#L100407):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-111)

Источник: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135) · [pdfio-array.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L112) · [pdfio-array.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)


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

**Форма вызова [`pdfioArrayAppendDict`](../document.lm2#L100268):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-135)

Источник: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136) · [pdfio-array.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L136) · [pdfio-array.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)


<a id="method-capi_13175d3256cdc4bb"></a>
## `pdfioArrayAppendName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `const_char_ptr` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendName`](../document.lm2#L100212):**

```lm2
document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-159)

Источник: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137) · [pdfio-array.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L160) · [pdfio-array.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)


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

**Форма вызова [`pdfioArrayAppendNumber`](../document.lm2#L100244):**

```lm2
document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-183)

Источник: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138) · [pdfio-array.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L184) · [pdfio-array.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L185)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)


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

**Форма вызова [`pdfioArrayAppendObj`](../document.lm2#L100280):**

```lm2
document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-207)

Источник: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139) · [pdfio-array.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L208) · [pdfio-array.c:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)


<a id="method-capi_d88155222432ef01"></a>
## `pdfioArrayAppendString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `value` | `const_char_ptr` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioArrayAppendString`](../document.lm2#L100218):**

```lm2
document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-232)

Источник: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140) · [pdfio-array.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L233) · [pdfio-array.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)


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

**Форма вызова [`pdfioArrayCopy`](../document.lm2#L100976):**

```lm2
document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

Источник: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141) · [pdfio-array.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L257) · [pdfio-array.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)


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

**Форма вызова [`pdfioArrayCreate`](../document.lm2#L102204):**

```lm2
document\pdf\pdfio\pdfioArrayCreate(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-301)

Источник: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)


<a id="method-capi_6a19a7e1fd01e939"></a>
## `pdfioArrayCreateColorFromICCObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `icc_object` | `@pdfio_obj_t` | [in] Object ICC profile. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC
```

function...

function цветового array...

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromICCObj`](../document.lm2#L101047):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-200)

Источник: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65) · [pdfio-content.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L202) · [pdfio-content.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromICCObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)


<a id="method-capi_0cc06e5fcf141931"></a>
## `pdfioArrayCreateColorFromMatrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `num_colors` | `size_t` | [in] Число colors: 1 или 3. |
| `gamma` | `double` | [in] Значение gamma. |
| `matrix` | `const_double_array_3_by_3_parameter` | [in] XYZ transform. |
| `white_point` | `const_double_array_3_parameter` | [in] White point. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromMatrix`](../document.lm2#L101130):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-227)

Источник: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66) · [pdfio-content.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L230) · [pdfio-content.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L231) · [pdfio-content.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L229) · [pdfio-content.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L228) · [pdfio-content.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)


<a id="method-capi_d8c292ef14facb46"></a>
## `pdfioArrayCreateColorFromPalette`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `num_colors` | `size_t` | [in] Число colors. |
| `colors` | `const_uchar_ptr` | [in] RGB values цветов. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioArrayCreateColorFromPalette`](../document.lm2#L101112):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-313)

Источник: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67) · [pdfio-content.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L316) · [pdfio-content.c:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L315) · [pdfio-content.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromPalette](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)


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

**Форма вызова [`pdfioArrayCreateColorFromPrimaries`](../document.lm2#L101160):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-343)

Источник: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68) · [pdfio-content.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L353) · [pdfio-content.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L354) · [pdfio-content.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L346) · [pdfio-content.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L351) · [pdfio-content.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L352) · [pdfio-content.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L345) · [pdfio-content.c:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L344) · [pdfio-content.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L349) · [pdfio-content.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L350) · [pdfio-content.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L347) · [pdfio-content.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L348)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromPrimaries](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)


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

**Форма вызова [`pdfioArrayCreateColorFromStandard`](../document.lm2#L101174):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-419)

Источник: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69) · [pdfio-content.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L422) · [pdfio-content.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L421) · [pdfio-content.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L420)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromStandard](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)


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

**Форма вызова [`pdfioArrayGetArray`](../document.lm2#L100292):**

```lm2
document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

Источник: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143) · [pdfio-array.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L406) · [pdfio-array.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L407)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)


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

**Форма вызова [`pdfioArrayGetBinary`](../document.lm2#L100395):**

```lm2
document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-421)

Источник: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144) · [pdfio-array.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L422) · [pdfio-array.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L424) · [pdfio-array.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L423)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)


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

**Форма вызова [`pdfioArrayGetBoolean`](../document.lm2#L100331):**

```lm2
document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

Источник: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145) · [pdfio-array.c:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L455) · [pdfio-array.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L456)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)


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

**Форма вызова [`pdfioArrayGetDate`](../document.lm2#L100381):**

```lm2
document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

Источник: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146) · [pdfio-array.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L470) · [pdfio-array.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L471)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)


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

**Форма вызова [`pdfioArrayGetDict`](../document.lm2#L100359):**

```lm2
document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

Источник: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147) · [pdfio-array.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L485) · [pdfio-array.c:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)


<a id="method-capi_b42190da4c35685d"></a>
## `pdfioArrayGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioArrayGetName`](../document.lm2#L100303):**

```lm2
document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

Источник: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148) · [pdfio-array.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L500) · [pdfio-array.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)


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

**Форма вызова [`pdfioArrayGetNumber`](../document.lm2#L100320):**

```lm2
document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

Источник: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149) · [pdfio-array.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L515) · [pdfio-array.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)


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

**Форма вызова [`pdfioArrayGetObj`](../document.lm2#L100370):**

```lm2
document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

Источник: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150) · [pdfio-array.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L530) · [pdfio-array.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L531)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)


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

**Форма вызова [`pdfioArrayGetSize`](../document.lm2#L102114):**

```lm2
document\pdf\pdfio\pdfioArrayGetSize(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-545)

Источник: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetSize](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)


<a id="method-capi_ad8f8df992374a2f"></a>
## `pdfioArrayGetString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array. |
| `n` | `size_t` | [in] Index. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioArrayGetString`](../document.lm2#L100309):**

```lm2
document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

Источник: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152) · [pdfio-array.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L580) · [pdfio-array.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L581)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)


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

**Форма вызова [`pdfioArrayGetType`](../document.lm2#L100348):**

```lm2
document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

Источник: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153) · [pdfio-array.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L595) · [pdfio-array.c:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L596)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)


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

**Форма вызова [`pdfioArrayRemove`](../document.lm2#L100337):**

```lm2
document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-array.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

Источник: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154) · [pdfio-array.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L675) · [pdfio-array.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L676)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayRemove](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)


<a id="method-capi_fe05d65dab9bdebe"></a>
## `pdfioContentBeginMarked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `tag` | `const_char_ptr` | [in] Имя tag для marked content. |
| `dict` | `@pdfio_dict_t` | [in] Dictionary parameters либо `NULL`, если их нет. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

PDF function рисования контента...

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentBeginMarked`](../document.lm2#L101321):**

```lm2
document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-484)

Источник: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72) · [pdfio-content.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L487) · [pdfio-content.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L485) · [pdfio-content.c:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentBeginMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)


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

**Форма вызова [`pdfioContentClip`](../document.lm2#L101717):**

```lm2
document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-529)

Источник: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73) · [pdfio-content.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L531) · [pdfio-content.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L530)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentClip](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)


<a id="method-capi_f804db2d77f5232a"></a>
## `pdfioContentDrawImage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const_char_ptr` | [in] Имя image. |
| `x` | `double` | [in] X offset image. |
| `y` | `double` | [in] Y offset image. |
| `w` | `double` | [in] Ширина image. |
| `h` | `double` | [in] Высота image. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentDrawImage`](../document.lm2#L101306):**

```lm2
document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-545)

Источник: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74) · [pdfio-content.c:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L551) · [pdfio-content.c:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L547) · [pdfio-content.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L546) · [pdfio-content.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L550) · [pdfio-content.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L548) · [pdfio-content.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentDrawImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)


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

**Форма вызова [`pdfioContentEndMarked`](../document.lm2#L102360):**

```lm2
document\pdf\pdfio\pdfioContentEndMarked(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-567)

Источник: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75) · [pdfio-content.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L568)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentEndMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)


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

**Форма вызова [`pdfioContentFill`](../document.lm2#L101723):**

```lm2
document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-579)

Источник: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76) · [pdfio-content.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L581) · [pdfio-content.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L580)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentFill](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)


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

**Форма вызова [`pdfioContentFillAndStroke`](../document.lm2#L101729):**

```lm2
document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-592)

Источник: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77) · [pdfio-content.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L594) · [pdfio-content.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L593)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentFillAndStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)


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

**Форма вызова [`pdfioContentMatrixConcat`](../document.lm2#L101797):**

```lm2
document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-606)

Источник: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78) · [pdfio-content.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L608) · [pdfio-content.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L607)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixConcat](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)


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

**Форма вызова [`pdfioContentMatrixRotate`](../document.lm2#L101347):**

```lm2
document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-619)

Источник: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79) · [pdfio-content.c:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L621) · [pdfio-content.c:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L620)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixRotate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)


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

**Форма вызова [`pdfioContentMatrixScale`](../document.lm2#L101473):**

```lm2
document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-638)

Источник: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80) · [pdfio-content.c:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L639) · [pdfio-content.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L640) · [pdfio-content.c:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixScale](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)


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

**Форма вызова [`pdfioContentMatrixTranslate`](../document.lm2#L101486):**

```lm2
document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-652)

Источник: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81) · [pdfio-content.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L653) · [pdfio-content.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L654) · [pdfio-content.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L655)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixTranslate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)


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

**Форма вызова [`pdfioContentPathClose`](../document.lm2#L102365):**

```lm2
document\pdf\pdfio\pdfioContentPathClose(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-666)

Источник: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82) · [pdfio-content.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L667)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)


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

**Форма вызова [`pdfioContentPathCurve`](../document.lm2#L101675):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-678)

Источник: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83) · [pdfio-content.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L679) · [pdfio-content.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L680) · [pdfio-content.c:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L682) · [pdfio-content.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L684) · [pdfio-content.c:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L681) · [pdfio-content.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L683) · [pdfio-content.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L685)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathCurve](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)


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

**Форма вызова [`pdfioContentPathCurve13`](../document.lm2#L101619):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-696)

Источник: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84) · [pdfio-content.c:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L697) · [pdfio-content.c:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L698) · [pdfio-content.c:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L700) · [pdfio-content.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L699) · [pdfio-content.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L701)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathCurve13](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)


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

**Форма вызова [`pdfioContentPathCurve23`](../document.lm2#L101636):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-712)

Источник: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85) · [pdfio-content.c:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L713) · [pdfio-content.c:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L714) · [pdfio-content.c:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L716) · [pdfio-content.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L715) · [pdfio-content.c:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L717)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathCurve23](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)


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

**Форма вызова [`pdfioContentPathEnd`](../document.lm2#L102370):**

```lm2
document\pdf\pdfio\pdfioContentPathEnd(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-730)

Источник: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)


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

**Форма вызова [`pdfioContentPathLineTo`](../document.lm2#L101513):**

```lm2
document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-741)

Источник: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87) · [pdfio-content.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L742) · [pdfio-content.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L743) · [pdfio-content.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L744)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathLineTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)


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

**Форма вызова [`pdfioContentPathMoveTo`](../document.lm2#L101520):**

```lm2
document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-755)

Источник: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88) · [pdfio-content.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L756) · [pdfio-content.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L757) · [pdfio-content.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L758)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)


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

**Форма вызова [`pdfioContentPathRect`](../document.lm2#L101653):**

```lm2
document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-769)

Источник: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89) · [pdfio-content.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L774) · [pdfio-content.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L770) · [pdfio-content.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L773) · [pdfio-content.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L771) · [pdfio-content.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L772)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)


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

**Форма вызова [`pdfioContentRestore`](../document.lm2#L102375):**

```lm2
document\pdf\pdfio\pdfioContentRestore(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-785)

Источник: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90) · [pdfio-content.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L786)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentRestore](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)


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

**Форма вызова [`pdfioContentSave`](../document.lm2#L102380):**

```lm2
document\pdf\pdfio\pdfioContentSave(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-797)

Источник: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSave](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)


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

**Форма вызова [`pdfioContentSetDashPattern`](../document.lm2#L101536):**

```lm2
document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-811)

Источник: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92) · [pdfio-content.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L815) · [pdfio-content.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L814) · [pdfio-content.c:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L813) · [pdfio-content.c:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L812)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetDashPattern](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)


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

**Форма вызова [`pdfioContentSetFillColorDeviceCMYK`](../document.lm2#L101593):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-831)

Источник: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93) · [pdfio-content.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L833) · [pdfio-content.c:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L836) · [pdfio-content.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L834) · [pdfio-content.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L832) · [pdfio-content.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L835)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)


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

**Форма вызова [`pdfioContentSetFillColorDeviceGray`](../document.lm2#L101369):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-847)

Источник: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94) · [pdfio-content.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L849) · [pdfio-content.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L848)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)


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

**Форма вызова [`pdfioContentSetFillColorDeviceRGB`](../document.lm2#L101551):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-860)

Источник: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95) · [pdfio-content.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L864) · [pdfio-content.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L863) · [pdfio-content.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L862) · [pdfio-content.c:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L861)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)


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

**Форма вызова [`pdfioContentSetFillColorGray`](../document.lm2#L101375):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-875)

Источник: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96) · [pdfio-content.c:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L877) · [pdfio-content.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L876)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)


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

**Форма вызова [`pdfioContentSetFillColorRGB`](../document.lm2#L101559):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-888)

Источник: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97) · [pdfio-content.c:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L892) · [pdfio-content.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L891) · [pdfio-content.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L890) · [pdfio-content.c:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L889)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)


<a id="method-capi_14e2a08904d3f6f9"></a>
## `pdfioContentSetFillColorSpace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const_char_ptr` | [in] Имя color space. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetFillColorSpace`](../document.lm2#L101255):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-903)

Источник: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98) · [pdfio-content.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L905) · [pdfio-content.c:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L904)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)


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

**Форма вызова [`pdfioContentSetFlatness`](../document.lm2#L101358):**

```lm2
document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-916)

Источник: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99) · [pdfio-content.c:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L918) · [pdfio-content.c:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFlatness](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)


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

**Форма вызова [`pdfioContentSetLineCap`](../document.lm2#L101773):**

```lm2
document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-929)

Источник: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100) · [pdfio-content.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L931) · [pdfio-content.c:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L930)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetLineCap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)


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

**Форма вызова [`pdfioContentSetLineJoin`](../document.lm2#L101785):**

```lm2
document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-942)

Источник: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101) · [pdfio-content.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L944) · [pdfio-content.c:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L943)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetLineJoin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)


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

**Форма вызова [`pdfioContentSetLineWidth`](../document.lm2#L101459):**

```lm2
document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-955)

Источник: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102) · [pdfio-content.c:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L956) · [pdfio-content.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetLineWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)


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

**Форма вызова [`pdfioContentSetMiterLimit`](../document.lm2#L101409):**

```lm2
document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-968)

Источник: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103) · [pdfio-content.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L970) · [pdfio-content.c:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L969)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetMiterLimit](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)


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

**Форма вызова [`pdfioContentSetStrokeColorDeviceCMYK`](../document.lm2#L101602):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-981)

Источник: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104) · [pdfio-content.c:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L983) · [pdfio-content.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L986) · [pdfio-content.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L984) · [pdfio-content.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L982) · [pdfio-content.c:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L985)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)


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

**Форма вызова [`pdfioContentSetStrokeColorDeviceGray`](../document.lm2#L101381):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-997)

Источник: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105) · [pdfio-content.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L999) · [pdfio-content.c:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L998)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)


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

**Форма вызова [`pdfioContentSetStrokeColorDeviceRGB`](../document.lm2#L101567):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1010)

Источник: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106) · [pdfio-content.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1014) · [pdfio-content.c:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1013) · [pdfio-content.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1012) · [pdfio-content.c:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1011)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)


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

**Форма вызова [`pdfioContentSetStrokeColorGray`](../document.lm2#L101387):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1025)

Источник: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107) · [pdfio-content.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1027) · [pdfio-content.c:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1026)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)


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

**Форма вызова [`pdfioContentSetStrokeColorRGB`](../document.lm2#L101575):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1038)

Источник: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108) · [pdfio-content.c:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1042) · [pdfio-content.c:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1041) · [pdfio-content.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1040) · [pdfio-content.c:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1039)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)


<a id="method-capi_fe6fac3cc55937cb"></a>
## `pdfioContentSetStrokeColorSpace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const_char_ptr` | [in] Имя color space. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetStrokeColorSpace`](../document.lm2#L101261):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1053)

Источник: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109) · [pdfio-content.c:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1055) · [pdfio-content.c:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1054)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)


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

**Форма вызова [`pdfioContentSetTextCharacterSpacing`](../document.lm2#L101442):**

```lm2
document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1066)

Источник: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110) · [pdfio-content.c:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1068) · [pdfio-content.c:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1067)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextCharacterSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)


<a id="method-capi_03b7d4f811c0fc36"></a>
## `pdfioContentSetTextFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `name` | `const_char_ptr` | [in] Имя font. |
| `size` | `double` | [in] Размер font. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentSetTextFont`](../document.lm2#L101286):**

```lm2
document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1079)

Источник: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111) · [pdfio-content.c:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1081) · [pdfio-content.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1082) · [pdfio-content.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1080)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)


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

**Форма вызова [`pdfioContentSetTextLeading`](../document.lm2#L101398):**

```lm2
document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1093)

Источник: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112) · [pdfio-content.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1095) · [pdfio-content.c:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1094)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextLeading](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)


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

**Форма вызова [`pdfioContentSetTextMatrix`](../document.lm2#L101803):**

```lm2
document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1106)

Источник: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113) · [pdfio-content.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1108) · [pdfio-content.c:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1107)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)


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

**Форма вызова [`pdfioContentSetTextRenderingMode`](../document.lm2#L101815):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1119)

Источник: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114) · [pdfio-content.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1121) · [pdfio-content.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextRenderingMode](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)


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

**Форма вызова [`pdfioContentSetTextRise`](../document.lm2#L101431):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1132)

Источник: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115) · [pdfio-content.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1134) · [pdfio-content.c:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextRise](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)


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

**Форма вызова [`pdfioContentSetTextWordSpacing`](../document.lm2#L101448):**

```lm2
document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1145)

Источник: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116) · [pdfio-content.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1147) · [pdfio-content.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextWordSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)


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

**Форма вызова [`pdfioContentSetTextXScaling`](../document.lm2#L101420):**

```lm2
document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1158)

Источник: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117) · [pdfio-content.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1160) · [pdfio-content.c:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextXScaling](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)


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

**Форма вызова [`pdfioContentStroke`](../document.lm2#L102385):**

```lm2
document\pdf\pdfio\pdfioContentStroke(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1171)

Источник: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)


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

**Форма вызова [`pdfioContentTextBegin`](../document.lm2#L102390):**

```lm2
document\pdf\pdfio\pdfioContentTextBegin(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1182)

Источник: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119) · [pdfio-content.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextBegin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)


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

**Форма вызова [`pdfioContentTextEnd`](../document.lm2#L102395):**

```lm2
document\pdf\pdfio\pdfioContentTextEnd(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1194)

Источник: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)


<a id="method-capi_7c49212f4010fba2"></a>
## `pdfioContentTextMeasure`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@pdfio_obj_t` | [in] Font object, созданный @link pdfioFileCreateFontObjFromFile@. |
| `s` | `const_char_ptr` | [in] UTF-8 string. |
| `size` | `double` | [in] Размер/высота font. |

**Тип результата LMX:** `double`.

```c
extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioContentTextMeasure`](../document.lm2#L101205):**

```lm2
document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1211)

Источник: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121) · [pdfio-content.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1212) · [pdfio-content.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1213) · [pdfio-content.c:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1214)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextMeasure](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)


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

**Форма вызова [`pdfioContentTextMoveLine`](../document.lm2#L101493):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1339)

Источник: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122) · [pdfio-content.c:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1340) · [pdfio-content.c:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1341) · [pdfio-content.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1342)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextMoveLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)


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

**Форма вызова [`pdfioContentTextMoveTo`](../document.lm2#L101500):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1353)

Источник: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123) · [pdfio-content.c:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1354) · [pdfio-content.c:1355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1355) · [pdfio-content.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1356)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)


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

**Форма вызова [`pdfioContentTextNewLine`](../document.lm2#L102400):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLine(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1369)

Источник: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124) · [pdfio-content.c:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1370)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNewLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)


<a id="method-capi_239f77af6a6b69bf"></a>
## `pdfioContentTextNewLineShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `ws` | `double` | [in] Word spacing либо `0.0`, если его нет. |
| `cs` | `double` | [in] Character spacing; 0.0 отключает дополнительный интервал. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `s` | `const_char_ptr` | [in] String для отображения. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextNewLineShow`](../document.lm2#L101693):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1402)

Источник: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125) · [pdfio-content.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1405) · [pdfio-content.c:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1407) · [pdfio-content.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1403) · [pdfio-content.c:1406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1406) · [pdfio-content.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1404)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNewLineShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)


<a id="method-capi_5b95c2427c2d51dc"></a>
## `pdfioContentTextNewLineShowf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `ws` | `double` | [in] Word spacing либо `0.0`, если его нет. |
| `cs` | `double` | [in] Character spacing; 0.0 отключает дополнительный интервал. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `format` | `const_char_ptr` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioContentTextNewLineShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-content.c:1452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1452)

Источник: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126) · [pdfio-content.c:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1455) · [pdfio-content.c:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1457) · [pdfio-content.c:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1453) · [pdfio-content.c:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1456) · [pdfio-content.c:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1458) · [pdfio-content.c:1454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1454)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNewLineShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)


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

**Форма вызова [`pdfioContentTextNextLine`](../document.lm2#L102405):**

```lm2
document\pdf\pdfio\pdfioContentTextNextLine(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1383)

Источник: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127) · [pdfio-content.c:1384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1384)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNextLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)


<a id="method-capi_56b6686b30dd04be"></a>
## `pdfioContentTextShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `s` | `const_char_ptr` | [in] String для отображения. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextShow`](../document.lm2#L101743):**

```lm2
document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1483)

Источник: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128) · [pdfio-content.c:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1486) · [pdfio-content.c:1484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1484) · [pdfio-content.c:1485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1485)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)


<a id="method-capi_55c177b6b7717180"></a>
## `pdfioContentTextShowJustified`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `num_fragments` | `size_t` | [in] Число text fragments. |
| `offsets` | `const_double_ptr` | [in] Text offsets перед fragments. |
| `fragments` | `const_char_ptr_const_ptr` | [in] Text fragments. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioContentTextShowJustified`](../document.lm2#L101761):**

```lm2
document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1549)

Источник: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130) · [pdfio-content.c:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1554) · [pdfio-content.c:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1552) · [pdfio-content.c:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1553) · [pdfio-content.c:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1550) · [pdfio-content.c:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1551)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextShowJustified](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)


<a id="method-capi_65eedb18d8721ca4"></a>
## `pdfioContentTextShowf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `unicode` | `native_bool` | [in] Является ли текст Unicode. |
| `format` | `const_char_ptr` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioContentTextShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-content.c:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1512)

Источник: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129) · [pdfio-content.c:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1515) · [pdfio-content.c:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1513) · [pdfio-content.c:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1514) · [pdfio-content.c:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)


<a id="method-capi_dcea4bff082ebb68"></a>
## `pdfioDictClear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictClear`](../document.lm2#L100458):**

```lm2
document\pdf\pdfio\pdfioDictClear(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

Источник: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156) · [pdfio-dict.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L28) · [pdfio-dict.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L29)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictClear](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)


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

**Форма вызова [`pdfioDictCopy`](../document.lm2#L100999):**

```lm2
document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

Источник: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157) · [pdfio-dict.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L72) · [pdfio-dict.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)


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

**Форма вызова [`pdfioDictCreate`](../document.lm2#L102218):**

```lm2
document\pdf\pdfio\pdfioDictCreate(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-157)

Источник: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)


<a id="method-capi_5311a9a5e732262c"></a>
## `pdfioDictGetArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_array_t *`.

**Форма вызова [`pdfioDictGetArray`](../document.lm2#L100492):**

```lm2
document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

Источник: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159) · [pdfio-dict.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L267) · [pdfio-dict.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)


<a id="method-capi_ff0235f42d6affb6"></a>
## `pdfioDictGetBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `length` | `@size_t` | [out] Длина value. |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`pdfioDictGetBinary`](../document.lm2#L100696):**

```lm2
document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

Источник: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160) · [pdfio-dict.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L285) · [pdfio-dict.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L286) · [pdfio-dict.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L287)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)


<a id="method-capi_9e68e57ff023da41"></a>
## `pdfioDictGetBoolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictGetBoolean`](../document.lm2#L100464):**

```lm2
document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

Источник: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161) · [pdfio-dict.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L318) · [pdfio-dict.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)


<a id="method-capi_a413c6aa81077318"></a>
## `pdfioDictGetDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `time_t`.

```c
extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `time_t`.

**Форма вызова [`pdfioDictGetDate`](../document.lm2#L100514):**

```lm2
document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

Источник: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162) · [pdfio-dict.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L336) · [pdfio-dict.c:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L337)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)


<a id="method-capi_2e2523a00a02bf11"></a>
## `pdfioDictGetDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_dict_t *`.

**Форма вызова [`pdfioDictGetDict`](../document.lm2#L100419):**

```lm2
document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

Источник: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163) · [pdfio-dict.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L354) · [pdfio-dict.c:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)


<a id="method-capi_7f28308c4830d8da"></a>
## `pdfioDictGetKey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `n` | `size_t` | [in] Index пары, начиная с `0`. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioDictGetKey`](../document.lm2#L100735):**

```lm2
document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

Источник: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164) · [pdfio-dict.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L395) · [pdfio-dict.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetKey](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)


<a id="method-capi_33a23cff58521e3b"></a>
## `pdfioDictGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioDictGetName`](../document.lm2#L100430):**

```lm2
document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

Источник: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165) · [pdfio-dict.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L407) · [pdfio-dict.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)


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

**Форма вызова [`pdfioDictGetNumPairs`](../document.lm2#L102136):**

```lm2
document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-427)

Источник: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetNumPairs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)


<a id="method-capi_e689e203ad953e3d"></a>
## `pdfioDictGetNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `double`.

```c
extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `double`.

**Форма вызова [`pdfioDictGetNumber`](../document.lm2#L100447):**

```lm2
document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

Источник: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167) · [pdfio-dict.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L438) · [pdfio-dict.c:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L439)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)


<a id="method-capi_8d1da5fc2af4030c"></a>
## `pdfioDictGetObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioDictGetObj`](../document.lm2#L100503):**

```lm2
document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

Источник: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168) · [pdfio-dict.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L456) · [pdfio-dict.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L457)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)


<a id="method-capi_01ea15476b91ddce"></a>
## `pdfioDictGetRect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `rect` | `@pdfio_rect_t` | [in] Прямоугольник. |

**Тип результата LMX:** `@pdfio_rect_t`.

```c
extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_rect_t *`.

**Форма вызова [`pdfioDictGetRect`](../document.lm2#L100669):**

```lm2
document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

Источник: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169) · [pdfio-dict.c:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L474) · [pdfio-dict.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L475) · [pdfio-dict.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)


<a id="method-capi_450b4d135b979dfd"></a>
## `pdfioDictGetString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioDictGetString`](../document.lm2#L100436):**

```lm2
document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

Источник: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170) · [pdfio-dict.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L523) · [pdfio-dict.c:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)


<a id="method-capi_9495b9dd0e11908c"></a>
## `pdfioDictGetType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `pdfio_valtype_t`.

```c
extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_valtype_t`.

**Форма вызова [`pdfioDictGetType`](../document.lm2#L100481):**

```lm2
document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

Источник: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171) · [pdfio-dict.c:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L582) · [pdfio-dict.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)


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

**Форма вызова [`pdfioDictIterateKeys`](../document.lm2#L100723):**

```lm2
document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-651)

Источник: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172) · [pdfio-dict.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L653) · [pdfio-dict.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L654) · [pdfio-dict.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L652)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictIterateKeys](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)


<a id="method-capi_de0f585b6029b62d"></a>
## `pdfioDictSetArray`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `@pdfio_array_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetArray`](../document.lm2#L100593):**

```lm2
document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

Источник: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173) · [pdfio-dict.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L744) · [pdfio-dict.c:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L745) · [pdfio-dict.c:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L746)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)


<a id="method-capi_abd578f3f8cadc6d"></a>
## `pdfioDictSetBinary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `const_uchar_ptr` | [in] Значение. |
| `valuelen` | `size_t` | [in] Длина value. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetBinary`](../document.lm2#L100551):**

```lm2
document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-769)

Источник: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174) · [pdfio-dict.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L770) · [pdfio-dict.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L771) · [pdfio-dict.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L772) · [pdfio-dict.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L773)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)


<a id="method-capi_75c769e441c49f6c"></a>
## `pdfioDictSetBoolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `native_bool` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetBoolean`](../document.lm2#L100579):**

```lm2
document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

Источник: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175) · [pdfio-dict.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L806) · [pdfio-dict.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L807) · [pdfio-dict.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)


<a id="method-capi_e794d9a2ffe9cea6"></a>
## `pdfioDictSetDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `time_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetDate`](../document.lm2#L100710):**

```lm2
document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

Источник: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176) · [pdfio-dict.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L830) · [pdfio-dict.c:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L831) · [pdfio-dict.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L832)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)


<a id="method-capi_dc5e5c51091c2976"></a>
## `pdfioDictSetDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `@pdfio_dict_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetDict`](../document.lm2#L100621):**

```lm2
document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

Источник: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177) · [pdfio-dict.c:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L854) · [pdfio-dict.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L855) · [pdfio-dict.c:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L856)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)


<a id="method-capi_d6c7b222bb8f3fab"></a>
## `pdfioDictSetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `const_char_ptr` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetName`](../document.lm2#L100528):**

```lm2
document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

Источник: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178) · [pdfio-dict.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L878) · [pdfio-dict.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L879) · [pdfio-dict.c:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L880)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)


<a id="method-capi_33fedf66778837c9"></a>
## `pdfioDictSetNull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetNull`](../document.lm2#L100470):**

```lm2
document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

Источник: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179) · [pdfio-dict.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L902) · [pdfio-dict.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L903)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetNull](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)


<a id="method-capi_a592f32ef6534d33"></a>
## `pdfioDictSetNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `double` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetNumber`](../document.lm2#L100565):**

```lm2
document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

Источник: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180) · [pdfio-dict.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L924) · [pdfio-dict.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L925) · [pdfio-dict.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L926)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)


<a id="method-capi_cebb6605eb8c13ba"></a>
## `pdfioDictSetObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `@pdfio_obj_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetObj`](../document.lm2#L100635):**

```lm2
document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

Источник: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181) · [pdfio-dict.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L948) · [pdfio-dict.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L949) · [pdfio-dict.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)


<a id="method-capi_6091de99c0c3604e"></a>
## `pdfioDictSetRect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `@pdfio_rect_t` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetRect`](../document.lm2#L100682):**

```lm2
document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

Источник: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182) · [pdfio-dict.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L973) · [pdfio-dict.c:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L974) · [pdfio-dict.c:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L975)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)


<a id="method-capi_0ca0e8a64b666478"></a>
## `pdfioDictSetString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `value` | `const_char_ptr` | [in] Значение. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioDictSetString`](../document.lm2#L100535):**

```lm2
document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-dict.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

Источник: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183) · [pdfio-dict.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1002) · [pdfio-dict.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1003) · [pdfio-dict.c:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1004)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)


<a id="method-capi_7ded590aebc08b0b"></a>
## `pdfioDictSetStringf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary. |
| `key` | `const_char_ptr` | [in] Ключ. |
| `format` | `const_char_ptr` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioDictSetStringf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-dict.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1026)

Источник: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184) · [pdfio-dict.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1027) · [pdfio-dict.c:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1029) · [pdfio-dict.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1028) · [pdfio-dict.c:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1030)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetStringf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)


<a id="method-capi_7079aad292a6be4e"></a>
## `pdfioFileAddOutputIntent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `subtype` | `const_char_ptr` | [in] Подтип intent (стандарт). |
| `condition` | `const_char_ptr` | [in] Имя condition; NULL означает отсутствие condition. |
| `cond_id` | `const_char_ptr` | [in] Identifier, например registration name, либо `NULL`, если его нет. |
| `reg_name` | `const_char_ptr` | [in] Registry URL либо `NULL`, если его нет. |
| `info` | `const_char_ptr` | [in] Описание либо `NULL`, если его нет. |
| `profile` | `@pdfio_obj_t` | [in] Object ICC profile либо `NULL`, если его нет. |

```c
extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC
```

Ресурсные помощники...

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileAddOutputIntent`](../document.lm2#L100837):**

```lm2
document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1606)

Источник: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133) · [pdfio-content.c:1610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1610) · [pdfio-content.c:1609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1609) · [pdfio-content.c:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1612) · [pdfio-content.c:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1607) · [pdfio-content.c:1613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1613) · [pdfio-content.c:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1611) · [pdfio-content.c:1608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1608)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileAddOutputIntent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)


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

**Форма вызова [`pdfioFileClose`](../document.lm2#L102195):**

```lm2
document\pdf\pdfio\pdfioFileClose(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-113)

Источник: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)


<a id="method-capi_9bd08d6935a5b5fe"></a>
## `pdfioFileCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | [in] Имя файла. |
| `version` | `const_char_ptr` | [in] Номер версии PDF либо `NULL` для версии по умолчанию (2.0). |
| `media_box` | `@pdfio_rect_t` | [in] MediaBox по умолчанию для страниц. |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox для pages. |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileCreate`](../document.lm2#L100103):**

```lm2
document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-224)

Источник: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187) · [pdfio-file.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L228) · [pdfio-file.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L229) · [pdfio-file.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L230) · [pdfio-file.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L225) · [pdfio-file.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L227) · [pdfio-file.c:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L226)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)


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

**Форма вызова [`pdfioFileCreateArrayObj`](../document.lm2#L100987):**

```lm2
document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-273)

Источник: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188) · [pdfio-file.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L275) · [pdfio-file.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L274)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateArrayObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)


<a id="method-capi_8970ad8773ffa630"></a>
## `pdfioFileCreateFontObjFromBase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `name` | `const_char_ptr` | [in] Имя font. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateFontObjFromBase`](../document.lm2#L100747):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1708)

Источник: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134) · [pdfio-content.c:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1710) · [pdfio-content.c:1709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1709)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateFontObjFromBase](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)


<a id="method-capi_62d9dbc86026d62f"></a>
## `pdfioFileCreateFontObjFromData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `data` | `const_void_ptr` | [in] Данные font в memory. |
| `datasize` | `size_t` | [in] Размер font в memory. |
| `unicode` | `native_bool` | [in] Принудительно использовать Unicode. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateFontObjFromData`](../document.lm2#L100934):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1768)

Источник: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135) · [pdfio-content.c:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1770) · [pdfio-content.c:1771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1771) · [pdfio-content.c:1769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1769) · [pdfio-content.c:1772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1772)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateFontObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)


<a id="method-capi_541b7818418f4d20"></a>
## `pdfioFileCreateFontObjFromFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `filename` | `const_char_ptr` | [in] Имя файла. |
| `unicode` | `native_bool` | [in] Принудительно использовать Unicode. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateFontObjFromFile`](../document.lm2#L100864):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1843)

Источник: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136) · [pdfio-content.c:1845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1845) · [pdfio-content.c:1844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1844) · [pdfio-content.c:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1846)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateFontObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)


<a id="method-capi_9660ffe5004b27a6"></a>
## `pdfioFileCreateICCObjFromData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `data` | `const_uchar_ptr` | [in] Buffer с ICC profile. |
| `datalen` | `size_t` | [in] Длина ICC profile. |
| `num_colors` | `size_t` | [in] Число color components: 1, 3 или 4. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateICCObjFromData`](../document.lm2#L100894):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1927)

Источник: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137) · [pdfio-content.c:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1929) · [pdfio-content.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1930) · [pdfio-content.c:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1931) · [pdfio-content.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1928)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateICCObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)


<a id="method-capi_732da73ede054eeb"></a>
## `pdfioFileCreateICCObjFromFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `filename` | `const_char_ptr` | [in] Имя файла. |
| `num_colors` | `size_t` | [in] Число color components: 1, 3 или 4. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateICCObjFromFile`](../document.lm2#L100878):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1981)

Источник: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138) · [pdfio-content.c:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1983) · [pdfio-content.c:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1984) · [pdfio-content.c:1982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1982)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateICCObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)


<a id="method-capi_bcd8ecace4475d34"></a>
## `pdfioFileCreateImageObjFromData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `data` | `const_uchar_ptr` | [in] Pointer на image data. |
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

**Форма вызова [`pdfioFileCreateImageObjFromData`](../document.lm2#L100918):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2076)

Источник: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139) · [pdfio-content.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2083) · [pdfio-content.c:2082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2082) · [pdfio-content.c:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2078) · [pdfio-content.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2080) · [pdfio-content.c:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2084) · [pdfio-content.c:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2081) · [pdfio-content.c:2077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2077) · [pdfio-content.c:2079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2079)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateImageObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)


<a id="method-capi_a680ea7c40fe031f"></a>
## `pdfioFileCreateImageObjFromFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `filename` | `const_char_ptr` | [in] Имя файла. |
| `interpolate` | `native_bool` | [in] Следует ли интерполировать image data. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateImageObjFromFile`](../document.lm2#L100851):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2141)

Источник: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140) · [pdfio-content.c:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2143) · [pdfio-content.c:2144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2144) · [pdfio-content.c:2142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2142)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateImageObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)


<a id="method-capi_b0a89d4f8e4e2c25"></a>
## `pdfioFileCreateNameObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `name` | `const_char_ptr` | [in] Значение name. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateNameObj`](../document.lm2#L100753):**

```lm2
document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-301)

Источник: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189) · [pdfio-file.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L303) · [pdfio-file.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L302)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateNameObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)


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

**Форма вызова [`pdfioFileCreateNumberObj`](../document.lm2#L100946):**

```lm2
document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-332)

Источник: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190) · [pdfio-file.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L334) · [pdfio-file.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L333)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateNumberObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)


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

**Форма вызова [`pdfioFileCreateObj`](../document.lm2#L101010):**

```lm2
document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-355)

Источник: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191) · [pdfio-file.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L357) · [pdfio-file.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L356)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)


<a id="method-capi_8bccf6e25ad6ec03"></a>
## `pdfioFileCreateOutput`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_cb` | `pdfio_output_cb_t` | [in] Function output callback. |
| `output_ctx` | `@` | [in] Данные для output callback. |
| `version` | `const_char_ptr` | [in] Номер версии PDF либо `NULL` для версии по умолчанию (2.0). |
| `media_box` | `@pdfio_rect_t` | [in] MediaBox по умолчанию для страниц. |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox для pages. |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileCreateOutput`](../document.lm2#L100178):**

```lm2
document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-493)

Источник: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192) · [pdfio-file.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L498) · [pdfio-file.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L499) · [pdfio-file.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L500) · [pdfio-file.c:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L497) · [pdfio-file.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L494) · [pdfio-file.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L495) · [pdfio-file.c:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L496)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateOutput](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)


<a id="method-capi_74341e051cc26654"></a>
## `pdfioFileCreatePage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |

**Тип результата LMX:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

**Нативный результат:** `pdfio_stream_t *`.

**Форма вызова [`pdfioFileCreatePage`](../document.lm2#L101022):**

```lm2
document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

Источник: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194) · [pdfio-file.c:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L514) · [pdfio-file.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L513)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreatePage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)


<a id="method-capi_abf103b33629f376"></a>
## `pdfioFileCreateStringObj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `s` | `const_char_ptr` | [in] String. |

**Тип результата LMX:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_obj_t *`.

**Форма вызова [`pdfioFileCreateStringObj`](../document.lm2#L100775):**

```lm2
document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-592)

Источник: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195) · [pdfio-file.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L593) · [pdfio-file.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L594)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateStringObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)


<a id="method-capi_dca4b105afdc5e09"></a>
## `pdfioFileCreateTemporary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | [in] Buffer для имени файла. |
| `bufsize` | `size_t` | [in] Размер buffer для имени файла. |
| `version` | `const_char_ptr` | [in] Номер версии PDF либо `NULL` для версии по умолчанию (2.0). |
| `media_box` | `@pdfio_rect_t` | [in] MediaBox по умолчанию для страниц. |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox для pages. |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileCreateTemporary`](../document.lm2#L100200):**

```lm2
document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-645)

Источник: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196) · [pdfio-file.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L646) · [pdfio-file.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L647) · [pdfio-file.c:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L650) · [pdfio-file.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L651) · [pdfio-file.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L652) · [pdfio-file.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L649) · [pdfio-file.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L648)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateTemporary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)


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

**Форма вызова [`pdfioFileFindObj`](../document.lm2#L101098):**

```lm2
document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-770)

Источник: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197) · [pdfio-file.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L772) · [pdfio-file.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L771)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileFindObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)


<a id="method-capi_a617f56ae03191bc"></a>
## `pdfioFileGetAuthor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetAuthor`](../document.lm2#L102146):**

```lm2
document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-843)

Источник: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)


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

**Форма вызова [`pdfioFileGetCatalog`](../document.lm2#L102223):**

```lm2
document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-856)

Источник: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetCatalog](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)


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

**Форма вызова [`pdfioFileGetCreationDate`](../document.lm2#L102246):**

```lm2
document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-867)

Источник: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200) · [pdfio-file.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L868)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)


<a id="method-capi_0baacf83b9eef2e2"></a>
## `pdfioFileGetCreator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetCreator`](../document.lm2#L102151):**

```lm2
document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-879)

Источник: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)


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

**Форма вызова [`pdfioFileGetID`](../document.lm2#L102209):**

```lm2
document\pdf\pdfio\pdfioFileGetID(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-890)

Источник: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetID](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)


<a id="method-capi_191cf252350cbe23"></a>
## `pdfioFileGetKeywords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetKeywords`](../document.lm2#L102156):**

```lm2
document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-901)

Источник: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)


<a id="method-capi_2a3154217aa0ede6"></a>
## `pdfioFileGetLanguage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetLanguage`](../document.lm2#L102161):**

```lm2
document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-919)

Источник: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)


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

**Форма вызова [`pdfioFileGetModificationDate`](../document.lm2#L102251):**

```lm2
document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-930)

Источник: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205) · [pdfio-file.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L931)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)


<a id="method-capi_d2d1e65c257cc68b"></a>
## `pdfioFileGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetName`](../document.lm2#L102166):**

```lm2
document\pdf\pdfio\pdfioFileGetName(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-942)

Источник: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)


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

**Форма вызова [`pdfioFileGetNumObjs`](../document.lm2#L102232):**

```lm2
document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-953)

Источник: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207) · [pdfio-file.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L954)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetNumObjs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)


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

**Форма вызова [`pdfioFileGetNumPages`](../document.lm2#L102237):**

```lm2
document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-965)

Источник: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetNumPages](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)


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

**Форма вызова [`pdfioFileGetObj`](../document.lm2#L101081):**

```lm2
document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

Источник: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209) · [pdfio-file.c:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L977) · [pdfio-file.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L976)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)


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

**Форма вызова [`pdfioFileGetPage`](../document.lm2#L101087):**

```lm2
document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

Источник: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210) · [pdfio-file.c:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L992) · [pdfio-file.c:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L991)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetPage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)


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

**Форма вызова [`pdfioFileGetPermissions`](../document.lm2#L101034):**

```lm2
document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1009)

Источник: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211) · [pdfio-file.c:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1011) · [pdfio-file.c:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1010)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)


<a id="method-capi_f7dd830c197fdd13"></a>
## `pdfioFileGetProducer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetProducer`](../document.lm2#L102171):**

```lm2
document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1035)

Источник: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetProducer](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)


<a id="method-capi_bc819fc664b890e8"></a>
## `pdfioFileGetSubject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetSubject`](../document.lm2#L102176):**

```lm2
document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1046)

Источник: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)


<a id="method-capi_5a1d4e5bcf60b5e4"></a>
## `pdfioFileGetTitle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetTitle`](../document.lm2#L102181):**

```lm2
document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1057)

Источник: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)


<a id="method-capi_091a2bb6edade493"></a>
## `pdfioFileGetVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioFileGetVersion`](../document.lm2#L102186):**

```lm2
document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1068)

Источник: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215) · [pdfio-file.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1069)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)


<a id="method-capi_1c0b0a11ed43c41b"></a>
## `pdfioFileOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | [in] Имя файла. |
| `password_cb` | `pdfio_password_cb_t` | [in] Password callback либо `NULL`, если его нет. |
| `password_data` | `@` | Контекст приложения, передаваемый обработчику пароля при открытии зашифрованного PDF. † |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback либо `NULL` для callback по умолчанию. |
| `error_data` | `@` | [in] Данные для error callback, если есть. |

**Тип результата LMX:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Нативный результат:** `pdfio_file_t *`.

**Форма вызова [`pdfioFileOpen`](../document.lm2#L100121):**

```lm2
document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1113)

Источник: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216) · [pdfio-file.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1118) · [pdfio-file.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1119) · [pdfio-file.c:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1114) · [pdfio-file.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1115)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileOpen](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)


<a id="method-capi_03fd6e027cc3f3d9"></a>
## `pdfioFileSetAuthor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const_char_ptr` | [in] Значение. |

```c
extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetAuthor`](../document.lm2#L100785):**

```lm2
document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

Источник: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217) · [pdfio-file.c:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1262) · [pdfio-file.c:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1263)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)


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

**Форма вызова [`pdfioFileSetCreationDate`](../document.lm2#L101185):**

```lm2
document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1275)

Источник: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218) · [pdfio-file.c:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1276) · [pdfio-file.c:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1277)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)


<a id="method-capi_f9f77c374fa85ccd"></a>
## `pdfioFileSetCreator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const_char_ptr` | [in] Значение. |

```c
extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetCreator`](../document.lm2#L100791):**

```lm2
document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

Источник: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219) · [pdfio-file.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1289) · [pdfio-file.c:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)


<a id="method-capi_568f9aab629f302c"></a>
## `pdfioFileSetKeywords`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const_char_ptr` | [in] Значение. |

```c
extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetKeywords`](../document.lm2#L100797):**

```lm2
document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1302)

Источник: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220) · [pdfio-file.c:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1303) · [pdfio-file.c:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1304)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)


<a id="method-capi_f3d58a5d9e760e7e"></a>
## `pdfioFileSetLanguage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const_char_ptr` | [in] Значение. |

```c
extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetLanguage`](../document.lm2#L100803):**

```lm2
document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1323)

Источник: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221) · [pdfio-file.c:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1324) · [pdfio-file.c:1325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1325)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)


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

**Форма вызова [`pdfioFileSetModificationDate`](../document.lm2#L101191):**

```lm2
document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1336)

Источник: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222) · [pdfio-file.c:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1337) · [pdfio-file.c:1338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1338)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)


<a id="method-capi_c8fa7890f1fc5060"></a>
## `pdfioFileSetPermissions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `permissions` | `pdfio_permission_t` | [in] Разрешения использования. |
| `encryption` | `pdfio_encryption_t` | [in] Используемый type encryption. |
| `owner_password` | `const_char_ptr` | [in] Owner password, если есть. |
| `user_password` | `const_char_ptr` | [in] User password, если есть. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioFileSetPermissions`](../document.lm2#L100964):**

```lm2
document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1358)

Источник: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223) · [pdfio-file.c:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1361) · [pdfio-file.c:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1362) · [pdfio-file.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1359) · [pdfio-file.c:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1360) · [pdfio-file.c:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1363)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)


<a id="method-capi_a83dc8964710e454"></a>
## `pdfioFileSetSubject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const_char_ptr` | [in] Значение. |

```c
extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetSubject`](../document.lm2#L100809):**

```lm2
document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1393)

Источник: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224) · [pdfio-file.c:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1394) · [pdfio-file.c:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1395)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)


<a id="method-capi_e0d9dd90df18127f"></a>
## `pdfioFileSetTitle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `value` | `const_char_ptr` | [in] Значение. |

```c
extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Нативный результат:** `void`.

**Форма вызова [`pdfioFileSetTitle`](../document.lm2#L100815):**

```lm2
document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-file.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

Источник: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225) · [pdfio-file.c:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1407) · [pdfio-file.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1408)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)


<a id="method-capi_663a1ea8da87e7af"></a>
## `pdfioImageGetBytesPerLine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Image object. |

**Тип результата LMX:** `size_t`.

```c
extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

Помощники object изображения...

**Нативный результат:** `size_t`.

**Форма вызова [`pdfioImageGetBytesPerLine`](../document.lm2#L102322):**

```lm2
document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2221)

Источник: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143) · [pdfio-content.c:2222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2222)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioImageGetBytesPerLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)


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

**Форма вызова [`pdfioImageGetHeight`](../document.lm2#L102280):**

```lm2
document\pdf\pdfio\pdfioImageGetHeight(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2293)

Источник: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioImageGetHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)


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

**Форма вызова [`pdfioImageGetWidth`](../document.lm2#L102285):**

```lm2
document\pdf\pdfio\pdfioImageGetWidth(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2307)

Источник: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioImageGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)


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

**Форма вызова [`pdfioObjClose`](../document.lm2#L102294):**

```lm2
document\pdf\pdfio\pdfioObjClose(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-19)

Источник: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)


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

**Форма вызова [`pdfioObjCopy`](../document.lm2#L101058):**

```lm2
document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

Источник: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228) · [pdfio-object.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L62) · [pdfio-object.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L63)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)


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

**Форма вызова [`pdfioObjCreateStream`](../document.lm2#L101229):**

```lm2
document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-158)

Источник: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229) · [pdfio-object.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L160) · [pdfio-object.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjCreateStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)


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

**Форма вызова [`pdfioObjGetArray`](../document.lm2#L102303):**

```lm2
document\pdf\pdfio\pdfioObjGetArray(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-252)

Источник: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)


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

**Форма вызова [`pdfioObjGetDict`](../document.lm2#L102312):**

```lm2
document\pdf\pdfio\pdfioObjGetDict(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-272)

Источник: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)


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

**Форма вызова [`pdfioObjGetGeneration`](../document.lm2#L102341):**

```lm2
document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-303)

Источник: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetGeneration](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)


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

**Форма вызова [`pdfioObjGetLength`](../document.lm2#L102327):**

```lm2
document\pdf\pdfio\pdfioObjGetLength(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-314)

Источник: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetLength](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)


<a id="method-capi_53ab49c41b1c5ba9"></a>
## `pdfioObjGetName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioObjGetName`](../document.lm2#L102261):**

```lm2
document\pdf\pdfio\pdfioObjGetName(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-359)

Источник: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)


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

**Форма вызова [`pdfioObjGetNumber`](../document.lm2#L102332):**

```lm2
document\pdf\pdfio\pdfioObjGetNumber(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-379)

Источник: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)


<a id="method-capi_347c30898d7522d0"></a>
## `pdfioObjGetSubtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioObjGetSubtype`](../document.lm2#L102266):**

```lm2
document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-403)

Источник: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetSubtype](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)


<a id="method-capi_407e8f1f96cca2c1"></a>
## `pdfioObjGetType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `const char *`.

**Форма вызова [`pdfioObjGetType`](../document.lm2#L102271):**

```lm2
document\pdf\pdfio\pdfioObjGetType(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-433)

Источник: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)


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

**Форма вызова [`pdfioObjOpenStream`](../document.lm2#L101217):**

```lm2
document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-object.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

Источник: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238) · [pdfio-object.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L563) · [pdfio-object.c:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L562)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)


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

**Форма вызова [`pdfioPageCopy`](../document.lm2#L101069):**

```lm2
document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-page.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

Источник: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240) · [pdfio-page.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L25) · [pdfio-page.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L26)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)


<a id="method-capi_0636184d04090281"></a>
## `pdfioPageDictAddColorSpace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |
| `name` | `const_char_ptr` | [in] Имя color space. |
| `data` | `@pdfio_array_t` | [in] Color space array. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC
```

Помощники по словарям страниц...

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageDictAddColorSpace`](../document.lm2#L100607):**

```lm2
document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2333)

Источник: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148) · [pdfio-content.c:2336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2336) · [pdfio-content.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2334) · [pdfio-content.c:2335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageDictAddColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)


<a id="method-capi_594e29f8a624b1d9"></a>
## `pdfioPageDictAddFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |
| `name` | `const_char_ptr` | [in] Имя font; не должно содержать пробелы. |
| `obj` | `@pdfio_obj_t` | [in] Font object. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageDictAddFont`](../document.lm2#L100648):**

```lm2
document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2379)

Источник: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149) · [pdfio-content.c:2380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2380) · [pdfio-content.c:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2381) · [pdfio-content.c:2382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2382)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageDictAddFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)


<a id="method-capi_a7de139d690938e1"></a>
## `pdfioPageDictAddImage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary страницы. |
| `name` | `const_char_ptr` | [in] Имя image. |
| `obj` | `@pdfio_obj_t` | [in] Image object. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioPageDictAddImage`](../document.lm2#L100655):**

```lm2
document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-content.c:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2422)

Источник: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150) · [pdfio-content.c:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2423) · [pdfio-content.c:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2424) · [pdfio-content.c:2425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2425)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageDictAddImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)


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

**Форма вызова [`pdfioPageGetNumStreams`](../document.lm2#L102350):**

```lm2
document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-page.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-141)

Источник: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241) · [pdfio-page.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L142)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageGetNumStreams](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)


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

**Форма вызова [`pdfioPageOpenStream`](../document.lm2#L101243):**

```lm2
document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-page.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-162)

Источник: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242) · [pdfio-page.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L165) · [pdfio-page.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L164) · [pdfio-page.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L163)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)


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

**Форма вызова [`pdfioStreamClose`](../document.lm2#L102410):**

```lm2
document\pdf\pdfio\pdfioStreamClose(input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-28)

Источник: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)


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

**Форма вызова [`pdfioStreamConsume`](../document.lm2#L101862):**

```lm2
document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

Источник: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245) · [pdfio-stream.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L348) · [pdfio-stream.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L347)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamConsume](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)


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

**Форма вызова [`pdfioStreamGetToken`](../document.lm2#L101850):**

```lm2
document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-395)

Источник: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246) · [pdfio-stream.c:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L397) · [pdfio-stream.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L398) · [pdfio-stream.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamGetToken](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)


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

**Форма вызова [`pdfioStreamPeek`](../document.lm2#L101829):**

```lm2
document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

Источник: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247) · [pdfio-stream.c:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L662) · [pdfio-stream.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L663) · [pdfio-stream.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L661)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPeek](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)


<a id="method-capi_fe9c9099165e144e"></a>
## `pdfioStreamPrintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `format` | `const_char_ptr` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова `pdfioStreamPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-stream.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-712)

Источник: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248) · [pdfio-stream.c:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L714) · [pdfio-stream.c:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L713) · [pdfio-stream.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L715)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPrintf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)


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

**Форма вызова [`pdfioStreamPutChar`](../document.lm2#L101705):**

```lm2
document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

Источник: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249) · [pdfio-stream.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L741) · [pdfio-stream.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L740)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPutChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)


<a id="method-capi_be635a34b8fe5100"></a>
## `pdfioStreamPuts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `s` | `const_char_ptr` | [in] Literal string. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamPuts`](../document.lm2#L101272):**

```lm2
document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

Источник: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250) · [pdfio-stream.c:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L761) · [pdfio-stream.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L760)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPuts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)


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

**Форма вызова [`pdfioStreamRead`](../document.lm2#L101836):**

```lm2
document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-780)

Источник: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251) · [pdfio-stream.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L782) · [pdfio-stream.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L783) · [pdfio-stream.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L781)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamRead](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)


<a id="method-capi_b62dbe94266a35d7"></a>
## `pdfioStreamWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream. |
| `buffer` | `const_void_ptr` | [in] Данные для записи. |
| `bytes` | `size_t` | [in] Число bytes для записи. |

**Тип результата LMX:** `native_bool`.

```c
extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Нативный результат:** `bool`.

**Форма вызова [`pdfioStreamWrite`](../document.lm2#L101335):**

```lm2
document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-stream.c:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-846)

Источник: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252) · [pdfio-stream.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L848) · [pdfio-stream.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L849) · [pdfio-stream.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L847)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamWrite](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)


<a id="method-capi_8f39231666704616"></a>
## `pdfioStringCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `s` | `const_char_ptr` | [in] Nul-terminated string. |

**Тип результата LMX:** `@char`.

```c
extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Нативный результат:** `char *`.

**Форма вызова [`pdfioStringCreate`](../document.lm2#L100764):**

```lm2
document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pdfio-string.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-717)

Источник: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254) · [pdfio-string.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L718) · [pdfio-string.c:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L719)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStringCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)


<a id="method-capi_c9bc6f4ed40c468d"></a>
## `pdfioStringCreatef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file. |
| `format` | `const_char_ptr` | [in] Format string в стиле `printf`. |
| `varargs` | `[]lmx` | [in] Дополнительные arguments по необходимости. |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC
```

**Нативный результат:** `char *`.

**Форма вызова `pdfioStringCreatef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pdfio-string.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-793)

Источник: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255) · [pdfio-string.c:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L795) · [pdfio-string.c:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L794) · [pdfio-string.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L796)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStringCreatef](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)


<a id="method-capi_7cc0b7c7aa248637"></a>
## `ttfCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | [in] Имя файла. |
| `idx` | `size_t` | [in] Номер создаваемого font в collection, начиная с 0. |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback либо `NULL` для записи в stderr. |
| `err_data` | `@` | [in] Данные для error callback. |

**Тип результата LMX:** `@ttf_t`.

```c
extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

function...

**Нативный результат:** `ttf_t *`.

**Форма вызова [`ttfCreate`](../document.lm2#L100138):**

```lm2
document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342)

Источник: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83) · [ttf.c:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L344) · [ttf.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L345) · [ttf.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L342) · [ttf.c:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L343)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)


<a id="method-capi_ca483cd1b5c50341"></a>
## `ttfCreateData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | [in] Buffer. |
| `data_size` | `size_t` | [in] Размер buffer в bytes. |
| `idx` | `size_t` | [in] Номер создаваемого font в collection, начиная с 0. |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback либо `NULL` для записи в stderr. |
| `err_data` | `@` | [in] Данные для error callback. |

**Тип результата LMX:** `@ttf_t`.

```c
extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Нативный результат:** `ttf_t *`.

**Форма вызова [`ttfCreateData`](../document.lm2#L100156):**

```lm2
document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

Источник: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84) · [ttf.c:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L390) · [ttf.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L391) · [ttf.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L393) · [ttf.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L394) · [ttf.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfCreateData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)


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

**Форма вызова [`ttfDelete`](../document.lm2#L102531):**

```lm2
document\pdf\pdfio\ttfDelete(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-415)

Источник: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfDelete](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)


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

**Форма вызова [`ttfGetAscent`](../document.lm2#L102453):**

```lm2
document\pdf\pdfio\ttfGetAscent(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-452)

Источник: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetAscent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)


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

**Форма вызова [`ttfGetBounds`](../document.lm2#L101914):**

```lm2
document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

Источник: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87) · [ttf.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L468) · [ttf.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetBounds](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)


<a id="method-capi_76b2cc8cc8b4439f"></a>
## `ttfGetCMap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |
| `num_cmap` | `@size_t` | [out] Число entries в table. |

**Тип результата LMX:** `const_int_ptr`.

```c
extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )
```

**Нативный результат:** `const int *`.

**Форма вызова [`ttfGetCMap`](../document.lm2#L101902):**

```lm2
document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

Источник: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88) · [ttf.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L504) · [ttf.c:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetCMap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)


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

**Форма вызова [`ttfGetCapHeight`](../document.lm2#L102458):**

```lm2
document\pdf\pdfio\ttfGetCapHeight(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-493)

Источник: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetCapHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)


<a id="method-capi_913a7cbf7661a70c"></a>
## `ttfGetCopyright`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * ttfGetCopyright ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetCopyright`](../document.lm2#L102420):**

```lm2
document\pdf\pdfio\ttfGetCopyright(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-526)

Источник: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetCopyright](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)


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

**Форма вызова [`ttfGetDescent`](../document.lm2#L102463):**

```lm2
document\pdf\pdfio\ttfGetDescent(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-537)

Источник: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetDescent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)


<a id="method-capi_486997861e5fab56"></a>
## `ttfGetExtents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |
| `size` | `float` | [in] Размер font. |
| `s` | `const_char_ptr` | [in] String. |
| `extents` | `@ttf_rect_t` | [out] Границы string. |

**Тип результата LMX:** `@ttf_rect_t`.

```c
extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )
```

**Нативный результат:** `ttf_rect_t *`.

**Форма вызова [`ttfGetExtents`](../document.lm2#L101878):**

```lm2
document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-554)

Источник: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92) · [ttf.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L558) · [ttf.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L555) · [ttf.c:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L557) · [ttf.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L556)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetExtents](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)


<a id="method-capi_757474180b249c6d"></a>
## `ttfGetFamily`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * ttfGetFamily ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetFamily`](../document.lm2#L102425):**

```lm2
document\pdf\pdfio\ttfGetFamily(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-650)

Источник: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetFamily](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)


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

**Форма вызова [`ttfGetItalicAngle`](../document.lm2#L102444):**

```lm2
document\pdf\pdfio\ttfGetItalicAngle(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-661)

Источник: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetItalicAngle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)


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

**Форма вызова [`ttfGetMaxChar`](../document.lm2#L102468):**

```lm2
document\pdf\pdfio\ttfGetMaxChar(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-672)

Источник: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetMaxChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)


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

**Форма вызова [`ttfGetMinChar`](../document.lm2#L102473):**

```lm2
document\pdf\pdfio\ttfGetMinChar(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-683)

Источник: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetMinChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)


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

**Форма вызова [`ttfGetNumFonts`](../document.lm2#L102496):**

```lm2
document\pdf\pdfio\ttfGetNumFonts(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-694)

Источник: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetNumFonts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)


<a id="method-capi_0fc0d18ddc682644"></a>
## `ttfGetPostScriptName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | [in] Font. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * ttfGetPostScriptName ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetPostScriptName`](../document.lm2#L102430):**

```lm2
document\pdf\pdfio\ttfGetPostScriptName(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-705)

Источник: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98) · [ttf.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetPostScriptName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)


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

**Форма вызова [`ttfGetStretch`](../document.lm2#L102505):**

```lm2
document\pdf\pdfio\ttfGetStretch(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-717)

Источник: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetStretch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)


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

**Форма вызова [`ttfGetStyle`](../document.lm2#L102514):**

```lm2
document\pdf\pdfio\ttfGetStyle(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-728)

Источник: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetStyle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)


<a id="method-capi_fe09e61d9d12d481"></a>
## `ttfGetVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@ttf_t` | Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках. † |

**Тип результата LMX:** `const_char_ptr`.

```c
extern const char * ttfGetVersion ( ttf_t * font )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ttfGetVersion`](../document.lm2#L102435):**

```lm2
document\pdf\pdfio\ttfGetVersion(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-739)

Источник: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)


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

**Форма вызова [`ttfGetWeight`](../document.lm2#L102523):**

```lm2
document\pdf\pdfio\ttfGetWeight(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-750)

Источник: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetWeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)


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

**Форма вызова [`ttfGetWidth`](../document.lm2#L101890):**

```lm2
document\pdf\pdfio\ttfGetWidth(input_font input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

Источник: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102) · [ttf.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L762) · [ttf.c:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L761)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)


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

**Форма вызова [`ttfGetXHeight`](../document.lm2#L102478):**

```lm2
document\pdf\pdfio\ttfGetXHeight(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-785)

Источник: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetXHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)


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

**Форма вызова [`ttfIsFixedPitch`](../document.lm2#L102487):**

```lm2
document\pdf\pdfio\ttfIsFixedPitch(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ttf.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-796)

Источник: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfIsFixedPitch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)
