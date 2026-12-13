# storage_extra:tinycbor — справка по методам

Закреплённая версия исходников: `CMake project 7.2, library VERSION 0.7.2; pinned snapshot`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `cbor_encoder_get_buffer_size`

В восьмибайтовый буфер запишем через `cbor_encode_uint` целое число 24. Для измерения передадим тот же указатель на начало буфера.

```lm2
EncodedBytes:
    const: @document\binary\tinycbor\CborEncoder: encoder
    const: @uint8_t: buffer
    return: size_t
    run:
        return: document\binary\tinycbor\cbor_encoder_get_buffer_size(encoder buffer)
```

Длина равна 2. Первый байт CBOR указывает способ записи, второй содержит число 24.

[`cbor_encoder_get_buffer_size`](#method-capi_b4614a8ac8da2f6c)

## Практические примеры

- [Пройти элементы массива TinyCBOR](#scenario-more_data_tinycbor_array)

## Примеры вызовов

[`cbor_encoder_get_extra_bytes_needed`](#worked-capi_a902960495df5f9d)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_fd9b235559a8a400"></a>
## `cbor_encode_boolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `native_bool` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_boolean ( CborEncoder * encoder , bool value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_boolean`](../document.lm2#L15633):**

```lm2
document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
```

**Реализация в заголовке:** [cbor.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:15626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15626)

Источник: [cbor.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:15626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:255 (tinycbor: cbor_encode_boolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:15626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15626)


<a id="method-capi_9897ab74852ae1c3"></a>
## `cbor_encode_byte_string`

Добавляет string byte `string` длиной `length` к stream CBOR, предоставленному `encoder.` CBOR . string byte представляют собой произвольные необработанные данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `string` | `const: @uint8_t` | Исходные байты для кодирования в байтовую строку CBOR. † |
| `length` | `size_t` | Длина переданной строки или закодированных данных в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_byte_string ( CborEncoder * encoder , const uint8_t * string , size_t length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_byte_string`](../document.lm2#L15565):**

```lm2
document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: cbor_encode_text_stringz, cbor_encode_text_string

</details>

**Реализация C:** [cborencoder.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-463)

Источник: [cborencoder.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-457) · [cbor.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:15554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15554) · [cborencoder.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-457)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:251 (tinycbor: cbor_encode_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:15554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15554)


<a id="method-capi_2ec45fef08afa3c8"></a>
## `cbor_encode_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `double` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_double ( CborEncoder * encoder , double value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_double`](../document.lm2#L15590):**

```lm2
document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
```

**Реализация в заголовке:** [cbor.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15583)

Источник: [cbor.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:267 (tinycbor: cbor_encode_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15583)


<a id="method-capi_667e2f5d3be5a8fa"></a>
## `cbor_encode_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `float` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_float ( CborEncoder * encoder , float value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_float`](../document.lm2#L15602):**

```lm2
document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
```

**Реализация в заголовке:** [cbor.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15595)

Источник: [cbor.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15595)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:265 (tinycbor: cbor_encode_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15595)


<a id="method-capi_5ad9e83294d022bc"></a>
## `cbor_encode_float_as_half_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `float` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_float_as_half_float ( CborEncoder * encoder , float value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_float_as_half_float`](../document.lm2#L15608):**

```lm2
document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
```

**Реализация C:** [cborencoder_float.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=ru#line-32)

Источник: [cbor.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15595)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:264 (tinycbor: cbor_encode_float_as_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15595)


<a id="method-capi_7a72603aae96a3cf"></a>
## `cbor_encode_floating_point`

Добавляет значение с плавающей запятой type `fpType`, на которое указывает значение \a, к stream CBOR, предоставленному `encoder.`. Значение `fpType` должно быть одним из CborHalfFloatType, CborFloatType или CborDoubleType, в противном случае поведение этой function не определено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `fpType` | `CborType` | Ширина и тип числа CBOR с плавающей точкой для трактовки и кодирования переданных байтов. † |
| `value` | `const: @` | Адрес представления числа с плавающей точкой для кодирования с шириной, выбранной этой операцией. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_floating_point ( CborEncoder * encoder , CborType fpType , const void * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_floating_point`](../document.lm2#L15504):**

```lm2
document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function полезна для кода, который должен передавать значения с плавающей запятой, но не желает иметь фактический код с плавающей запятой.

са: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

</details>

**Реализация C:** [cborencoder.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-409)

Источник: [cborencoder.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-398) · [cbor.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:15491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15491) · [cborencoder.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:252 (tinycbor: cbor_encode_floating_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:15491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15491)


<a id="method-capi_516d0e40f68be172"></a>
## `cbor_encode_half_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `const: @` | Адрес представления числа с плавающей точкой для кодирования с шириной, выбранной этой операцией. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_half_float ( CborEncoder * encoder , const void * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_half_float`](../document.lm2#L15578):**

```lm2
document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
```

**Реализация в заголовке:** [cbor.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15570)

Источник: [cbor.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15570)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:262 (tinycbor: cbor_encode_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15570)


<a id="method-capi_870a3e6cf75adef5"></a>
## `cbor_encode_int`

Добавляет подписанное битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `int64_t` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_int ( CborEncoder * encoder , int64_t value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_int`](../document.lm2#L15621):**

```lm2
document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: cbor_encode_negative_int, cbor_encode_uint

</details>

**Реализация C:** [cborencoder.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-372)

Источник: [cborencoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-366) · [cbor.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:15613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15613) · [cborencoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:244 (tinycbor: cbor_encode_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:15613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15613)


<a id="method-capi_804ef0db8e4520bf"></a>
## `cbor_encode_negative_int`

Добавляет отрицательное integer 64, абсолютное значение которого равно \a absolute_value, к stream CBOR, предоставленному `encoder.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `absolute_value` | `uint64_t` | Модуль кодируемого отрицательного целого; ноль обозначает специальный модуль 2^64. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_negative_int ( CborEncoder * encoder , uint64_t absolute_value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_negative_int`](../document.lm2#L15721):**

```lm2
document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если значение `absolute_value` равно нулю, эта function кодирует -2^64.

са: cbor_encode_uint, cbor_encode_int

</details>

**Реализация C:** [cborencoder.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-361)

Источник: [cborencoder.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-353) · [cbor.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15711) · [cborencoder.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-353)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:245 (tinycbor: cbor_encode_negative_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15711)


<a id="method-capi_0c319438c6713f6e"></a>
## `cbor_encode_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_null ( CborEncoder * encoder )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_null`](../document.lm2#L16191):**

```lm2
document\binary\tinycbor\cbor_encode_null(input_encoder)
```

**Реализация в заголовке:** [cbor.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16186)

Источник: [cbor.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:257 (tinycbor: cbor_encode_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16186)


<a id="method-capi_19d3364e050caf23"></a>
## `cbor_encode_raw`

Помещает данные длиной `length` из `raw` в buffer кодирования \a encoder. Эту function можно использовать, если вы сохранили данные в кодировке CBOR и хотите поместить их в текущий buffer кодирования. Помните, что вы несете ответственность за достоверность данных в `raw` и за то, чтобы достоверность результирующего stream после этой операции оставалась действительной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `raw` | `const: @uint8_t` | Уже закодированные байты CBOR для добавления в выходной поток. † |
| `length` | `size_t` | Длина переданной строки или закодированных данных в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_raw ( CborEncoder * encoder , const uint8_t * raw , size_t length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_raw`](../document.lm2#L15550):**

```lm2
document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sa: CborError cbor_encode_byte_string

</details>

**Реализация C:** [cborencoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-489)

Источник: [cborencoder.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-480) · [cbor.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:15537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15537) · [cborencoder.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:253 (tinycbor: cbor_encode_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:15537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15537)


<a id="method-capi_f09bcc52bab29783"></a>
## `cbor_encode_simple_value`

Добавляет значение CBOR Simple Type `value` к stream CBOR, предоставленному кодировщиком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `uint8_t` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_simple_value ( CborEncoder * encoder , uint8_t value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_simple_value`](../document.lm2#L15746):**

```lm2
document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function может вернуть ошибку CborErrorIllegalSimpleType, если переменная `value` содержит число, которое не является допустимым простым type.

</details>

**Реализация C:** [cborencoder.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-388)

Источник: [cborencoder.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-381) · [cbor.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:15738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15738) · [cborencoder.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:246 (tinycbor: cbor_encode_simple_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:15738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15738)


<a id="method-capi_3c731a0a6687cfab"></a>
## `cbor_encode_tag`

Добавляет тег CBOR `tag` к stream CBOR, предоставленному `encoder.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `tag` | `CborTag` | Номер семантического тега CBOR, записываемого перед помеченным элементом. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_tag ( CborEncoder * encoder , CborTag tag )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_tag`](../document.lm2#L15486):**

```lm2
document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sa: CborTag

</details>

**Реализация C:** [cborencoder.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-432)

Источник: [cborencoder.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-427) · [cbor.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:15478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15478) · [cborencoder.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-427)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:247 (tinycbor: cbor_encode_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:15478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15478)


<a id="method-capi_0a4e4e1df444fd28"></a>
## `cbor_encode_text_string`

Добавляет текстовую string `string` длины `length` к stream CBOR, предоставленному `encoder.` CBOR , требуется, чтобы `string` был действительным UTF-8, , но TinyCBOR не выполняет проверку правильности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина переданной строки или закодированных данных в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_text_string ( CborEncoder * encoder , const char * string , size_t length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_text_string`](../document.lm2#L15532):**

```lm2
document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

</details>

**Реализация C:** [cborencoder.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-475)

Источник: [cborencoder.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-468) · [cbor.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:15521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15521) · [cborencoder.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-468)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:248 (tinycbor: cbor_encode_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:15521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15521)


<a id="method-capi_2c514d2518f2afbb"></a>
## `cbor_encode_text_stringz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_text_stringz ( CborEncoder * encoder , const char * string )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_text_stringz`](../document.lm2#L15516):**

```lm2
document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
```

**Реализация в заголовке:** [cbor.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:15509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15509)

Источник: [cbor.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:15509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15509)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:249 (tinycbor: cbor_encode_text_stringz)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:15509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15509)


<a id="method-capi_0b001572144f2387"></a>
## `cbor_encode_uint`

Добавляет unsigned битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `uint64_t` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_uint ( CborEncoder * encoder , uint64_t value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_uint`](../document.lm2#L15733):**

```lm2
document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: cbor_encode_negative_int, cbor_encode_int

</details>

**Реализация C:** [cborencoder.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-348)

Источник: [cborencoder.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-342) · [cbor.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:15725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15725) · [cborencoder.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-342)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:243 (tinycbor: cbor_encode_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:15725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15725)


<a id="method-capi_e7f2f7406fd20a8b"></a>
## `cbor_encode_undefined`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_undefined ( CborEncoder * encoder )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_undefined`](../document.lm2#L16196):**

```lm2
document\binary\tinycbor\cbor_encode_undefined(input_encoder)
```

**Реализация в заголовке:** [cbor.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16186)

Источник: [cbor.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:259 (tinycbor: cbor_encode_undefined)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16186)


<a id="method-capi_ff38cfdaaceea25a"></a>
## `cbor_encoder_close_container`

Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `containerEncoder` | `const: @CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encoder_close_container`](../document.lm2#L15683):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Начиная с версии 0.5, эта function проверяет правильность количества элементов (или пар элементов, в случае карты). Вместо этого больше нет необходимости вызывать cbor_encoder_close_container_checked().

са: cbor_encoder_create_array(), cbor_encoder_create_map()

</details>

**Реализация C:** [cborencoder.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-580)

Источник: [cborencoder.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-568) · [cbor.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15673)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:272 (tinycbor: cbor_encoder_close_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15673)


<a id="method-capi_3be371876f420812"></a>
## `cbor_encoder_close_container_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `containerEncoder` | `const: @CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container_checked ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encoder_close_container_checked`](../document.lm2#L15689):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел:

Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

До версии 0.5, cbor_encoder_close_container()  не проверял количество добавленных элементов. Начиная с этой версии, это так, и теперь cbor_encoder_close_container_checked() больше не нужен.

са: cbor_encoder_create_array(), cbor_encoder_create_map()

</details>

**Реализация C:** [cborencoder_close_container_checked.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-48)

Источник: [cborencoder_close_container_checked.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-34) · [cbor.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15673)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:273 (tinycbor: cbor_encoder_close_container_checked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15673)


<a id="method-capi_b6416bcee224a875"></a>
## `cbor_encoder_create_array`

Создает array CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `arrayEncoder`, чтобы элементы можно было добавлять в array с помощью function CborEncoder. array необходимо завершить вызовом cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `arrayEncoder`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `arrayEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `length` | `size_t` | Число элементов кодируемого массива либо маркер неопределённой длины API. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encoder_create_array ( CborEncoder * parentEncoder , CborEncoder * arrayEncoder , size_t length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encoder_create_array`](../document.lm2#L15651):**

```lm2
document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Количество элементов, вставленных в array, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании array количество элементов неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создан array неопределенной длины.

са: cbor_encoder_create_map

</details>

**Реализация C:** [cborencoder.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-537)

Источник: [cborencoder.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-523) · [cbor.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:15638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15638) · [cborencoder.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-523)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:270 (tinycbor: cbor_encoder_create_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:15638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15638)

<a id="scenario-more_data_tinycbor_array"></a>
**Пройти элементы массива TinyCBOR**

Запишем два целых числа в массив заданной длины. Проверяемое закрытие контейнера обнаруживает несоответствие между обещанным и фактическим числом элементов.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_tinycbor.lm2"

TinycborArray:
    return: int
    run:
        [32]uint8_t: bytes
        document\binary\tinycbor\CborEncoder: encoder
        document\binary\tinycbor\CborEncoder: array
        document\binary\tinycbor\CborParser: parser
        document\binary\tinycbor\CborValue: root
        document\binary\tinycbor\CborValue: item
        int: first
        int: second
        document\binary\cbor_encoder_init(@encoder, @bytes[0], 32, 0)
        Standard\assert(document\binary\cbor_encoder_create_array(@encoder, @array, 2) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_encode_int(@array, 7) = TinyCborNative\CborNoError() && document\binary\cbor_encode_int(@array, -2) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_encoder_close_container_checked(@encoder, @array) = TinyCborNative\CborNoError())
        size_t: length := document\binary\cbor_encoder_get_buffer_size(@encoder, @bytes[0])
        Standard\assert(length = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
        Standard\assert(document\binary\cbor_parser_init(@bytes[0], length, 0, @parser, @root) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_value_enter_container(@root, @item) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_value_get_int(@item, @first) = TinyCborNative\CborNoError() && first = 7)
        Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_value_get_int(@item, @second) = TinyCborNative\CborNoError() && second = -2)
        Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@item))
        Standard\assert(document\binary\cbor_value_leave_container(@root, @item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@root))
        Standard\puts("TinyCBOR array: 7, -2; 3 bytes")
        return: 0
```

Прочитаем 7 и -2 последовательным продвижением итератора и убедимся, что массив и весь вход закончились. Выход занимает те же три канонических байта 82 07 21.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_51dca7d4afcb8b06"></a>
## `cbor_encoder_create_map`

Создает карту CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `mapEncoder`, чтобы элементы можно было добавлять на карту с помощью function CborEncoder. Сопоставление должно быть завершено путем вызова cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `mapEncoder`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `mapEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `length` | `size_t` | Число кодируемых пар ключ/значение либо маркер неопределённой длины API. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encoder_create_map ( CborEncoder * parentEncoder , CborEncoder * mapEncoder , size_t length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encoder_create_map`](../document.lm2#L15668):**

```lm2
document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Количество пар элементов, вставленных в карту, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании карты число неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создана карта неопределенной длины.

Ограничение реализации: TinyCBOR не может кодировать в stream более SIZE_MAX/2
 пар ключ-значение. Если длина `length` больше этого значения (и не равна `CborIndefiniteLength`), эта function возвращает ошибку CborErrorDataTooLarge.

са: cbor_encoder_create_array

</details>

**Реализация C:** [cborencoder.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-561)

Источник: [cborencoder.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-542) · [cbor.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:15655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15655) · [cborencoder.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-542)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:271 (tinycbor: cbor_encoder_create_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:15655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15655)


<a id="method-capi_b4614a8ac8da2f6c"></a>
## `cbor_encoder_get_buffer_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `const: @CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `buffer` | `const: @uint8_t` | Начало целевого буфера кодирования CBOR. † |

**Тип результата LMX:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_buffer_size ( const CborEncoder * encoder , const uint8_t * buffer )
```

**Нативный результат:** `size_t`.

**Форма вызова [`cbor_encoder_get_buffer_size`](../document.lm2#L15815):**

```lm2
document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
```

**Реализация в заголовке:** [cbor.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:15808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15808)

Источник: [cbor.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:15808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15808)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:280 (tinycbor: cbor_encoder_get_buffer_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:15808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15808)


<a id="method-capi_a902960495df5f9d"></a>
## `cbor_encoder_get_extra_bytes_needed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `const: @CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_extra_bytes_needed ( const CborEncoder * encoder )
```

**Нативный результат:** `size_t`.

**Форма вызова [`cbor_encoder_get_extra_bytes_needed`](../document.lm2#L16254):**

```lm2
document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
```

<a id="worked-capi_a902960495df5f9d"></a>
**Пример на LMX · `cbor_encoder_get_extra_bytes_needed`**

Сравним результат `cbor_encoder_get_extra_bytes_needed` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(encoder)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [cbor.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:16249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16249)

Источник: [cbor.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:16249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:285 (tinycbor: cbor_encoder_get_extra_bytes_needed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:16249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16249)


<a id="method-capi_1cbc8a834cc08c9e"></a>
## `cbor_encoder_init`

Инициализирует structure CborEncoder `encoder`, указывая ее на buffer \a buffer размера `size.`. field `flags` в настоящее время не используется и должно быть равно нулю.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `buffer` | `@uint8_t` | Начало целевого буфера кодирования CBOR. † |
| `size` | `size_t` | Вместимость целевого буфера кодирования в байтах. † |
| `flags` | `int` | Зарезервированные флаги инициализации кодировщика; документированное значение — ноль. † |

```c
CBOR_API void cbor_encoder_init ( CborEncoder * encoder , uint8_t * buffer , size_t size , int flags )
```

**Нативный результат:** `void`.

**Форма вызова [`cbor_encoder_init`](../document.lm2#L15706):**

```lm2
document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
```

**Реализация C:** [cborencoder.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-195)

Источник: [cborencoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-190) · [cbor.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:15694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15694) · [cborencoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:241 (tinycbor: cbor_encoder_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:15694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15694)


<a id="method-capi_0c0b86380a757226"></a>
## `cbor_encoder_init_writer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `writer` | `CborEncoderWriteFunction` | Обработчик, получающий закодированные байты CBOR для пользовательского места вывода. † |
| `arg3` | `@` | Контекст приложения, передаваемый пользовательскому обработчику чтения, записи или вывода CBOR этой операции. † |

```c
CBOR_API void cbor_encoder_init_writer ( CborEncoder * encoder , CborEncoderWriteFunction writer , void * )
```

**Нативный результат:** `void`.

**Форма вызова [`cbor_encoder_init_writer`](../document.lm2#L15473):**

```lm2
document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
```

**Реализация C:** [cborencoder.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

Источник: [cbor.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:15464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15464) · [cborencoder.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:242 (tinycbor: cbor_encoder_init_writer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:15464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15464)


<a id="method-capi_af53907239dc3b15"></a>
## `cbor_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `CborError` | Код ошибки CBOR, поясняющий текст которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
CBOR_API const char * cbor_error_string ( CborError error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cbor_error_string`](../document.lm2#L15369):**

```lm2
document\binary\tinycbor\cbor_error_string(input_error)
```

**Реализация C:** [cborerrorstrings.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborerrorstrings.c&lang=ru#line-80)

Источник: [cbor.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:15364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15364)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:206 (tinycbor: cbor_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:15364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15364)


<a id="method-capi_7bc3525d35c88fd2"></a>
## `cbor_parser_init`

Инициализирует анализатор CBOR для анализа byte `size`, начинающихся с buffer \a. При анализе будут использоваться flag, установленные в `flags.`. iterator для первого элемента возвращается в `it.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @uint8_t` | Закодированный поток байтов CBOR для разбора. † |
| `size` | `size_t` | Число доступных закодированных байтов CBOR. † |
| `flags` | `uint32_t` | Глобальные флаги анализатора CBOR, управляющие декодированием. † |
| `parser` | `@CborParser` | Состояние разбора закодированного документа CBOR. † |
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_parser_init ( const uint8_t * buffer , size_t size , uint32_t flags , CborParser * parser , CborValue * it )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_parser_init`](../document.lm2#L15459):**

```lm2
document\binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
```

<details>
<summary>Подробности из документации библиотеки</summary>

structure `parser` должна оставаться допустимой на протяжении всего процесса декодирования. Совместное использование одного CborParser несколькими thread, выполняющими итерацию одновременно, не является thread-safe, но object можно скопировать, чтобы несколько thread могли выполнять итерацию.

</details>

**Реализация C:** [cborparser.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-336)

Источник: [cborparser.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-326) · [cbor.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:15444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15444) · [cborparser.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-326)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:355 (tinycbor: cbor_parser_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:15444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15444)


<a id="method-capi_f644a2459f438ebc"></a>
## `cbor_parser_init_reader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ops` | `const: @struct_CborParserOperations` | Таблица пользовательских операций ввода, из которой разборщик CBOR получает закодированные байты. † |
| `parser` | `@CborParser` | Состояние разбора закодированного документа CBOR. † |
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `token` | `@` | Контекст приложения, передаваемый пользовательскому обработчику чтения, записи или вывода CBOR этой операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_parser_init_reader ( const struct CborParserOperations * ops , CborParser * parser , CborValue * it , void * token )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_parser_init_reader`](../document.lm2#L16181):**

```lm2
document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
```

**Реализация C:** [cborparser.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-348)

Источник: [cbor.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:16168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16168)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:356 (tinycbor: cbor_parser_init_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:16168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16168)


<a id="method-capi_2937b388cc5104b3"></a>
## `cbor_value_advance`

Перемещает значение CBOR `it` на один элемент, пропуская контейнеры. В отличие от cbor_value_advance_fixed(), эту function можно вызвать для значения CBOR любого type. Однако, если type является контейнер (карта или array) или string с фрагментированной payload, эта function не будет выполняться за постоянное время и будет рекурсивно обращаться к самой себе (она будет выполняться за время O(n) для количества элементов или фрагментов и будет использовать memory O(n) для количества вложенных контейнеров).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_advance ( CborValue * it )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_advance`](../document.lm2#L16210):**

```lm2
document\binary\tinycbor\cbor_value_advance(input_it)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Количество рекурсий может быть ограничено во время компиляции, чтобы избежать исчерпания stack в системах с ограничениями.

са: cbor_value_at_end(), cbor_value_advance_fixed(), cbor_value_enter_container(), cbor_value_leave_container()

</details>

**Реализация C:** [cborparser.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-506)

Источник: [cborparser.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-492) · [cbor.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:366 (tinycbor: cbor_value_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)


<a id="method-capi_784ecb09187f3ec5"></a>
## `cbor_value_advance_fixed`

Перемещает значение CBOR `it` на одну позицию фиксированного размера. К type фиксированного размера относятся: integer, теги, простые type (включая boolean, нулевые и неопределенные значения) и type с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_advance_fixed ( CborValue * it )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_advance_fixed`](../document.lm2#L16217):**

```lm2
document\binary\tinycbor\cbor_value_advance_fixed(input_it)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если type не имеет фиксированного размера, эта function имеет неопределенное поведение. Перед вызовом этой function код должен быть уверен, что текущий type является одним из type фиксированного размера. Эта function предусмотрена, поскольку она может гарантировать, что она выполняется за постоянное время (O(1)).

Если вызывающая сторона не может определить, является ли type фиксированным или нет, вместо этого код может использовать function cbor_value_advance().

са: cbor_value_at_end(), cbor_value_advance(), cbor_value_enter_container(), cbor_value_leave_container()

</details>

**Реализация C:** [cborparser.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-454)

Источник: [cborparser.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-439) · [cbor.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:365 (tinycbor: cbor_value_advance_fixed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)


<a id="method-capi_1af0653482f65322"></a>
## `cbor_value_at_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_at_end ( const CborValue * it )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_at_end`](../document.lm2#L16285):**

```lm2
document\binary\tinycbor\cbor_value_at_end(input_it)
```

**Реализация в заголовке:** [cbor.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

Источник: [cbor.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:360 (tinycbor: cbor_value_at_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)


<a id="method-capi_aad7518bc060bdde"></a>
## `cbor_value_begin_string_iteration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_begin_string_iteration ( CborValue * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_begin_string_iteration`](../document.lm2#L16239):**

```lm2
document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
```

**Реализация в заголовке:** [cbor.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

Источник: [cbor.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:533 (tinycbor: cbor_value_begin_string_iteration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)


<a id="method-capi_096c8c82958c03c6"></a>
## `cbor_value_calculate_string_length`

Вычисляет длину byte или текстовой string, на которую указывает `value`, и сохраняет ее в `len.`. Если iterator `value` не указывает на текстовую string или string byte, поведение не определено, поэтому проверка осуществляется с помощью \ref cbor_value_get_type, с помощью `cbor_value_is_text_string` или \ref. Рекомендуется cbor_value_is_byte_string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает длину декодированной строки или её текущей части в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_calculate_string_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_calculate_string_length`](../document.lm2#L16083):**

```lm2
document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function отличается от cbor_value_get_string_length() тем, что она вычисляет длину даже для string, отправленных частями. По этой причине эта function не может выполняться за постоянное время (она будет выполняться за время O(n) в зависимости от количества фрагментов). Он использует постоянную memory (O(1)).

Примечание. На платформах с bit 32 эта function вернет состояние ошибки \ref CborErrorDataTooLarge, если stream указывает длину, которая слишком велика для размещения в bit 32.

са: cbor_value_get_string_length(), cbor_value_copy_text_string(), cbor_value_copy_byte_string(), cbor_value_is_length_known()

</details>

**Реализация C:** [cborparser.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-954)

Источник: [cborparser.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-936) · [cbor.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073) · [cborparser.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-936)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:491 (tinycbor: cbor_value_calculate_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)


<a id="method-capi_05cab97bd7031e86"></a>
## `cbor_value_copy_byte_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@uint8_t` | Целевой буфер для записи содержимого декодированной строки. † |
| `buflen` | `@size_t` | На входе — вместимость целевого буфера в байтах; принимает длину строки, требуемую или скопированную операцией. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_byte_string ( const CborValue * value , uint8_t * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_copy_byte_string`](../document.lm2#L16148):**

```lm2
document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
```

**Реализация в заголовке:** [cbor.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:16136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16136)

Источник: [cbor.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:16136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16136)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:499 (tinycbor: cbor_value_copy_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:16136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16136)


<a id="method-capi_d0c93f6cd720fd8a"></a>
## `cbor_value_copy_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@char` | Целевой буфер для записи содержимого декодированной строки. † |
| `buflen` | `@size_t` | На входе — вместимость целевого буфера в байтах; принимает длину строки, требуемую или скопированную операцией. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_text_string ( const CborValue * value , char * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_copy_text_string`](../document.lm2#L15937):**

```lm2
document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
```

**Реализация в заголовке:** [cbor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:15925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15925)

Источник: [cbor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:15925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15925)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:493 (tinycbor: cbor_value_copy_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:15925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15925)


<a id="method-capi_e9508f1d1f19ca9e"></a>
## `cbor_value_dup_byte_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@@uint8_t` | Принимает выделенную копию декодированной строки. † |
| `buflen` | `@size_t` | Принимает длину скопированной строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_byte_string ( const CborValue * value , uint8_t * * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_dup_byte_string`](../document.lm2#L16057):**

```lm2
document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
```

**Реализация в заголовке:** [cbor.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:16046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16046)

Источник: [cbor.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:16046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16046)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:512 (tinycbor: cbor_value_dup_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:16046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16046)


<a id="method-capi_02b53f8dda3c1959"></a>
## `cbor_value_dup_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@@char` | Принимает выделенную копию декодированной строки. † |
| `buflen` | `@size_t` | Принимает длину скопированной строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_text_string ( const CborValue * value , char * * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_dup_text_string`](../document.lm2#L16041):**

```lm2
document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
```

**Реализация в заголовке:** [cbor.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506) · [Адаптер LMX: document.lm2:16030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16030)

Источник: [cbor.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506) · [Адаптер LMX: document.lm2:16030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16030)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:506 (tinycbor: cbor_value_dup_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506) · [Адаптер LMX: document.lm2:16030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16030)


<a id="method-capi_2c632f573490ee80"></a>
## `cbor_value_enter_container`

Создает iterator CborValue, указывающий на первый элемент контейнера, представленный `it`, и сохраняет его в `recursed.`. object контейнера `it` необходимо сохранить и снова передать в cbor_value_leave_container(), чтобы продолжить обход этого контейнера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `recursed` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_enter_container ( const CborValue * it , CborValue * recursed )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_enter_container`](../document.lm2#L15920):**

```lm2
document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

iterator `it` CborValue должен указывать на контейнер.

са: cbor_value_is_container(), cbor_value_leave_container(), cbor_value_advance()

</details>

**Реализация C:** [cborparser.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-569)

Источник: [cborparser.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-559) · [cbor.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-369) · [Адаптер LMX: document.lm2:15910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15910)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:369 (tinycbor: cbor_value_enter_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-369) · [Адаптер LMX: document.lm2:15910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15910)


<a id="method-capi_fe4672b56ff872cf"></a>
## `cbor_value_finish_string_iteration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_finish_string_iteration ( CborValue * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_finish_string_iteration`](../document.lm2#L16244):**

```lm2
document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
```

**Реализация в заголовке:** [cbor.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

Источник: [cbor.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:541 (tinycbor: cbor_value_finish_string_iteration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)


<a id="method-capi_f3637be11f866796"></a>
## `cbor_value_get_array_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает число элементов массива CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_array_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_array_length`](../document.lm2#L16089):**

```lm2
document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
```

**Реализация в заголовке:** [cbor.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

Источник: [cbor.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:570 (tinycbor: cbor_value_get_array_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)


<a id="method-capi_a607f29694608a30"></a>
## `cbor_value_get_boolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@native_bool` | Принимает декодированное логическое значение. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_boolean ( const CborValue * value , bool * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_boolean`](../document.lm2#L16025):**

```lm2
document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:16018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16018)

Источник: [cbor.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:16018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16018)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:393 (tinycbor: cbor_value_get_boolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:16018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16018)


<a id="method-capi_745d8feb8134ec17"></a>
## `cbor_value_get_byte_string_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `bufferptr` | `const: @@uint8_t` | Принимает адрес текущей части декодируемой строки во входных закодированных данных. † |
| `len` | `@size_t` | Принимает размер текущей части строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_byte_string_chunk ( const CborValue * value , const uint8_t * * bufferptr , size_t * len , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_byte_string_chunk`](../document.lm2#L15881):**

```lm2
document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
```

**Реализация в заголовке:** [cbor.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

Источник: [cbor.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:555 (tinycbor: cbor_value_get_byte_string_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)


<a id="method-capi_f4720e281781dbf1"></a>
## `cbor_value_get_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_double ( const CborValue * value , double * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_double`](../document.lm2#L15949):**

```lm2
document\binary\tinycbor\cbor_value_get_double(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15942)

Источник: [cbor.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15942)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:626 (tinycbor: cbor_value_get_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15942)


<a id="method-capi_b567ed393663c1b9"></a>
## `cbor_value_get_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@float` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_float ( const CborValue * value , float * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_float`](../document.lm2#L15961):**

```lm2
document\binary\tinycbor\cbor_value_get_float(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

Источник: [cbor.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:614 (tinycbor: cbor_value_get_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)


<a id="method-capi_92141182197db987"></a>
## `cbor_value_get_half_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_half_float ( const CborValue * value , void * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_half_float`](../document.lm2#L15893):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:15886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15886)

Источник: [cbor.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:15886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15886)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:602 (tinycbor: cbor_value_get_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:15886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15886)


<a id="method-capi_05129816d65d6dbc"></a>
## `cbor_value_get_half_float_as_float`

Извлекает значение CBOR с плавающей запятой половинной точности (bit 16), на которое указывает значение \a, преобразует его в float и сохраняет в `result.`. Если iterator `value` не указывает на значение с плавающей запятой половинной точности, поведение не определено, поэтому проверка с помощью \ref Рекомендуется cbor_value_get_type или `cbor_value_is_half_float`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@float` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_get_half_float_as_float ( const CborValue * value , float * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_half_float_as_float`](../document.lm2#L15971):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

</details>

**Реализация C:** [cborparser_float.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-40)

Источник: [cborparser_float.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-32) · [cbor.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-601) · [Адаптер LMX: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:601 (tinycbor: cbor_value_get_half_float_as_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-601) · [Адаптер LMX: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)


<a id="method-capi_0b05eaa3e1907afb"></a>
## `cbor_value_get_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int ( const CborValue * value , int * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_int`](../document.lm2#L15983):**

```lm2
document\binary\tinycbor\cbor_value_get_int(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

Источник: [cbor.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:441 (tinycbor: cbor_value_get_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)


<a id="method-capi_2094ede705034a7d"></a>
## `cbor_value_get_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int64 ( const CborValue * value , int64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_int64`](../document.lm2#L16004):**

```lm2
document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

Источник: [cbor.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:432 (tinycbor: cbor_value_get_int64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)


<a id="method-capi_0a8987391e21c175"></a>
## `cbor_value_get_int64_checked`

Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int64_checked ( const CborValue * value , int64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_int64_checked`](../document.lm2#L16013):**

```lm2
document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В отличие от `cbor_value_get_int64`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае используйте либо cbor_value_get_uint64() (если число положительное), либо cbor_value_get_raw_integer().

са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

</details>

**Реализация C:** [cborparser.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-803)

Источник: [cborparser.c:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-788) · [cbor.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:450 (tinycbor: cbor_value_get_int64_checked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)


<a id="method-capi_15184935148ab459"></a>
## `cbor_value_get_int_checked`

Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int_checked ( const CborValue * value , int * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_int_checked`](../document.lm2#L15992):**

```lm2
document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В отличие от `cbor_value_get_int`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае для получения значения используйте одну из других integer function.

са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64(),
cbor_value_get_uint64(), cbor_value_get_int64_checked(), cbor_value_get_raw_integer()

</details>

**Реализация C:** [cborparser.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-843)

Источник: [cborparser.c:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-828) · [cbor.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:451 (tinycbor: cbor_value_get_int_checked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)


<a id="method-capi_8136ee58bd80c5ba"></a>
## `cbor_value_get_map_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает число пар ключ/значение в карте CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_map_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_map_length`](../document.lm2#L16095):**

```lm2
document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
```

**Реализация в заголовке:** [cbor.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

Источник: [cbor.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:583 (tinycbor: cbor_value_get_map_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)


<a id="method-capi_50ebc140b4cc9e85"></a>
## `cbor_value_get_next_byte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `const: @uint8_t`.

```c
CBOR_INLINE_API const uint8_t * cbor_value_get_next_byte ( const CborValue * it )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`cbor_value_get_next_byte`](../document.lm2#L16276):**

```lm2
document\binary\tinycbor\cbor_value_get_next_byte(input_it)
```

**Реализация в заголовке:** [cbor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16271)

Источник: [cbor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16271)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:362 (tinycbor: cbor_value_get_next_byte)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16271)


<a id="method-capi_70abbdab3e416886"></a>
## `cbor_value_get_raw_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@uint64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_raw_integer ( const CborValue * value , uint64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_raw_integer`](../document.lm2#L16113):**

```lm2
document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

Источник: [cbor.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:418 (tinycbor: cbor_value_get_raw_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)


<a id="method-capi_b5abf7e95ffd8633"></a>
## `cbor_value_get_simple_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_simple_type ( const CborValue * value , uint8_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_simple_type`](../document.lm2#L16131):**

```lm2
document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:16124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16124)

Источник: [cbor.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:16124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16124)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:403 (tinycbor: cbor_value_get_simple_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:16124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16124)


<a id="method-capi_2346d1c8bc5f4324"></a>
## `cbor_value_get_string_chunk_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `len` | `@size_t` | Принимает длину декодированной строки или её текущей части в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_chunk_size ( const CborValue * value , size_t * len )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_string_chunk_size`](../document.lm2#L16069):**

```lm2
document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
```

**Реализация в заголовке:** [cbor.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16062)

Источник: [cbor.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16062)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:520 (tinycbor: cbor_value_get_string_chunk_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16062)


<a id="method-capi_c2df0e994bc29db2"></a>
## `cbor_value_get_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает длину декодированной строки или её текущей части в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_string_length`](../document.lm2#L16101):**

```lm2
document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
```

**Реализация в заголовке:** [cbor.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

Источник: [cbor.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:473 (tinycbor: cbor_value_get_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)


<a id="method-capi_475fe9fe7f66dbfe"></a>
## `cbor_value_get_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@CborTag` | Принимает номер текущего семантического тега CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_tag ( const CborValue * value , CborTag * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_tag`](../document.lm2#L15905):**

```lm2
document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15898)

Источник: [cbor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15898)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:459 (tinycbor: cbor_value_get_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15898)


<a id="method-capi_7bd60831b10373ad"></a>
## `cbor_value_get_text_string_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `bufferptr` | `const: @@char` | Принимает адрес текущей части декодируемой строки во входных закодированных данных. † |
| `len` | `@size_t` | Принимает размер текущей части строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_text_string_chunk ( const CborValue * value , const char * * bufferptr , size_t * len , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_text_string_chunk`](../document.lm2#L15831):**

```lm2
document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
```

**Реализация в заголовке:** [cbor.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:15820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15820)

Источник: [cbor.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:15820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15820)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:549 (tinycbor: cbor_value_get_text_string_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:15820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15820)


<a id="method-capi_e5c03f8959c5fb01"></a>
## `cbor_value_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborType`.

```c
CBOR_INLINE_API CborType cbor_value_get_type ( const CborValue * value )
```

**Нативный результат:** `CborType`.

**Форма вызова [`cbor_value_get_type`](../document.lm2#L16299):**

```lm2
document\binary\tinycbor\cbor_value_get_type(input_value)
```

**Реализация в заголовке:** [cbor.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:16294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16294)

Источник: [cbor.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:16294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16294)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:381 (tinycbor: cbor_value_get_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:16294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16294)


<a id="method-capi_466b0b88fb304026"></a>
## `cbor_value_get_uint64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@uint64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_uint64 ( const CborValue * value , uint64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_uint64`](../document.lm2#L16119):**

```lm2
document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
```

**Реализация в заголовке:** [cbor.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

Источник: [cbor.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:425 (tinycbor: cbor_value_get_uint64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)


<a id="method-capi_8f3aa4c4a6a23c81"></a>
## `cbor_value_is_array`

Карты и array

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_array ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_array`](../document.lm2#L16309):**

```lm2
document\binary\tinycbor\cbor_value_is_array(input_value)
```

**Реализация в заголовке:** [cbor.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-564) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:565 (tinycbor: cbor_value_is_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_2ac31514c16c4bb6"></a>
## `cbor_value_is_boolean`

логические значения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_boolean ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_boolean`](../document.lm2#L16315):**

```lm2
document\binary\tinycbor\cbor_value_is_boolean(input_value)
```

**Реализация в заголовке:** [cbor.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:391 (tinycbor: cbor_value_is_boolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_a67b2cea9c83f642"></a>
## `cbor_value_is_byte_string`

Струны

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_byte_string ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_byte_string`](../document.lm2#L16321):**

```lm2
document\binary\tinycbor\cbor_value_is_byte_string(input_value)
```

**Реализация в заголовке:** [cbor.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:468 (tinycbor: cbor_value_is_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_3aa2c0b16a842617"></a>
## `cbor_value_is_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_container ( const CborValue * it )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_container`](../document.lm2#L16290):**

```lm2
document\binary\tinycbor\cbor_value_is_container(input_it)
```

**Реализация в заголовке:** [cbor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

Источник: [cbor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:367 (tinycbor: cbor_value_is_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)


<a id="method-capi_32d87554f8cac0c0"></a>
## `cbor_value_is_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_double ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_double`](../document.lm2#L16326):**

```lm2
document\binary\tinycbor\cbor_value_is_double(input_value)
```

**Реализация в заголовке:** [cbor.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:624 (tinycbor: cbor_value_is_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_f2ffd961da556af2"></a>
## `cbor_value_is_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_float ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_float`](../document.lm2#L16331):**

```lm2
document\binary\tinycbor\cbor_value_is_float(input_value)
```

**Реализация в заголовке:** [cbor.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:612 (tinycbor: cbor_value_is_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_0f41aa2e09f7fe52"></a>
## `cbor_value_is_half_float`

floating point

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_half_float ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_half_float`](../document.lm2#L16337):**

```lm2
document\binary\tinycbor\cbor_value_is_half_float(input_value)
```

**Реализация в заголовке:** [cbor.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-598) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:599 (tinycbor: cbor_value_is_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_774c9801f967b7b7"></a>
## `cbor_value_is_integer`

integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_integer ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_integer`](../document.lm2#L16343):**

```lm2
document\binary\tinycbor\cbor_value_is_integer(input_value)
```

**Реализация в заголовке:** [cbor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-410) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:411 (tinycbor: cbor_value_is_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_c1957140e474c03a"></a>
## `cbor_value_is_length_known`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_length_known ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_length_known`](../document.lm2#L16348):**

```lm2
document\binary\tinycbor\cbor_value_is_length_known(input_value)
```

**Реализация в заголовке:** [cbor.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:453 (tinycbor: cbor_value_is_length_known)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_abfe3251c653b054"></a>
## `cbor_value_is_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_map ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_map`](../document.lm2#L16353):**

```lm2
document\binary\tinycbor\cbor_value_is_map(input_value)
```

**Реализация в заголовке:** [cbor.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:567 (tinycbor: cbor_value_is_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_21099cffbce46150"></a>
## `cbor_value_is_negative_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_negative_integer ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_negative_integer`](../document.lm2#L16358):**

```lm2
document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
```

**Реализация в заголовке:** [cbor.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:415 (tinycbor: cbor_value_is_negative_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_af63011461e99dd4"></a>
## `cbor_value_is_null`

Нулевой и неопределенный type

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_null ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_null`](../document.lm2#L16364):**

```lm2
document\binary\tinycbor\cbor_value_is_null(input_value)
```

**Реализация в заголовке:** [cbor.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:385 (tinycbor: cbor_value_is_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_ebcbf7e0173784de"></a>
## `cbor_value_is_simple_type`

Простые type

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_simple_type ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_simple_type`](../document.lm2#L16370):**

```lm2
document\binary\tinycbor\cbor_value_is_simple_type(input_value)
```

**Реализация в заголовке:** [cbor.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:401 (tinycbor: cbor_value_is_simple_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_71b4abcc695ccfdd"></a>
## `cbor_value_is_tag`

Теги

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_tag ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_tag`](../document.lm2#L16376):**

```lm2
document\binary\tinycbor\cbor_value_is_tag(input_value)
```

**Реализация в заголовке:** [cbor.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:457 (tinycbor: cbor_value_is_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_ca664bb3647a78a4"></a>
## `cbor_value_is_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_text_string ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_text_string`](../document.lm2#L16381):**

```lm2
document\binary\tinycbor\cbor_value_is_text_string(input_value)
```

**Реализация в заголовке:** [cbor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:470 (tinycbor: cbor_value_is_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_c9809536c609ebe4"></a>
## `cbor_value_is_undefined`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_undefined ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_undefined`](../document.lm2#L16386):**

```lm2
document\binary\tinycbor\cbor_value_is_undefined(input_value)
```

**Реализация в заголовке:** [cbor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:387 (tinycbor: cbor_value_is_undefined)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_a152960d8960cc9f"></a>
## `cbor_value_is_unsigned_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_unsigned_integer ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_unsigned_integer`](../document.lm2#L16391):**

```lm2
document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
```

**Реализация в заголовке:** [cbor.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:413 (tinycbor: cbor_value_is_unsigned_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_e5d715e8e5b394f8"></a>
## `cbor_value_is_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_valid ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_valid`](../document.lm2#L16396):**

```lm2
document\binary\tinycbor\cbor_value_is_valid(input_value)
```

**Реализация в заголовке:** [cbor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:379 (tinycbor: cbor_value_is_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_76f4677539275bad"></a>
## `cbor_value_leave_container`

Обновляет `it`, чтобы он указывал на следующий элемент после контейнера. Рекурсивный object \a должен указывать на элемент, полученный либо путем перемещения последнего элемента контейнера (через cbor_value_advance(), cbor_value_advance_fixed(), a, вложенный cbor_value_leave_container(), либо pointer \c next из cbor_value_copy_string() или cbor_value_dup_string()).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `recursed` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_leave_container ( CborValue * it , const CborValue * recursed )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_leave_container`](../document.lm2#L15762):**

```lm2
document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter `it` и `recursed` должны быть точно такими же, как переданные в cbor_value_enter_container().

са: cbor_value_enter_container(), cbor_value_at_end()

</details>

**Реализация C:** [cborparser.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-618)

Источник: [cborparser.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-606) · [cbor.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:15751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15751)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:370 (tinycbor: cbor_value_leave_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:15751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15751)


<a id="method-capi_1d91494299aeb24a"></a>
## `cbor_value_map_find_value`

Пытается найти значение в карте `map`, соответствующее записи текстовой string `string.`. Если iterator `value` не указывает на карту CBOR, поведение не определено, поэтому рекомендуется выполнить проверку с помощью `cbor_value_get_type` или \ref cbor_value_is_map.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `element` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_map_find_value ( const CborValue * map , const char * string , CborValue * element )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_map_find_value`](../document.lm2#L15848):**

```lm2
document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если элемент найден, он сохраняется в `element.`. Если элемент, соответствующий ключу, не найден, `element` будет содержать элемент type \ref CborInvalidType. Сопоставление выполняется с помощью cbor_value_text_string_equals(), поэтому string с тегами также будут совпадать.

Эта function имеет временную сложность O(n), где n — количество элементов на карте, которые необходимо найти. Кроме того, эта function требует O(n) memory в зависимости от количества вложенных контейнеров (карт или array), найденных в качестве элементов этой карты.

са: cbor_value_is_valid(), cbor_value_text_string_equals(), cbor_value_advance()

</details>

**Реализация C:** [cborparser.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1402)

Источник: [cborparser.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1384) · [cbor.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:15836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15836)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:596 (tinycbor: cbor_value_map_find_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:15836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15836)


<a id="method-capi_fe7dea9d4c6a1870"></a>
## `cbor_value_reparse`

const uint8_t *cbor_value_get_next_byte(const CborValue *it)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_reparse ( CborValue * it )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_reparse`](../document.lm2#L16223):**

```lm2
document\binary\tinycbor\cbor_value_reparse(input_it)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает pointer на следующий byte, который был бы декодирован, если бы этот object CborValue был расширен.

Эта function полезна, если cbor_value_at_end() возвращает true для самого внешнего значения CborValue: возвращаемый pointer представляет собой первый byte данных, оставшихся в buffer, если таковой имеется. Код может решить, начинать ли декодирование нового stream данных CBOR с этой точки или анализировать некоторые другие данные, добавленные в тот же buffer.

Эту function можно использовать даже после ошибки синтаксического анализа. Если это произошло, то эта function возвращает pointer на место, где произошла ошибка синтаксического анализа.
Обратите внимание, что восстановление ошибок не является точным, и pointer может не указывать точный byte, содержащий неверные данные.

Эта function имеет смысл только при использовании линейного buffer (то есть, когда parser инициализируется с помощью cbor_parser_init()). При использовании внешнего источника эта function может возвращать мусор; вместо этого обратитесь к самому внешнему источнику, чтобы узнать более подробную информацию о наличии дополнительных данных.

са: cbor_value_at_end()

</details>

**Реализация C:** [cborparser.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-397)

Источник: [cborparser.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-372) · [cbor.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:364 (tinycbor: cbor_value_reparse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)


<a id="method-capi_87b6c7149ae690cc"></a>
## `cbor_value_skip_tag`

Перемещает значение CBOR `it` до тех пор, пока оно не перестанет указывать на тег. Если `it` уже не указывает на тег, то эта function возвращает его без изменений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_skip_tag ( CborValue * it )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_skip_tag`](../document.lm2#L16230):**

```lm2
document\binary\tinycbor\cbor_value_skip_tag(input_it)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function не работает за постоянное время: она будет работать за O(n), где n — количество тегов. Он использует постоянную memory (требования к memory O(1)).

са: cbor_value_advance_fixed(), cbor_value_advance()

</details>

**Реализация C:** [cborparser.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-542)

Источник: [cborparser.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-533) · [cbor.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-465) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:465 (tinycbor: cbor_value_skip_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-465) · [Адаптер LMX: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)


<a id="method-capi_015f229ff25f7b26"></a>
## `cbor_value_string_iteration_at_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_string_iteration_at_end ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_string_iteration_at_end`](../document.lm2#L16401):**

```lm2
document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
```

**Реализация в заголовке:** [cbor.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

Источник: [cbor.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:526 (tinycbor: cbor_value_string_iteration_at_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)


<a id="method-capi_71903a288229a3c0"></a>
## `cbor_value_text_string_equals`

Сравнивает запись `value` со string `string` и сохраняет результат в `result.`. Если значение отличается от `string` `result` , будет содержать `false.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `result` | `@native_bool` | Принимает признак равенства декодированной текстовой строки и строки сравнения. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_text_string_equals ( const CborValue * value , const char * string , bool * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_text_string_equals`](../document.lm2#L15864):**

```lm2
document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Запись по адресу `value` может быть string с тегами. Если `value` не является string или string с тегами, результат сравнения будет ложным.

CBOR требует, чтобы текстовые string были закодированы в UTF-8, , но эта function не проверяет соответствие ни string в stream, ни string `string`. Более того, сравнение выполняется при строгом сравнении кодовых точек без какой-либо нормализации Unicode.

Эта function не может выполняться за постоянное время (она будет выполняться за время O(n) в зависимости от количества фрагментов). Для этого требуется постоянная memory (O(1)).

са: cbor_value_skip_tag(), cbor_value_copy_text_string()

</details>

**Реализация C:** [cborparser.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1314)

Источник: [cborparser.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1296) · [cbor.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:15853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15853) · [cborparser.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1296)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:562 (tinycbor: cbor_value_text_string_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:15853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15853)


<a id="method-capi_49b1d2618442d29d"></a>
## `cbor_value_to_pretty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@FILE` | Файловый поток C, используемый операцией. † |
| `value` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_to_pretty ( FILE * out , const CborValue * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_to_pretty`](../document.lm2#L15803):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
```

**Реализация в заголовке:** [cbor.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:15796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15796)

Источник: [cbor.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:15796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15796)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:712 (tinycbor: cbor_value_to_pretty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:15796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15796)


<a id="method-capi_e28bd8f6a1c33db7"></a>
## `cbor_value_to_pretty_advance`

Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream `out`. Если возникает ошибка, эта function возвращает error code, аналогичный CborParsing.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@FILE` | Файловый поток C, используемый операцией. † |
| `value` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_advance ( FILE * out , CborValue * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_to_pretty_advance`](../document.lm2#L15776):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

са: cbor_value_to_pretty(), cbor_value_to_pretty_stream(), cbor_value_to_json_advance()

</details>

**Реализация C:** [cborpretty_stdio.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-63)

Источник: [cborpretty_stdio.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-51) · [cbor.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:15767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15767)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:711 (tinycbor: cbor_value_to_pretty_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:15767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15767)


<a id="method-capi_4a8e7fb84e3628b4"></a>
## `cbor_value_to_pretty_advance_flags`

Для следующего API требуется размещенная реализация C (используется FILE*).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@FILE` | Файловый поток C, используемый операцией. † |
| `value` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `flags` | `int` | Параметры форматирования читаемого текстового представления CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_advance_flags ( FILE * out , CborValue * value , int flags )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_to_pretty_advance_flags`](../document.lm2#L15791):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream `out`. Если возникает ошибка, эта function возвращает error code, аналогичный CborParsing.

Текстовым представлением можно управлять с помощью parameter `flags` (дополнительную информацию см. в разделе CborPrettyFlags).

Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

са: cbor_value_to_pretty_stream(), cbor_value_to_pretty(), cbor_value_to_json_advance()

</details>

**Реализация C:** [cborpretty_stdio.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-83)

Источник: [cborpretty_stdio.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-68) · [cbor.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15781) · [cbor.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-710) · [Адаптер LMX: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15781) · [cborpretty_stdio.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-68) · [cbor.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15781)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:710 (tinycbor: cbor_value_to_pretty_advance_flags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-710) · [Адаптер LMX: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15781)


<a id="method-capi_2074081b3bf81f81"></a>
## `cbor_value_to_pretty_stream`

Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream, вызывая `streamFunction.`. В случае возникновения ошибки эта function возвращает error code, аналогичный CborParsing.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamFunction` | `CborStreamFunction` | Обработчик вывода фрагментов читаемого текстового представления CBOR. † |
| `token` | `@` | Контекст приложения, передаваемый пользовательскому обработчику чтения, записи или вывода CBOR этой операции. † |
| `value` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `flags` | `int` | Параметры форматирования читаемого текстового представления CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_stream ( CborStreamFunction streamFunction , void * token , CborValue * value , int flags )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_to_pretty_stream`](../document.lm2#L15439):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Текстовым представлением можно управлять с помощью parameter `flags` (дополнительную информацию см. в разделе CborPrettyFlags).

Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

function `streamFunction` будет вызываться со значением `token` в качестве первого parameter и string format в стиле printf в качестве второго, с переменным количеством дополнительных parameter.

са: cbor_value_to_pretty(), cbor_value_to_json_advance()

</details>

**Реализация C:** [cborpretty.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=ru#line-578)

Источник: [cborpretty.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=ru#line-558) · [cbor.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:15424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15424) · [cborpretty.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=ru#line-558)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:706 (tinycbor: cbor_value_to_pretty_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:15424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15424)


<a id="method-capi_d1d1b3736292a29c"></a>
## `cbor_value_validate`

Выполняет полную проверку, управляемую параметрами `flags`, stream CBOR, на который указывает `it`, и возвращает найденную ошибку. Если ошибка не обнаружена, возвращается CborNoError, и приложение может перебирать элементы с уверенностью, что во время анализа не возникнет никаких ошибок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `flags` | `uint32_t` | Проверки и ограничения CBOR, применяемые к закодированному элементу. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_validate ( const CborValue * it , uint32_t flags )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_validate`](../document.lm2#L16163):**

```lm2
document\binary\tinycbor\cbor_value_validate(input_it input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если `flags` — CborValidateBasic, результат должен быть таким же, как cbor_value_validate_basic().

Эта function имеет те же требования к времени и memory, что и cbor_value_advance() и cbor_value_validate_basic().

sa: CborValidationFlags, cbor_value_validate_basic(), cbor_value_advance()

</details>

**Реализация C:** [cborvalidation.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=ru#line-640)

Источник: [cborvalidation.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=ru#line-626) · [cbor.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:16153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16153) · [cborvalidation.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=ru#line-626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:680 (tinycbor: cbor_value_validate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:16153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16153)


<a id="method-capi_f6842a0b06e031f2"></a>
## `cbor_value_validate_basic`

Выполняет базовую проверку stream CBOR, на который указывает `it`, и возвращает найденную ошибку. Если ошибка не обнаружена, возвращается CborNoError, и приложение может перебирать элементы с уверенностью, что во время анализа не возникнет никаких других ошибок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `const: @CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_validate_basic ( const CborValue * it )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_validate_basic`](../document.lm2#L16267):**

```lm2
document\binary\tinycbor\cbor_value_validate_basic(input_it)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовая проверка проверяет:
- отсутствие неопределенных byte дополнительной информации;
- правильность формирования всех чисел, длин и простых значений;
- содержимое string соответствует заявленным размерам;
- array и карты содержат количество элементов, о которых они сообщают;

Дополнительные проверки см. в cbor_value_validate().

Эта function имеет те же требования к времени и memory, что и cbor_value_advance().

са: cbor_value_validate(), cbor_value_advance()

</details>

**Реализация C:** [cborparser.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-433)

Источник: [cborparser.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-414) · [cbor.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:16259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16259)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:358 (tinycbor: cbor_value_validate_basic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:16259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16259)
