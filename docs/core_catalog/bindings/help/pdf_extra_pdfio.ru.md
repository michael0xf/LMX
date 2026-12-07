# pdf_extra:pdfio — справка по методам

Закреплённая версия исходников: `1.6.6`. Лицензия: Apache-2.0 с необязательными исключениями; уведомления для встроенных MD5 (в стиле Zlib) и SHA-256 (BSD-3-Clause); данные ICC под CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_1b3155b96ef3418e"></a>
## `pdfioArrayAppendArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `pdfio_array_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC
```

function...

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendArray(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)


<a id="method-capi_a3a65ca1df58d5a9"></a>
## `pdfioArrayAppendBinary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `const unsigned char *` | Параметр исходного C-объявления. |
| `valuelen` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendBinary(a := input_a; value := input_value; valuelen := input_valuelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f12ec090c48c204c"></a>
## `pdfioArrayAppendBoolean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `bool` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendBoolean ( pdfio_array_t * a , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendBoolean(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49584214d88253d8"></a>
## `pdfioArrayAppendDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `time_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendDate ( pdfio_array_t * a , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendDate(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e09a975179ac17a8"></a>
## `pdfioArrayAppendDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendDict ( pdfio_array_t * a , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendDict(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13175d3256cdc4bb"></a>
## `pdfioArrayAppendName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendName(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e52d5a6fcb4db201"></a>
## `pdfioArrayAppendNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendNumber ( pdfio_array_t * a , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendNumber(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0659fad67cedef73"></a>
## `pdfioArrayAppendObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendObj ( pdfio_array_t * a , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendObj(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d88155222432ef01"></a>
## `pdfioArrayAppendString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayAppendString(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b6df76da86683ba"></a>
## `pdfioArrayCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCopy ( pdfio_file_t * pdf , pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCopy(pdf := input_pdf; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a9d87dfcc2ecb2b"></a>
## `pdfioArrayCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCreate(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a19a7e1fd01e939"></a>
## `pdfioArrayCreateColorFromICCObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `icc_object` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC
```

function...

function цветового array...

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(pdf := input_pdf; icc_object := input_icc_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)


<a id="method-capi_0cc06e5fcf141931"></a>
## `pdfioArrayCreateColorFromMatrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |
| `gamma` | `double` | Параметр исходного C-объявления. |
| `matrix` | `const double [ 3 ] [ 3 ]` | Параметр исходного C-объявления. |
| `white_point` | `const double [ 3 ]` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(pdf := input_pdf; num_colors := input_num_colors; gamma := input_gamma; matrix := input_matrix; white_point := input_white_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8c292ef14facb46"></a>
## `pdfioArrayCreateColorFromPalette`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |
| `colors` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPalette(pdf := input_pdf; num_colors := input_num_colors; colors := input_colors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0d0ef9dd3498f50"></a>
## `pdfioArrayCreateColorFromPrimaries`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |
| `gamma` | `double` | Параметр исходного C-объявления. |
| `wx` | `double` | Параметр исходного C-объявления. |
| `wy` | `double` | Параметр исходного C-объявления. |
| `rx` | `double` | Параметр исходного C-объявления. |
| `ry` | `double` | Параметр исходного C-объявления. |
| `gx` | `double` | Параметр исходного C-объявления. |
| `gy` | `double` | Параметр исходного C-объявления. |
| `bx` | `double` | Параметр исходного C-объявления. |
| `by` | `double` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPrimaries ( pdfio_file_t * pdf , size_t num_colors , double gamma , double wx , double wy , double rx , double ry , double gx , double gy , double bx , double by ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(pdf := input_pdf; num_colors := input_num_colors; gamma := input_gamma; wx := input_wx; wy := input_wy; rx := input_rx; ry := input_ry; gx := input_gx; gy := input_gy; bx := input_bx; by := input_by)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b18764a8e7aae02e"></a>
## `pdfioArrayCreateColorFromStandard`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |
| `cs` | `pdfio_cs_t` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromStandard ( pdfio_file_t * pdf , size_t num_colors , pdfio_cs_t cs )
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromStandard(pdf := input_pdf; num_colors := input_num_colors; cs := input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed3b6f95970ba498"></a>
## `pdfioArrayGetArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioArrayGetArray ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetArray(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4c001a8b27eb874"></a>
## `pdfioArrayGetBinary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |
| `length` | `size_t *` | Параметр исходного C-объявления. |

```c
extern unsigned char * pdfioArrayGetBinary ( pdfio_array_t * a , size_t n , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetBinary(a := input_a; n := input_n; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_855bfcc9408afd67"></a>
## `pdfioArrayGetBoolean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayGetBoolean ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetBoolean(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba3175cdd74c1cd2"></a>
## `pdfioArrayGetDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern time_t pdfioArrayGetDate ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetDate(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0013afe182a653e5"></a>
## `pdfioArrayGetDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_dict_t * pdfioArrayGetDict ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetDict(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b42190da4c35685d"></a>
## `pdfioArrayGetName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetName(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_644109ee9227e8f5"></a>
## `pdfioArrayGetNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern double pdfioArrayGetNumber ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetNumber(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a377cfc177162a5"></a>
## `pdfioArrayGetObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioArrayGetObj ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetObj(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98004f45defe6c26"></a>
## `pdfioArrayGetSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioArrayGetSize ( pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetSize(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad8f8df992374a2f"></a>
## `pdfioArrayGetString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetString(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a762650a2955b6b"></a>
## `pdfioArrayGetType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_valtype_t pdfioArrayGetType ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayGetType(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d8fa98a07dbc8d8"></a>
## `pdfioArrayRemove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioArrayRemove ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioArrayRemove(a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe05d65dab9bdebe"></a>
## `pdfioContentBeginMarked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `tag` | `const char *` | Параметр исходного C-объявления. |
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

PDF function рисования контента...

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentBeginMarked(st := input_st; tag := input_tag; dict := input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)


<a id="method-capi_736ccbbdc5748892"></a>
## `pdfioContentClip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `even_odd` | `bool` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentClip ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentClip(st := input_st; even_odd := input_even_odd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f804db2d77f5232a"></a>
## `pdfioContentDrawImage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `w` | `double` | Параметр исходного C-объявления. |
| `h` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentDrawImage(st := input_st; name := input_name; x := input_x; y := input_y; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2931cb3a9b38fa9b"></a>
## `pdfioContentEndMarked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentEndMarked ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentEndMarked(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62290b2cd4956539"></a>
## `pdfioContentFill`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `even_odd` | `bool` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentFill ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentFill(st := input_st; even_odd := input_even_odd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a825eddf831991a"></a>
## `pdfioContentFillAndStroke`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `even_odd` | `bool` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentFillAndStroke ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentFillAndStroke(st := input_st; even_odd := input_even_odd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e76f9d4d5575d852"></a>
## `pdfioContentMatrixConcat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `m` | `pdfio_matrix_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentMatrixConcat ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentMatrixConcat(st := input_st; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2403ecd85f2ab93d"></a>
## `pdfioContentMatrixRotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `degrees` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentMatrixRotate ( pdfio_stream_t * st , double degrees ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentMatrixRotate(st := input_st; degrees := input_degrees)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a35cc59cd2011c96"></a>
## `pdfioContentMatrixScale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `sx` | `double` | Параметр исходного C-объявления. |
| `sy` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentMatrixScale ( pdfio_stream_t * st , double sx , double sy ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentMatrixScale(st := input_st; sx := input_sx; sy := input_sy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3e2895601f52d91"></a>
## `pdfioContentMatrixTranslate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `tx` | `double` | Параметр исходного C-объявления. |
| `ty` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentMatrixTranslate ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentMatrixTranslate(st := input_st; tx := input_tx; ty := input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b074edc7cba1d7b"></a>
## `pdfioContentPathClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathClose(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2400790a543ab6c5"></a>
## `pdfioContentPathCurve`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `x1` | `double` | Параметр исходного C-объявления. |
| `y1` | `double` | Параметр исходного C-объявления. |
| `x2` | `double` | Параметр исходного C-объявления. |
| `y2` | `double` | Параметр исходного C-объявления. |
| `x3` | `double` | Параметр исходного C-объявления. |
| `y3` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathCurve ( pdfio_stream_t * st , double x1 , double y1 , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathCurve(st := input_st; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05c139fa17f813f9"></a>
## `pdfioContentPathCurve13`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `x1` | `double` | Параметр исходного C-объявления. |
| `y1` | `double` | Параметр исходного C-объявления. |
| `x3` | `double` | Параметр исходного C-объявления. |
| `y3` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathCurve13 ( pdfio_stream_t * st , double x1 , double y1 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathCurve13(st := input_st; x1 := input_x1; y1 := input_y1; x3 := input_x3; y3 := input_y3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59db04057fa6c94d"></a>
## `pdfioContentPathCurve23`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `x2` | `double` | Параметр исходного C-объявления. |
| `y2` | `double` | Параметр исходного C-объявления. |
| `x3` | `double` | Параметр исходного C-объявления. |
| `y3` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathCurve23 ( pdfio_stream_t * st , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathCurve23(st := input_st; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_142547a1f5f81c48"></a>
## `pdfioContentPathEnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathEnd(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dc1da7d167950b7"></a>
## `pdfioContentPathLineTo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathLineTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathLineTo(st := input_st; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7151ed5598ab2762"></a>
## `pdfioContentPathMoveTo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathMoveTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathMoveTo(st := input_st; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21145a614bd24101"></a>
## `pdfioContentPathRect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `x` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `width` | `double` | Параметр исходного C-объявления. |
| `height` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentPathRect ( pdfio_stream_t * st , double x , double y , double width , double height ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentPathRect(st := input_st; x := input_x; y := input_y; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b98461d5b6852b6d"></a>
## `pdfioContentRestore`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentRestore ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentRestore(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f83d7353c43eb0f"></a>
## `pdfioContentSave`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSave ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSave(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69971e4747beb8d0"></a>
## `pdfioContentSetDashPattern`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `phase` | `double` | Параметр исходного C-объявления. |
| `on` | `double` | Параметр исходного C-объявления. |
| `off` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetDashPattern ( pdfio_stream_t * st , double phase , double on , double off ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetDashPattern(st := input_st; phase := input_phase; on := input_on; off := input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f23cadd76c510abc"></a>
## `pdfioContentSetFillColorDeviceCMYK`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `m` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `k` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFillColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(st := input_st; c := input_c; m := input_m; y := input_y; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c45572c435e16bc"></a>
## `pdfioContentSetFillColorDeviceGray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFillColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(st := input_st; g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0941b04df0008f97"></a>
## `pdfioContentSetFillColorDeviceRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFillColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3617514c1a1f72d2"></a>
## `pdfioContentSetFillColorGray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFillColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorGray(st := input_st; g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fa5184ba3e03fa0"></a>
## `pdfioContentSetFillColorRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFillColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14e2a08904d3f6f9"></a>
## `pdfioContentSetFillColorSpace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorSpace(st := input_st; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_717bc506cd33f850"></a>
## `pdfioContentSetFlatness`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `f` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetFlatness ( pdfio_stream_t * st , double f ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetFlatness(st := input_st; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1aa5ddfe4ff2e85"></a>
## `pdfioContentSetLineCap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `lc` | `pdfio_linecap_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetLineCap ( pdfio_stream_t * st , pdfio_linecap_t lc ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetLineCap(st := input_st; lc := input_lc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71e76462834d4d55"></a>
## `pdfioContentSetLineJoin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `lj` | `pdfio_linejoin_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetLineJoin ( pdfio_stream_t * st , pdfio_linejoin_t lj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetLineJoin(st := input_st; lj := input_lj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb2a06a86ad24845"></a>
## `pdfioContentSetLineWidth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `width` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetLineWidth ( pdfio_stream_t * st , double width ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetLineWidth(st := input_st; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dbd35187854ac98"></a>
## `pdfioContentSetMiterLimit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `limit` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetMiterLimit ( pdfio_stream_t * st , double limit ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetMiterLimit(st := input_st; limit := input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_326b2d5f095e7a9d"></a>
## `pdfioContentSetStrokeColorDeviceCMYK`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `m` | `double` | Параметр исходного C-объявления. |
| `y` | `double` | Параметр исходного C-объявления. |
| `k` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetStrokeColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(st := input_st; c := input_c; m := input_m; y := input_y; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8edeff5831e9d58b"></a>
## `pdfioContentSetStrokeColorDeviceGray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetStrokeColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(st := input_st; g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_453b81892e90f9cf"></a>
## `pdfioContentSetStrokeColorDeviceRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetStrokeColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e84516cba91447b"></a>
## `pdfioContentSetStrokeColorGray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetStrokeColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorGray(st := input_st; g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4ab5b17c9b3613d"></a>
## `pdfioContentSetStrokeColorRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `r` | `double` | Параметр исходного C-объявления. |
| `g` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetStrokeColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe6fac3cc55937cb"></a>
## `pdfioContentSetStrokeColorSpace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorSpace(st := input_st; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6401884f7c91839b"></a>
## `pdfioContentSetTextCharacterSpacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `spacing` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextCharacterSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(st := input_st; spacing := input_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03b7d4f811c0fc36"></a>
## `pdfioContentSetTextFont`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `size` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextFont(st := input_st; name := input_name; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29f7c0baad9d8d47"></a>
## `pdfioContentSetTextLeading`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `leading` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextLeading ( pdfio_stream_t * st , double leading ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextLeading(st := input_st; leading := input_leading)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4da7e77588c4850a"></a>
## `pdfioContentSetTextMatrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `m` | `pdfio_matrix_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextMatrix ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextMatrix(st := input_st; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f51cac8b6bee61d"></a>
## `pdfioContentSetTextRenderingMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `mode` | `pdfio_textrendering_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextRenderingMode ( pdfio_stream_t * st , pdfio_textrendering_t mode ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextRenderingMode(st := input_st; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50dd6ba19cf64f1c"></a>
## `pdfioContentSetTextRise`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `rise` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextRise ( pdfio_stream_t * st , double rise ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextRise(st := input_st; rise := input_rise)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_27099eb5337c6964"></a>
## `pdfioContentSetTextWordSpacing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `spacing` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextWordSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextWordSpacing(st := input_st; spacing := input_spacing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ba44347923507e0"></a>
## `pdfioContentSetTextXScaling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `percent` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentSetTextXScaling ( pdfio_stream_t * st , double percent ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentSetTextXScaling(st := input_st; percent := input_percent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67d88a5d3f4d66eb"></a>
## `pdfioContentStroke`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentStroke ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentStroke(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd3e56e483ff65c1"></a>
## `pdfioContentTextBegin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextBegin ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextBegin(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08756c8eda5dfd77"></a>
## `pdfioContentTextEnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextEnd(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c49212f4010fba2"></a>
## `pdfioContentTextMeasure`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `pdfio_obj_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `size` | `double` | Параметр исходного C-объявления. |

```c
extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextMeasure(font := input_font; s := input_s; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a9729c147729077"></a>
## `pdfioContentTextMoveLine`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `tx` | `double` | Параметр исходного C-объявления. |
| `ty` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextMoveLine ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextMoveLine(st := input_st; tx := input_tx; ty := input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_103b6013ebcf958c"></a>
## `pdfioContentTextMoveTo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `tx` | `double` | Параметр исходного C-объявления. |
| `ty` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextMoveTo ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextMoveTo(st := input_st; tx := input_tx; ty := input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24b7490dcaf81833"></a>
## `pdfioContentTextNewLine`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextNewLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextNewLine(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_239f77af6a6b69bf"></a>
## `pdfioContentTextNewLineShow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `ws` | `double` | Параметр исходного C-объявления. |
| `cs` | `double` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextNewLineShow(st := input_st; ws := input_ws; cs := input_cs; unicode := input_unicode; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b95c2427c2d51dc"></a>
## `pdfioContentTextNewLineShowf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `ws` | `double` | Параметр исходного C-объявления. |
| `cs` | `double` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75cd13b37193d279"></a>
## `pdfioContentTextNextLine`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextNextLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextNextLine(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56b6686b30dd04be"></a>
## `pdfioContentTextShow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextShow(st := input_st; unicode := input_unicode; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55c177b6b7717180"></a>
## `pdfioContentTextShowJustified`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |
| `num_fragments` | `size_t` | Параметр исходного C-объявления. |
| `offsets` | `const double *` | Параметр исходного C-объявления. |
| `fragments` | `const char * const *` | Параметр исходного C-объявления. |

```c
extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioContentTextShowJustified(st := input_st; unicode := input_unicode; num_fragments := input_num_fragments; offsets := input_offsets; fragments := input_fragments)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65eedb18d8721ca4"></a>
## `pdfioContentTextShowf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcea4bff082ebb68"></a>
## `pdfioDictClear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictClear(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28f401304fa125cf"></a>
## `pdfioDictCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_dict_t * pdfioDictCopy ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictCopy(pdf := input_pdf; dict := input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5966116ce8840a5"></a>
## `pdfioDictCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_dict_t * pdfioDictCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictCreate(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5311a9a5e732262c"></a>
## `pdfioDictGetArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetArray(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff0235f42d6affb6"></a>
## `pdfioDictGetBinary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `length` | `size_t *` | Параметр исходного C-объявления. |

```c
extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetBinary(dict := input_dict; key := input_key; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e68e57ff023da41"></a>
## `pdfioDictGetBoolean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetBoolean(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a413c6aa81077318"></a>
## `pdfioDictGetDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetDate(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e2523a00a02bf11"></a>
## `pdfioDictGetDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetDict(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f28308c4830d8da"></a>
## `pdfioDictGetKey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetKey(dict := input_dict; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33a23cff58521e3b"></a>
## `pdfioDictGetName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetName(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a874837a6573db7"></a>
## `pdfioDictGetNumPairs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioDictGetNumPairs ( pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetNumPairs(dict := input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e689e203ad953e3d"></a>
## `pdfioDictGetNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetNumber(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d1da5fc2af4030c"></a>
## `pdfioDictGetObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetObj(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_01ea15476b91ddce"></a>
## `pdfioDictGetRect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `rect` | `pdfio_rect_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_rect_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetRect(dict := input_dict; key := input_key; rect := input_rect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_450b4d135b979dfd"></a>
## `pdfioDictGetString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetString(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9495b9dd0e11908c"></a>
## `pdfioDictGetType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictGetType(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4de7bb3787b64e7"></a>
## `pdfioDictIterateKeys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `cb` | `pdfio_dict_cb_t` | Параметр исходного C-объявления. |
| `cb_data` | `void *` | Параметр исходного C-объявления. |

```c
extern void pdfioDictIterateKeys ( pdfio_dict_t * dict , pdfio_dict_cb_t cb , void * cb_data ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictIterateKeys(dict := input_dict; cb := input_cb; cb_data := input_cb_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de0f585b6029b62d"></a>
## `pdfioDictSetArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `pdfio_array_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetArray(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abd578f3f8cadc6d"></a>
## `pdfioDictSetBinary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `const unsigned char *` | Параметр исходного C-объявления. |
| `valuelen` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetBinary(dict := input_dict; key := input_key; value := input_value; valuelen := input_valuelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75c769e441c49f6c"></a>
## `pdfioDictSetBoolean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `bool` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetBoolean(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e794d9a2ffe9cea6"></a>
## `pdfioDictSetDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `time_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetDate(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc5e5c51091c2976"></a>
## `pdfioDictSetDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetDict(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6c7b222bb8f3fab"></a>
## `pdfioDictSetName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetName(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33fedf66778837c9"></a>
## `pdfioDictSetNull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetNull(dict := input_dict; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a592f32ef6534d33"></a>
## `pdfioDictSetNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `double` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetNumber(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cebb6605eb8c13ba"></a>
## `pdfioDictSetObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetObj(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6091de99c0c3604e"></a>
## `pdfioDictSetRect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `pdfio_rect_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetRect(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ca0e8a64b666478"></a>
## `pdfioDictSetString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioDictSetString(dict := input_dict; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ded590aebc08b0b"></a>
## `pdfioDictSetStringf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `key` | `const char *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7079aad292a6be4e"></a>
## `pdfioFileAddOutputIntent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `subtype` | `const char *` | Параметр исходного C-объявления. |
| `condition` | `const char *` | Параметр исходного C-объявления. |
| `cond_id` | `const char *` | Параметр исходного C-объявления. |
| `reg_name` | `const char *` | Параметр исходного C-объявления. |
| `info` | `const char *` | Параметр исходного C-объявления. |
| `profile` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC
```

Ресурсные помощники...

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileAddOutputIntent(pdf := input_pdf; subtype := input_subtype; condition := input_condition; cond_id := input_cond_id; reg_name := input_reg_name; info := input_info; profile := input_profile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)


<a id="method-capi_8c7d83320cc8b4b1"></a>
## `pdfioFileClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioFileClose ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileClose(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bd08d6935a5b5fe"></a>
## `pdfioFileCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `version` | `const char *` | Параметр исходного C-объявления. |
| `media_box` | `pdfio_rect_t *` | Параметр исходного C-объявления. |
| `crop_box` | `pdfio_rect_t *` | Параметр исходного C-объявления. |
| `error_cb` | `pdfio_error_cb_t` | Параметр исходного C-объявления. |
| `error_data` | `void *` | Параметр исходного C-объявления. |

```c
extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreate(filename := input_filename; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83678cc67e2bdbe3"></a>
## `pdfioFileCreateArrayObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `array` | `pdfio_array_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateArrayObj ( pdfio_file_t * pdf , pdfio_array_t * array ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateArrayObj(pdf := input_pdf; array := input_array)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8970ad8773ffa630"></a>
## `pdfioFileCreateFontObjFromBase`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromBase(pdf := input_pdf; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62d9dbc86026d62f"></a>
## `pdfioFileCreateFontObjFromData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `datasize` | `size_t` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromData(pdf := input_pdf; data := input_data; datasize := input_datasize; unicode := input_unicode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_541b7818418f4d20"></a>
## `pdfioFileCreateFontObjFromFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `unicode` | `bool` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromFile(pdf := input_pdf; filename := input_filename; unicode := input_unicode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9660ffe5004b27a6"></a>
## `pdfioFileCreateICCObjFromData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `datalen` | `size_t` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromData(pdf := input_pdf; data := input_data; datalen := input_datalen; num_colors := input_num_colors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_732da73ede054eeb"></a>
## `pdfioFileCreateICCObjFromFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromFile(pdf := input_pdf; filename := input_filename; num_colors := input_num_colors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcd8ecace4475d34"></a>
## `pdfioFileCreateImageObjFromData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `width` | `size_t` | Параметр исходного C-объявления. |
| `height` | `size_t` | Параметр исходного C-объявления. |
| `num_colors` | `size_t` | Параметр исходного C-объявления. |
| `color_data` | `pdfio_array_t *` | Параметр исходного C-объявления. |
| `alpha` | `bool` | Параметр исходного C-объявления. |
| `interpolate` | `bool` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t width , size_t height , size_t num_colors , pdfio_array_t * color_data , bool alpha , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromData(pdf := input_pdf; data := input_data; width := input_width; height := input_height; num_colors := input_num_colors; color_data := input_color_data; alpha := input_alpha; interpolate := input_interpolate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a680ea7c40fe031f"></a>
## `pdfioFileCreateImageObjFromFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `interpolate` | `bool` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromFile(pdf := input_pdf; filename := input_filename; interpolate := input_interpolate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0a89d4f8e4e2c25"></a>
## `pdfioFileCreateNameObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateNameObj(pdf := input_pdf; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_537d048bcaa53a6a"></a>
## `pdfioFileCreateNumberObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `number` | `double` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateNumberObj ( pdfio_file_t * pdf , double number ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateNumberObj(pdf := input_pdf; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c92acc93ae015b4"></a>
## `pdfioFileCreateObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateObj ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateObj(pdf := input_pdf; dict := input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bccf6e25ad6ec03"></a>
## `pdfioFileCreateOutput`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output_cb` | `pdfio_output_cb_t` | Параметр исходного C-объявления. |
| `output_ctx` | `void *` | Параметр исходного C-объявления. |
| `version` | `const char *` | Параметр исходного C-объявления. |
| `media_box` | `pdfio_rect_t *` | Параметр исходного C-объявления. |
| `crop_box` | `pdfio_rect_t *` | Параметр исходного C-объявления. |
| `error_cb` | `pdfio_error_cb_t` | Параметр исходного C-объявления. |
| `error_data` | `void *` | Параметр исходного C-объявления. |

```c
extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateOutput(output_cb := input_output_cb; output_ctx := input_output_ctx; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74341e051cc26654"></a>
## `pdfioFileCreatePage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

**Native result:** `pdfio_stream_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreatePage(pdf := input_pdf; dict := input_dict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)


<a id="method-capi_abf103b33629f376"></a>
## `pdfioFileCreateStringObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateStringObj(pdf := input_pdf; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dca4b105afdc5e09"></a>
## `pdfioFileCreateTemporary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `bufsize` | `size_t` | Параметр исходного C-объявления. |
| `version` | `const char *` | Параметр исходного C-объявления. |
| `media_box` | `pdfio_rect_t *` | Параметр исходного C-объявления. |
| `crop_box` | `pdfio_rect_t *` | Параметр исходного C-объявления. |
| `error_cb` | `pdfio_error_cb_t` | Параметр исходного C-объявления. |
| `error_data` | `void *` | Параметр исходного C-объявления. |

```c
extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileCreateTemporary(buffer := input_buffer; bufsize := input_bufsize; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e47e272a28ab7f2e"></a>
## `pdfioFileFindObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `number` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileFindObj ( pdfio_file_t * pdf , size_t number ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileFindObj(pdf := input_pdf; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a617f56ae03191bc"></a>
## `pdfioFileGetAuthor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetAuthor(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49b3974d4832d03a"></a>
## `pdfioFileGetCatalog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_dict_t * pdfioFileGetCatalog ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetCatalog(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dda0ee773c21930c"></a>
## `pdfioFileGetCreationDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern time_t pdfioFileGetCreationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetCreationDate(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0baacf83b9eef2e2"></a>
## `pdfioFileGetCreator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetCreator(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81edc6144a9d8934"></a>
## `pdfioFileGetID`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioFileGetID ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetID(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_191cf252350cbe23"></a>
## `pdfioFileGetKeywords`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetKeywords(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a3154217aa0ede6"></a>
## `pdfioFileGetLanguage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetLanguage(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2625f64189c0220"></a>
## `pdfioFileGetModificationDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern time_t pdfioFileGetModificationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetModificationDate(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2d1e65c257cc68b"></a>
## `pdfioFileGetName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetName(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_322089d78a78cf0b"></a>
## `pdfioFileGetNumObjs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioFileGetNumObjs ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetNumObjs(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f84f2a6e707f7fe"></a>
## `pdfioFileGetNumPages`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioFileGetNumPages ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetNumPages(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32042c636a7f8331"></a>
## `pdfioFileGetObj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileGetObj ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetObj(pdf := input_pdf; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ab1f53e766b754d"></a>
## `pdfioFileGetPage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioFileGetPage ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetPage(pdf := input_pdf; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cf55b91a7bd2ac7"></a>
## `pdfioFileGetPermissions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `encryption` | `pdfio_encryption_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_permission_t pdfioFileGetPermissions ( pdfio_file_t * pdf , pdfio_encryption_t * encryption ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_permission_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetPermissions(pdf := input_pdf; encryption := input_encryption)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7dd830c197fdd13"></a>
## `pdfioFileGetProducer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetProducer(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc819fc664b890e8"></a>
## `pdfioFileGetSubject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetSubject(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a1d4e5bcf60b5e4"></a>
## `pdfioFileGetTitle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetTitle(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_091a2bb6edade493"></a>
## `pdfioFileGetVersion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileGetVersion(pdf := input_pdf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c0b0a11ed43c41b"></a>
## `pdfioFileOpen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `password_cb` | `pdfio_password_cb_t` | Параметр исходного C-объявления. |
| `password_data` | `void *` | Параметр исходного C-объявления. |
| `error_cb` | `pdfio_error_cb_t` | Параметр исходного C-объявления. |
| `error_data` | `void *` | Параметр исходного C-объявления. |

```c
extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileOpen(filename := input_filename; password_cb := input_password_cb; password_data := input_password_data; error_cb := input_error_cb; error_data := input_error_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03fd6e027cc3f3d9"></a>
## `pdfioFileSetAuthor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetAuthor(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5e47a2de78ce8d2"></a>
## `pdfioFileSetCreationDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `time_t` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetCreationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetCreationDate(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9f77c374fa85ccd"></a>
## `pdfioFileSetCreator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetCreator(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_568f9aab629f302c"></a>
## `pdfioFileSetKeywords`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetKeywords(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3d58a5d9e760e7e"></a>
## `pdfioFileSetLanguage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetLanguage(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e19fdbc3fba785f3"></a>
## `pdfioFileSetModificationDate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `time_t` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetModificationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetModificationDate(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8fa7890f1fc5060"></a>
## `pdfioFileSetPermissions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `permissions` | `pdfio_permission_t` | Параметр исходного C-объявления. |
| `encryption` | `pdfio_encryption_t` | Параметр исходного C-объявления. |
| `owner_password` | `const char *` | Параметр исходного C-объявления. |
| `user_password` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetPermissions(pdf := input_pdf; permissions := input_permissions; encryption := input_encryption; owner_password := input_owner_password; user_password := input_user_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a83dc8964710e454"></a>
## `pdfioFileSetSubject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetSubject(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0d9dd90df18127f"></a>
## `pdfioFileSetTitle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `value` | `const char *` | Параметр исходного C-объявления. |

```c
extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioFileSetTitle(pdf := input_pdf; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_663a1ea8da87e7af"></a>
## `pdfioImageGetBytesPerLine`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

Помощники object изображения...

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioImageGetBytesPerLine(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)


<a id="method-capi_e08c9a4261551b90"></a>
## `pdfioImageGetHeight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern double pdfioImageGetHeight ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioImageGetHeight(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8bfb63f2398818a"></a>
## `pdfioImageGetWidth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern double pdfioImageGetWidth ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioImageGetWidth(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34c9ef56968a2b02"></a>
## `pdfioObjClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioObjClose ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjClose(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7def77c0216898d"></a>
## `pdfioObjCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `srcobj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_obj_t * pdfioObjCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcobj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjCopy(pdf := input_pdf; srcobj := input_srcobj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a06f2cece8653a8"></a>
## `pdfioObjCreateStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |
| `compression` | `pdfio_filter_t` | Параметр исходного C-объявления. |

```c
extern pdfio_stream_t * pdfioObjCreateStream ( pdfio_obj_t * obj , pdfio_filter_t compression ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjCreateStream(obj := input_obj; compression := input_compression)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1d8f3725e17f6ff"></a>
## `pdfioObjGetArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_array_t * pdfioObjGetArray ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetArray(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_58d42c4a492e5772"></a>
## `pdfioObjGetDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern pdfio_dict_t * pdfioObjGetDict ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetDict(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0181f98d2d295c21"></a>
## `pdfioObjGetGeneration`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern unsigned short pdfioObjGetGeneration ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `unsigned short`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetGeneration(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b90ea813a21b7f01"></a>
## `pdfioObjGetLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioObjGetLength ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetLength(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53ab49c41b1c5ba9"></a>
## `pdfioObjGetName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetName(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6656f1208ec031d1"></a>
## `pdfioObjGetNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioObjGetNumber ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetNumber(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_347c30898d7522d0"></a>
## `pdfioObjGetSubtype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetSubtype(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_407e8f1f96cca2c1"></a>
## `pdfioObjGetType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjGetType(obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c66df76a41024d38"></a>
## `pdfioObjOpenStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |
| `decode` | `bool` | Параметр исходного C-объявления. |

```c
extern pdfio_stream_t * pdfioObjOpenStream ( pdfio_obj_t * obj , bool decode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioObjOpenStream(obj := input_obj; decode := input_decode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3083fee127addc05"></a>
## `pdfioPageCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `srcpage` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioPageCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcpage ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioPageCopy(pdf := input_pdf; srcpage := input_srcpage)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0636184d04090281"></a>
## `pdfioPageDictAddColorSpace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `data` | `pdfio_array_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC
```

Помощники по словарям страниц...

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioPageDictAddColorSpace(dict := input_dict; name := input_name; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)


<a id="method-capi_594e29f8a624b1d9"></a>
## `pdfioPageDictAddFont`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioPageDictAddFont(dict := input_dict; name := input_name; obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7de139d690938e1"></a>
## `pdfioPageDictAddImage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `obj` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioPageDictAddImage(dict := input_dict; name := input_name; obj := input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e072020267469b5"></a>
## `pdfioPageGetNumStreams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `page` | `pdfio_obj_t *` | Параметр исходного C-объявления. |

```c
extern size_t pdfioPageGetNumStreams ( pdfio_obj_t * page ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioPageGetNumStreams(page := input_page)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efb75499db865525"></a>
## `pdfioPageOpenStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `page` | `pdfio_obj_t *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |
| `decode` | `bool` | Параметр исходного C-объявления. |

```c
extern pdfio_stream_t * pdfioPageOpenStream ( pdfio_obj_t * page , size_t n , bool decode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioPageOpenStream(page := input_page; n := input_n; decode := input_decode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b25329a67df41f71"></a>
## `pdfioStreamClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |

```c
extern bool pdfioStreamClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamClose(st := input_st)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73b1d76620870f54"></a>
## `pdfioStreamConsume`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioStreamConsume ( pdfio_stream_t * st , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamConsume(st := input_st; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2721e1c2d10c5d6"></a>
## `pdfioStreamGetToken`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `bufsize` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioStreamGetToken ( pdfio_stream_t * st , char * buffer , size_t bufsize ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamGetToken(st := input_st; buffer := input_buffer; bufsize := input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1b50d6a0e77034a"></a>
## `pdfioStreamPeek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
extern ssize_t pdfioStreamPeek ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamPeek(st := input_st; buffer := input_buffer; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe9c9099165e144e"></a>
## `pdfioStreamPrintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9577cb75de8d6e2a"></a>
## `pdfioStreamPutChar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `ch` | `int` | Параметр исходного C-объявления. |

```c
extern bool pdfioStreamPutChar ( pdfio_stream_t * st , int ch ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamPutChar(st := input_st; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be635a34b8fe5100"></a>
## `pdfioStreamPuts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamPuts(st := input_st; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37f9b05a7022d43a"></a>
## `pdfioStreamRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
extern ssize_t pdfioStreamRead ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamRead(st := input_st; buffer := input_buffer; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b62dbe94266a35d7"></a>
## `pdfioStreamWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `st` | `pdfio_stream_t *` | Параметр исходного C-объявления. |
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStreamWrite(st := input_st; buffer := input_buffer; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f39231666704616"></a>
## `pdfioStringCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\pdfioStringCreate(pdf := input_pdf; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9bc6f4ed40c468d"></a>
## `pdfioStringCreatef`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cc0b7c7aa248637"></a>
## `ttfCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `idx` | `size_t` | Параметр исходного C-объявления. |
| `err_cb` | `ttf_err_cb_t` | Параметр исходного C-объявления. |
| `err_data` | `void *` | Параметр исходного C-объявления. |

```c
extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

function...

**Native result:** `ttf_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfCreate(filename := input_filename; idx := input_idx; err_cb := input_err_cb; err_data := input_err_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)


<a id="method-capi_ca483cd1b5c50341"></a>
## `ttfCreateData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const void *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `idx` | `size_t` | Параметр исходного C-объявления. |
| `err_cb` | `ttf_err_cb_t` | Параметр исходного C-объявления. |
| `err_data` | `void *` | Параметр исходного C-объявления. |

```c
extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Native result:** `ttf_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfCreateData(data := input_data; data_size := input_data_size; idx := input_idx; err_cb := input_err_cb; err_data := input_err_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebe7fc22008a296f"></a>
## `ttfDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern void ttfDelete ( ttf_t * font )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfDelete(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_507901e4d377d1b0"></a>
## `ttfGetAscent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern int ttfGetAscent ( ttf_t * font )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetAscent(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a08f36611769fa8"></a>
## `ttfGetBounds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |
| `bounds` | `ttf_rect_t *` | Параметр исходного C-объявления. |

```c
extern ttf_rect_t * ttfGetBounds ( ttf_t * font , ttf_rect_t * bounds )
```

**Native result:** `ttf_rect_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetBounds(font := input_font; bounds := input_bounds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76b2cc8cc8b4439f"></a>
## `ttfGetCMap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |
| `num_cmap` | `size_t *` | Параметр исходного C-объявления. |

```c
extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )
```

**Native result:** `const int *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetCMap(font := input_font; num_cmap := input_num_cmap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_758866442027eea6"></a>
## `ttfGetCapHeight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern int ttfGetCapHeight ( ttf_t * font )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetCapHeight(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_913a7cbf7661a70c"></a>
## `ttfGetCopyright`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern const char * ttfGetCopyright ( ttf_t * font )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetCopyright(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea56518d38e0bb4c"></a>
## `ttfGetDescent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern int ttfGetDescent ( ttf_t * font )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetDescent(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_486997861e5fab56"></a>
## `ttfGetExtents`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |
| `size` | `float` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `extents` | `ttf_rect_t *` | Параметр исходного C-объявления. |

```c
extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )
```

**Native result:** `ttf_rect_t *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetExtents(font := input_font; size := input_size; s := input_s; extents := input_extents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_757474180b249c6d"></a>
## `ttfGetFamily`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern const char * ttfGetFamily ( ttf_t * font )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetFamily(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67c414ed3a794da3"></a>
## `ttfGetItalicAngle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern float ttfGetItalicAngle ( ttf_t * font )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetItalicAngle(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1df1181096df88e"></a>
## `ttfGetMaxChar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern int ttfGetMaxChar ( ttf_t * font )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetMaxChar(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80748c972ef52cd0"></a>
## `ttfGetMinChar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern int ttfGetMinChar ( ttf_t * font )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetMinChar(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2dc6f4ffcce21db2"></a>
## `ttfGetNumFonts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern size_t ttfGetNumFonts ( ttf_t * font )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetNumFonts(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fc0d18ddc682644"></a>
## `ttfGetPostScriptName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern const char * ttfGetPostScriptName ( ttf_t * font )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetPostScriptName(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e93d65b5c61f2d6"></a>
## `ttfGetStretch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern ttf_stretch_t ttfGetStretch ( ttf_t * font )
```

**Native result:** `ttf_stretch_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetStretch(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59d3d98e69266d4c"></a>
## `ttfGetStyle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern ttf_style_t ttfGetStyle ( ttf_t * font )
```

**Native result:** `ttf_style_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetStyle(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe09e61d9d12d481"></a>
## `ttfGetVersion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern const char * ttfGetVersion ( ttf_t * font )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetVersion(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_58213007a1871420"></a>
## `ttfGetWeight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern ttf_weight_t ttfGetWeight ( ttf_t * font )
```

**Native result:** `ttf_weight_t`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetWeight(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50a773a03e338300"></a>
## `ttfGetWidth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |
| `ch` | `int` | Параметр исходного C-объявления. |

```c
extern int ttfGetWidth ( ttf_t * font , int ch )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetWidth(font := input_font; ch := input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46f241ec40a24c41"></a>
## `ttfGetXHeight`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern int ttfGetXHeight ( ttf_t * font )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfGetXHeight(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_977f09f213b685a7"></a>
## `ttfIsFixedPitch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `ttf_t *` | Параметр исходного C-объявления. |

```c
extern bool ttfIsFixedPitch ( ttf_t * font )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\pdf\pdfio\ttfIsFixedPitch(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
