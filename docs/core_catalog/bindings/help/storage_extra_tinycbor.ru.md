# storage_extra:tinycbor — справка по методам

Закреплённая версия исходников: `CMake project 7.2, library VERSION 0.7.2; pinned snapshot`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`cbor_encode_boolean`](../document.lm2#L15442):**

```lm2
document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255)

Источник: [cbor.h:255](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L255)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L255)


<a id="method-capi_9897ab74852ae1c3"></a>
## `cbor_encode_byte_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `string` | `const_uint8_t_ptr` | Исходные байты для кодирования в байтовую строку CBOR. † |
| `length` | `size_t` | Длина переданной строки или закодированных данных в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_byte_string ( CborEncoder * encoder , const uint8_t * string , size_t length )
```

Добавляет string byte `string` длиной `length` к stream CBOR, предоставленному `encoder.` CBOR . string byte представляют собой произвольные необработанные данные.

**Нативный результат:** `CborError`.

са: cbor_encode_text_stringz, cbor_encode_text_string

**Форма вызова [`cbor_encode_byte_string`](../document.lm2#L15375):**

```lm2
document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-463)

Источник: [cborencoder.c:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L457) · [cbor.h:251](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L251) · [cborencoder.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L457)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L251)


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

**Форма вызова [`cbor_encode_double`](../document.lm2#L15399):**

```lm2
document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267)

Источник: [cbor.h:267](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L267)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L267)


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

**Форма вызова [`cbor_encode_float`](../document.lm2#L15411):**

```lm2
document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265)

Источник: [cbor.h:265](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L265)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L265)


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

**Форма вызова [`cbor_encode_float_as_half_float`](../document.lm2#L15417):**

```lm2
document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder_float.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=ru#line-32)

Источник: [cbor.h:264](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L264)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_float_as_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L264)


<a id="method-capi_7a72603aae96a3cf"></a>
## `cbor_encode_floating_point`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `fpType` | `CborType` | Ширина и тип числа CBOR с плавающей точкой для трактовки и кодирования переданных байтов. † |
| `value` | `const_void_ptr` | Адрес представления числа с плавающей точкой для кодирования с шириной, выбранной этой операцией. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_floating_point ( CborEncoder * encoder , CborType fpType , const void * value )
```

Добавляет значение с плавающей запятой type `fpType`, на которое указывает значение \a, к stream CBOR, предоставленному `encoder.`. Значение `fpType` должно быть одним из CborHalfFloatType, CborFloatType или CborDoubleType, в противном случае поведение этой function не определено.

Эта function полезна для кода, который должен передавать значения с плавающей запятой, но не желает иметь фактический код с плавающей запятой.

**Нативный результат:** `CborError`.

са: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

**Форма вызова [`cbor_encode_floating_point`](../document.lm2#L15314):**

```lm2
document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-409)

Источник: [cborencoder.c:398](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L398) · [cbor.h:252](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L252) · [cborencoder.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_floating_point](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L252)


<a id="method-capi_516d0e40f68be172"></a>
## `cbor_encode_half_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `const_void_ptr` | Адрес представления числа с плавающей точкой для кодирования с шириной, выбранной этой операцией. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_half_float ( CborEncoder * encoder , const void * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_half_float`](../document.lm2#L15387):**

```lm2
document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262)

Источник: [cbor.h:262](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L262)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L262)


<a id="method-capi_870a3e6cf75adef5"></a>
## `cbor_encode_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `int64_t` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_int ( CborEncoder * encoder , int64_t value )
```

Добавляет подписанное битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

**Нативный результат:** `CborError`.

са: cbor_encode_negative_int, cbor_encode_uint

**Форма вызова [`cbor_encode_int`](../document.lm2#L15430):**

```lm2
document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-372)

Источник: [cborencoder.c:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L366) · [cbor.h:244](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L244) · [cborencoder.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L244)


<a id="method-capi_804ef0db8e4520bf"></a>
## `cbor_encode_negative_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `absolute_value` | `uint64_t` | Модуль кодируемого отрицательного целого; ноль обозначает специальный модуль 2^64. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_negative_int ( CborEncoder * encoder , uint64_t absolute_value )
```

Добавляет отрицательное integer 64, абсолютное значение которого равно \a absolute_value, к stream CBOR, предоставленному `encoder.`.

Если значение `absolute_value` равно нулю, эта function кодирует -2^64.

**Нативный результат:** `CborError`.

са: cbor_encode_uint, cbor_encode_int

**Форма вызова [`cbor_encode_negative_int`](../document.lm2#L15529):**

```lm2
document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-361)

Источник: [cborencoder.c:353](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L353) · [cbor.h:245](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L245) · [cborencoder.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L353)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_negative_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L245)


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

**Форма вызова [`cbor_encode_null`](../document.lm2#L15994):**

```lm2
document\binary\tinycbor\cbor_encode_null(input_encoder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257)

Источник: [cbor.h:257](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L257)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_null](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L257)


<a id="method-capi_19d3364e050caf23"></a>
## `cbor_encode_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `raw` | `const_uint8_t_ptr` | Уже закодированные байты CBOR для добавления в выходной поток. † |
| `length` | `size_t` | Длина переданной строки или закодированных данных в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_raw ( CborEncoder * encoder , const uint8_t * raw , size_t length )
```

Помещает данные длиной `length` из `raw` в buffer кодирования \a encoder. Эту function можно использовать, если вы сохранили данные в кодировке CBOR и хотите поместить их в текущий buffer кодирования. Помните, что вы несете ответственность за достоверность данных в `raw` и за то, чтобы достоверность результирующего stream после этой операции оставалась действительной.

**Нативный результат:** `CborError`.

sa: CborError cbor_encode_byte_string

**Форма вызова [`cbor_encode_raw`](../document.lm2#L15360):**

```lm2
document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-489)

Источник: [cborencoder.c:480](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L480) · [cbor.h:253](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L253) · [cborencoder.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_raw](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L253)


<a id="method-capi_f09bcc52bab29783"></a>
## `cbor_encode_simple_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `uint8_t` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_simple_value ( CborEncoder * encoder , uint8_t value )
```

Добавляет значение CBOR Simple Type `value` к stream CBOR, предоставленному кодировщиком.

Эта function может вернуть ошибку CborErrorIllegalSimpleType, если переменная `value` содержит число, которое не является допустимым простым type.

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_simple_value`](../document.lm2#L15554):**

```lm2
document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-388)

Источник: [cborencoder.c:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L381) · [cbor.h:246](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L246) · [cborencoder.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_simple_value](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L246)


<a id="method-capi_3c731a0a6687cfab"></a>
## `cbor_encode_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `tag` | `CborTag` | Номер семантического тега CBOR, записываемого перед помеченным элементом. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_tag ( CborEncoder * encoder , CborTag tag )
```

Добавляет тег CBOR `tag` к stream CBOR, предоставленному `encoder.`.

**Нативный результат:** `CborError`.

sa: CborTag

**Форма вызова [`cbor_encode_tag`](../document.lm2#L15297):**

```lm2
document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-432)

Источник: [cborencoder.c:427](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L427) · [cbor.h:247](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L247) · [cborencoder.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L427)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L247)


<a id="method-capi_0a4e4e1df444fd28"></a>
## `cbor_encode_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина переданной строки или закодированных данных в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_text_string ( CborEncoder * encoder , const char * string , size_t length )
```

Добавляет текстовую string `string` длины `length` к stream CBOR, предоставленному `encoder.` CBOR , требуется, чтобы `string` был действительным UTF-8, , но TinyCBOR не выполняет проверку правильности.

**Нативный результат:** `CborError`.

sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

**Форма вызова [`cbor_encode_text_string`](../document.lm2#L15342):**

```lm2
document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-475)

Источник: [cborencoder.c:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L468) · [cbor.h:248](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L248) · [cborencoder.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L468)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L248)


<a id="method-capi_2c514d2518f2afbb"></a>
## `cbor_encode_text_stringz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_text_stringz ( CborEncoder * encoder , const char * string )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_encode_text_stringz`](../document.lm2#L15326):**

```lm2
document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249)

Источник: [cbor.h:249](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_text_stringz](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L249)


<a id="method-capi_0b001572144f2387"></a>
## `cbor_encode_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `value` | `uint64_t` | Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encode_uint ( CborEncoder * encoder , uint64_t value )
```

Добавляет unsigned битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

**Нативный результат:** `CborError`.

са: cbor_encode_negative_int, cbor_encode_int

**Форма вызова [`cbor_encode_uint`](../document.lm2#L15541):**

```lm2
document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-348)

Источник: [cborencoder.c:342](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L342) · [cbor.h:243](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L243) · [cborencoder.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L342)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_uint](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L243)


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

**Форма вызова [`cbor_encode_undefined`](../document.lm2#L15999):**

```lm2
document\binary\tinycbor\cbor_encode_undefined(input_encoder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259)

Источник: [cbor.h:259](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L259)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_undefined](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L259)


<a id="method-capi_ff38cfdaaceea25a"></a>
## `cbor_encoder_close_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `containerEncoder` | `@const_CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

Начиная с версии 0.5, эта function проверяет правильность количества элементов (или пар элементов, в случае карты). Вместо этого больше нет необходимости вызывать cbor_encoder_close_container_checked().

**Нативный результат:** `CborError`.

са: cbor_encoder_create_array(), cbor_encoder_create_map()

**Форма вызова [`cbor_encoder_close_container`](../document.lm2#L15492):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-580)

Источник: [cborencoder.c:568](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L568) · [cbor.h:272](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L272)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_close_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L272)


<a id="method-capi_3be371876f420812"></a>
## `cbor_encoder_close_container_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `containerEncoder` | `@const_CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container_checked ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

**Нативный результат:** `CborError`.

устарел:

Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

До версии 0.5, cbor_encoder_close_container()  не проверял количество добавленных элементов. Начиная с этой версии, это так, и теперь cbor_encoder_close_container_checked() больше не нужен.

са: cbor_encoder_create_array(), cbor_encoder_create_map()

**Форма вызова [`cbor_encoder_close_container_checked`](../document.lm2#L15498):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder_close_container_checked.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-48)

Источник: [cborencoder_close_container_checked.c:34](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder_close_container_checked.c#L34) · [cbor.h:273](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L273)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_close_container_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L273)


<a id="method-capi_b6416bcee224a875"></a>
## `cbor_encoder_create_array`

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

Создает array CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `arrayEncoder`, чтобы элементы можно было добавлять в array с помощью function CborEncoder. array необходимо завершить вызовом cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `arrayEncoder`.

Количество элементов, вставленных в array, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании array количество элементов неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создан array неопределенной длины.

**Нативный результат:** `CborError`.

са: cbor_encoder_create_map

**Форма вызова [`cbor_encoder_create_array`](../document.lm2#L15460):**

```lm2
document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-537)

Источник: [cborencoder.c:523](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L523) · [cbor.h:270](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L270) · [cborencoder.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L523)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_create_array](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L270)


<a id="method-capi_51dca7d4afcb8b06"></a>
## `cbor_encoder_create_map`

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

Создает карту CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `mapEncoder`, чтобы элементы можно было добавлять на карту с помощью function CborEncoder. Сопоставление должно быть завершено путем вызова cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `mapEncoder`.

Количество пар элементов, вставленных в карту, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании карты число неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создана карта неопределенной длины.

Ограничение реализации: TinyCBOR не может кодировать в stream более SIZE_MAX/2
 пар ключ-значение. Если длина `length` больше этого значения (и не равна `CborIndefiniteLength`), эта function возвращает ошибку CborErrorDataTooLarge.

**Нативный результат:** `CborError`.

са: cbor_encoder_create_array

**Форма вызова [`cbor_encoder_create_map`](../document.lm2#L15477):**

```lm2
document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-561)

Источник: [cborencoder.c:542](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L542) · [cbor.h:271](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L271) · [cborencoder.c:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L542)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_create_map](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L271)


<a id="method-capi_b4614a8ac8da2f6c"></a>
## `cbor_encoder_get_buffer_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@const_CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |
| `buffer` | `const_uint8_t_ptr` | Начало целевого буфера кодирования CBOR. † |

**Тип результата LMX:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_buffer_size ( const CborEncoder * encoder , const uint8_t * buffer )
```

**Нативный результат:** `size_t`.

**Форма вызова [`cbor_encoder_get_buffer_size`](../document.lm2#L15623):**

```lm2
document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280)

Источник: [cbor.h:280](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_get_buffer_size](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L280)


<a id="method-capi_a902960495df5f9d"></a>
## `cbor_encoder_get_extra_bytes_needed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoder` | `@const_CborEncoder` | Состояние кодера CBOR для записи значений и контейнеров. † |

**Тип результата LMX:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_extra_bytes_needed ( const CborEncoder * encoder )
```

**Нативный результат:** `size_t`.

**Форма вызова [`cbor_encoder_get_extra_bytes_needed`](../document.lm2#L16057):**

```lm2
document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285)

Источник: [cbor.h:285](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_get_extra_bytes_needed](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L285)


<a id="method-capi_1cbc8a834cc08c9e"></a>
## `cbor_encoder_init`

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

Инициализирует structure CborEncoder `encoder`, указывая ее на buffer \a buffer размера `size.`. field `flags` в настоящее время не используется и должно быть равно нулю.

**Нативный результат:** `void`.

**Форма вызова [`cbor_encoder_init`](../document.lm2#L15515):**

```lm2
document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-195)

Источник: [cborencoder.c:190](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L190) · [cbor.h:241](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L241) · [cborencoder.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_init](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L241)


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

**Форма вызова [`cbor_encoder_init_writer`](../document.lm2#L15284):**

```lm2
document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborencoder.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

Источник: [cbor.h:242](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L242) · [cborencoder.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L203)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_init_writer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L242)


<a id="method-capi_af53907239dc3b15"></a>
## `cbor_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `CborError` | Код ошибки CBOR, поясняющий текст которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
CBOR_API const char * cbor_error_string ( CborError error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cbor_error_string`](../document.lm2#L15153):**

```lm2
document\binary\tinycbor\cbor_error_string(input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborerrorstrings.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborerrorstrings.c&lang=ru#line-80)

Источник: [cbor.h:206](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L206)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_error_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L206)


<a id="method-capi_7bc3525d35c88fd2"></a>
## `cbor_parser_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_uint8_t_ptr` | Закодированный поток байтов CBOR для разбора. † |
| `size` | `size_t` | Число доступных закодированных байтов CBOR. † |
| `flags` | `uint32_t` | Глобальные флаги анализатора CBOR, управляющие декодированием. † |
| `parser` | `@CborParser` | Состояние разбора закодированного документа CBOR. † |
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_parser_init ( const uint8_t * buffer , size_t size , uint32_t flags , CborParser * parser , CborValue * it )
```

Инициализирует анализатор CBOR для анализа byte `size`, начинающихся с buffer \a. При анализе будут использоваться flag, установленные в `flags.`. iterator для первого элемента возвращается в `it.`.

structure `parser` должна оставаться допустимой на протяжении всего процесса декодирования. Совместное использование одного CborParser несколькими thread, выполняющими итерацию одновременно, не является thread-safe, но object можно скопировать, чтобы несколько thread могли выполнять итерацию.

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_parser_init`](../document.lm2#L15271):**

```lm2
document\binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-336)

Источник: [cborparser.c:326](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L326) · [cbor.h:355](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L355) · [cborparser.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborparser.c#L326)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_parser_init](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L355)


<a id="method-capi_f644a2459f438ebc"></a>
## `cbor_parser_init_reader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ops` | `@const_struct_CborParserOperations` | Таблица пользовательских операций ввода, из которой разборщик CBOR получает закодированные байты. † |
| `parser` | `@CborParser` | Состояние разбора закодированного документа CBOR. † |
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `token` | `@` | Контекст приложения, передаваемый пользовательскому обработчику чтения, записи или вывода CBOR этой операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_parser_init_reader ( const struct CborParserOperations * ops , CborParser * parser , CborValue * it , void * token )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_parser_init_reader`](../document.lm2#L15984):**

```lm2
document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-348)

Источник: [cbor.h:356](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_parser_init_reader](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)


<a id="method-capi_2937b388cc5104b3"></a>
## `cbor_value_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_advance ( CborValue * it )
```

Перемещает значение CBOR `it` на один элемент, пропуская контейнеры. В отличие от cbor_value_advance_fixed(), эту function можно вызвать для значения CBOR любого type. Однако, если type является контейнер (карта или array) или string с фрагментированной payload, эта function не будет выполняться за постоянное время и будет рекурсивно обращаться к самой себе (она будет выполняться за время O(n) для количества элементов или фрагментов и будет использовать memory O(n) для количества вложенных контейнеров).

Количество рекурсий может быть ограничено во время компиляции, чтобы избежать исчерпания stack в системах с ограничениями.

**Нативный результат:** `CborError`.

са: cbor_value_at_end(), cbor_value_advance_fixed(), cbor_value_enter_container(), cbor_value_leave_container()

**Форма вызова [`cbor_value_advance`](../document.lm2#L16013):**

```lm2
document\binary\tinycbor\cbor_value_advance(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-506)

Источник: [cborparser.c:492](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L492) · [cbor.h:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_advance](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)


<a id="method-capi_784ecb09187f3ec5"></a>
## `cbor_value_advance_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_advance_fixed ( CborValue * it )
```

Перемещает значение CBOR `it` на одну позицию фиксированного размера. К type фиксированного размера относятся: integer, теги, простые type (включая boolean, нулевые и неопределенные значения) и type с плавающей запятой.

Если type не имеет фиксированного размера, эта function имеет неопределенное поведение. Перед вызовом этой function код должен быть уверен, что текущий type является одним из type фиксированного размера. Эта function предусмотрена, поскольку она может гарантировать, что она выполняется за постоянное время (O(1)).

Если вызывающая сторона не может определить, является ли type фиксированным или нет, вместо этого код может использовать function cbor_value_advance().

**Нативный результат:** `CborError`.

са: cbor_value_at_end(), cbor_value_advance(), cbor_value_enter_container(), cbor_value_leave_container()

**Форма вызова [`cbor_value_advance_fixed`](../document.lm2#L16020):**

```lm2
document\binary\tinycbor\cbor_value_advance_fixed(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-454)

Источник: [cborparser.c:439](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L439) · [cbor.h:365](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_advance_fixed](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)


<a id="method-capi_1af0653482f65322"></a>
## `cbor_value_at_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_at_end ( const CborValue * it )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_at_end`](../document.lm2#L16088):**

```lm2
document\binary\tinycbor\cbor_value_at_end(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360)

Источник: [cbor.h:360](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_at_end](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)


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

**Форма вызова [`cbor_value_begin_string_iteration`](../document.lm2#L16042):**

```lm2
document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533)

Источник: [cbor.h:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_begin_string_iteration](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)


<a id="method-capi_096c8c82958c03c6"></a>
## `cbor_value_calculate_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает длину декодированной строки или её текущей части в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_calculate_string_length ( const CborValue * value , size_t * length )
```

Вычисляет длину byte или текстовой string, на которую указывает `value`, и сохраняет ее в `len.`. Если iterator `value` не указывает на текстовую string или string byte, поведение не определено, поэтому проверка осуществляется с помощью \ref cbor_value_get_type, с помощью `cbor_value_is_text_string` или \ref. Рекомендуется cbor_value_is_byte_string.

Эта function отличается от cbor_value_get_string_length() тем, что она вычисляет длину даже для string, отправленных частями. По этой причине эта function не может выполняться за постоянное время (она будет выполняться за время O(n) в зависимости от количества фрагментов). Он использует постоянную memory (O(1)).

**Нативный результат:** `CborError`.

Примечание. На платформах с bit 32 эта function вернет состояние ошибки \ref CborErrorDataTooLarge, если stream указывает длину, которая слишком велика для размещения в bit 32.

са: cbor_value_get_string_length(), cbor_value_copy_text_string(), cbor_value_copy_byte_string(), cbor_value_is_length_known()

**Форма вызова [`cbor_value_calculate_string_length`](../document.lm2#L15889):**

```lm2
document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-954)

Источник: [cborparser.c:936](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L936) · [cbor.h:491](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491) · [cborparser.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborparser.c#L936)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_calculate_string_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491)


<a id="method-capi_05cab97bd7031e86"></a>
## `cbor_value_copy_byte_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@uint8_t` | Целевой буфер для записи содержимого декодированной строки. † |
| `buflen` | `@size_t` | На входе — вместимость целевого буфера в байтах; принимает длину строки, требуемую или скопированную операцией. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_byte_string ( const CborValue * value , uint8_t * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_copy_byte_string`](../document.lm2#L15953):**

```lm2
document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499)

Источник: [cbor.h:499](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_copy_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)


<a id="method-capi_d0c93f6cd720fd8a"></a>
## `cbor_value_copy_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@char` | Целевой буфер для записи содержимого декодированной строки. † |
| `buflen` | `@size_t` | На входе — вместимость целевого буфера в байтах; принимает длину строки, требуемую или скопированную операцией. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_text_string ( const CborValue * value , char * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_copy_text_string`](../document.lm2#L15743):**

```lm2
document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493)

Источник: [cbor.h:493](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_copy_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)


<a id="method-capi_e9508f1d1f19ca9e"></a>
## `cbor_value_dup_byte_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@@uint8_t` | Принимает выделенную копию декодированной строки. † |
| `buflen` | `@size_t` | Принимает длину скопированной строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_byte_string ( const CborValue * value , uint8_t * * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_dup_byte_string`](../document.lm2#L15863):**

```lm2
document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512)

Источник: [cbor.h:512](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_dup_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)


<a id="method-capi_02b53f8dda3c1959"></a>
## `cbor_value_dup_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `buffer` | `@@char` | Принимает выделенную копию декодированной строки. † |
| `buflen` | `@size_t` | Принимает длину скопированной строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_text_string ( const CborValue * value , char * * buffer , size_t * buflen , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_dup_text_string`](../document.lm2#L15847):**

```lm2
document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506)

Источник: [cbor.h:506](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_dup_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)


<a id="method-capi_2c632f573490ee80"></a>
## `cbor_value_enter_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `recursed` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_enter_container ( const CborValue * it , CborValue * recursed )
```

Создает iterator CborValue, указывающий на первый элемент контейнера, представленный `it`, и сохраняет его в `recursed.`. object контейнера `it` необходимо сохранить и снова передать в cbor_value_leave_container(), чтобы продолжить обход этого контейнера.

iterator `it` CborValue должен указывать на контейнер.

**Нативный результат:** `CborError`.

са: cbor_value_is_container(), cbor_value_leave_container(), cbor_value_advance()

**Форма вызова [`cbor_value_enter_container`](../document.lm2#L15727):**

```lm2
document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-569)

Источник: [cborparser.c:559](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L559) · [cbor.h:369](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_enter_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)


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

**Форма вызова [`cbor_value_finish_string_iteration`](../document.lm2#L16047):**

```lm2
document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541)

Источник: [cbor.h:541](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_finish_string_iteration](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L541)


<a id="method-capi_f3637be11f866796"></a>
## `cbor_value_get_array_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает число элементов массива CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_array_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_array_length`](../document.lm2#L15895):**

```lm2
document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570)

Источник: [cbor.h:570](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_array_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)


<a id="method-capi_a607f29694608a30"></a>
## `cbor_value_get_boolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@native_bool` | Принимает декодированное логическое значение. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_boolean ( const CborValue * value , bool * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_boolean`](../document.lm2#L15831):**

```lm2
document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393)

Источник: [cbor.h:393](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)


<a id="method-capi_745d8feb8134ec17"></a>
## `cbor_value_get_byte_string_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `bufferptr` | `const_uint8_t_ptr_ptr` | Принимает адрес текущей части декодируемой строки во входных закодированных данных. † |
| `len` | `@size_t` | Принимает размер текущей части строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_byte_string_chunk ( const CborValue * value , const uint8_t * * bufferptr , size_t * len , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_byte_string_chunk`](../document.lm2#L15688):**

```lm2
document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555)

Источник: [cbor.h:555](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_byte_string_chunk](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)


<a id="method-capi_f4720e281781dbf1"></a>
## `cbor_value_get_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_double ( const CborValue * value , double * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_double`](../document.lm2#L15755):**

```lm2
document\binary\tinycbor\cbor_value_get_double(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626)

Источник: [cbor.h:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)


<a id="method-capi_b567ed393663c1b9"></a>
## `cbor_value_get_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@float` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_float ( const CborValue * value , float * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_float`](../document.lm2#L15767):**

```lm2
document\binary\tinycbor\cbor_value_get_float(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614)

Источник: [cbor.h:614](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)


<a id="method-capi_92141182197db987"></a>
## `cbor_value_get_half_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_half_float ( const CborValue * value , void * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_half_float`](../document.lm2#L15700):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602)

Источник: [cbor.h:602](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)


<a id="method-capi_05129816d65d6dbc"></a>
## `cbor_value_get_half_float_as_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@float` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_get_half_float_as_float ( const CborValue * value , float * result )
```

Извлекает значение CBOR с плавающей запятой половинной точности (bit 16), на которое указывает значение \a, преобразует его в float и сохраняет в `result.`. Если iterator `value` не указывает на значение с плавающей запятой половинной точности, поведение не определено, поэтому проверка с помощью \ref Рекомендуется cbor_value_get_type или `cbor_value_is_half_float`.

**Нативный результат:** `CborError`.

са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

**Форма вызова [`cbor_value_get_half_float_as_float`](../document.lm2#L15777):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser_float.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-40)

Источник: [cborparser_float.c:32](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser_float.c#L32) · [cbor.h:601](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_half_float_as_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)


<a id="method-capi_0b05eaa3e1907afb"></a>
## `cbor_value_get_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int ( const CborValue * value , int * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_int`](../document.lm2#L15789):**

```lm2
document\binary\tinycbor\cbor_value_get_int(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441)

Источник: [cbor.h:441](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)


<a id="method-capi_2094ede705034a7d"></a>
## `cbor_value_get_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int64 ( const CborValue * value , int64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_int64`](../document.lm2#L15810):**

```lm2
document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432)

Источник: [cbor.h:432](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_int64](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)


<a id="method-capi_0a8987391e21c175"></a>
## `cbor_value_get_int64_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int64_checked ( const CborValue * value , int64_t * result )
```

Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

В отличие от `cbor_value_get_int64`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае используйте либо cbor_value_get_uint64() (если число положительное), либо cbor_value_get_raw_integer().

**Нативный результат:** `CborError`.

са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

**Форма вызова [`cbor_value_get_int64_checked`](../document.lm2#L15819):**

```lm2
document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-803)

Источник: [cborparser.c:788](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L788) · [cbor.h:450](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_int64_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)


<a id="method-capi_15184935148ab459"></a>
## `cbor_value_get_int_checked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@int` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int_checked ( const CborValue * value , int * result )
```

Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

В отличие от `cbor_value_get_int`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае для получения значения используйте одну из других integer function.

**Нативный результат:** `CborError`.

са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64(),
cbor_value_get_uint64(), cbor_value_get_int64_checked(), cbor_value_get_raw_integer()

**Форма вызова [`cbor_value_get_int_checked`](../document.lm2#L15798):**

```lm2
document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-843)

Источник: [cborparser.c:828](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L828) · [cbor.h:451](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_int_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)


<a id="method-capi_8136ee58bd80c5ba"></a>
## `cbor_value_get_map_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает число пар ключ/значение в карте CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_map_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_map_length`](../document.lm2#L15901):**

```lm2
document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583)

Источник: [cbor.h:583](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_map_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)


<a id="method-capi_50ebc140b4cc9e85"></a>
## `cbor_value_get_next_byte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `const_uint8_t_ptr`.

```c
CBOR_INLINE_API const uint8_t * cbor_value_get_next_byte ( const CborValue * it )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`cbor_value_get_next_byte`](../document.lm2#L16079):**

```lm2
document\binary\tinycbor\cbor_value_get_next_byte(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362)

Источник: [cbor.h:362](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_next_byte](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)


<a id="method-capi_70abbdab3e416886"></a>
## `cbor_value_get_raw_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@uint64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_raw_integer ( const CborValue * value , uint64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_raw_integer`](../document.lm2#L15919):**

```lm2
document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418)

Источник: [cbor.h:418](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_raw_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)


<a id="method-capi_b5abf7e95ffd8633"></a>
## `cbor_value_get_simple_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_simple_type ( const CborValue * value , uint8_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_simple_type`](../document.lm2#L15937):**

```lm2
document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403)

Источник: [cbor.h:403](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_simple_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)


<a id="method-capi_2346d1c8bc5f4324"></a>
## `cbor_value_get_string_chunk_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `len` | `@size_t` | Принимает длину декодированной строки или её текущей части в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_chunk_size ( const CborValue * value , size_t * len )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_string_chunk_size`](../document.lm2#L15875):**

```lm2
document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520)

Источник: [cbor.h:520](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_string_chunk_size](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)


<a id="method-capi_c2df0e994bc29db2"></a>
## `cbor_value_get_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `length` | `@size_t` | Принимает длину декодированной строки или её текущей части в байтах. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_length ( const CborValue * value , size_t * length )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_string_length`](../document.lm2#L15907):**

```lm2
document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473)

Источник: [cbor.h:473](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_string_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)


<a id="method-capi_475fe9fe7f66dbfe"></a>
## `cbor_value_get_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@CborTag` | Принимает номер текущего семантического тега CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_tag ( const CborValue * value , CborTag * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_tag`](../document.lm2#L15712):**

```lm2
document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459)

Источник: [cbor.h:459](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)


<a id="method-capi_7bd60831b10373ad"></a>
## `cbor_value_get_text_string_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `bufferptr` | `const_char_ptr_ptr` | Принимает адрес текущей части декодируемой строки во входных закодированных данных. † |
| `len` | `@size_t` | Принимает размер текущей части строки в байтах. † |
| `next` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_text_string_chunk ( const CborValue * value , const char * * bufferptr , size_t * len , CborValue * next )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_text_string_chunk`](../document.lm2#L15639):**

```lm2
document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549)

Источник: [cbor.h:549](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_text_string_chunk](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)


<a id="method-capi_e5c03f8959c5fb01"></a>
## `cbor_value_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborType`.

```c
CBOR_INLINE_API CborType cbor_value_get_type ( const CborValue * value )
```

**Нативный результат:** `CborType`.

**Форма вызова [`cbor_value_get_type`](../document.lm2#L16102):**

```lm2
document\binary\tinycbor\cbor_value_get_type(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381)

Источник: [cbor.h:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)


<a id="method-capi_466b0b88fb304026"></a>
## `cbor_value_get_uint64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `result` | `@uint64_t` | Место для результата операции. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_uint64 ( const CborValue * value , uint64_t * result )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_get_uint64`](../document.lm2#L15925):**

```lm2
document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425)

Источник: [cbor.h:425](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_get_uint64](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)


<a id="method-capi_8f3aa4c4a6a23c81"></a>
## `cbor_value_is_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_array ( const CborValue * value )
```

Карты и array

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_array`](../document.lm2#L16112):**

```lm2
document\binary\tinycbor\cbor_value_is_array(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565)

Источник: [cbor.h:564](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L564) · [cbor.h:565](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_array](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)


<a id="method-capi_2ac31514c16c4bb6"></a>
## `cbor_value_is_boolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_boolean ( const CborValue * value )
```

логические значения

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_boolean`](../document.lm2#L16118):**

```lm2
document\binary\tinycbor\cbor_value_is_boolean(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391)

Источник: [cbor.h:390](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L390) · [cbor.h:391](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)


<a id="method-capi_a67b2cea9c83f642"></a>
## `cbor_value_is_byte_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_byte_string ( const CborValue * value )
```

Струны

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_byte_string`](../document.lm2#L16124):**

```lm2
document\binary\tinycbor\cbor_value_is_byte_string(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468)

Источник: [cbor.h:467](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L467) · [cbor.h:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)


<a id="method-capi_3aa2c0b16a842617"></a>
## `cbor_value_is_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_container ( const CborValue * it )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_container`](../document.lm2#L16093):**

```lm2
document\binary\tinycbor\cbor_value_is_container(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367)

Источник: [cbor.h:367](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)


<a id="method-capi_32d87554f8cac0c0"></a>
## `cbor_value_is_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_double ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_double`](../document.lm2#L16129):**

```lm2
document\binary\tinycbor\cbor_value_is_double(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624)

Источник: [cbor.h:624](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)


<a id="method-capi_f2ffd961da556af2"></a>
## `cbor_value_is_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_float ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_float`](../document.lm2#L16134):**

```lm2
document\binary\tinycbor\cbor_value_is_float(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612)

Источник: [cbor.h:612](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)


<a id="method-capi_0f41aa2e09f7fe52"></a>
## `cbor_value_is_half_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_half_float ( const CborValue * value )
```

floating point

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_half_float`](../document.lm2#L16140):**

```lm2
document\binary\tinycbor\cbor_value_is_half_float(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599)

Источник: [cbor.h:598](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L598) · [cbor.h:599](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)


<a id="method-capi_774c9801f967b7b7"></a>
## `cbor_value_is_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_integer ( const CborValue * value )
```

integer

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_integer`](../document.lm2#L16146):**

```lm2
document\binary\tinycbor\cbor_value_is_integer(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411)

Источник: [cbor.h:410](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L410) · [cbor.h:411](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)


<a id="method-capi_c1957140e474c03a"></a>
## `cbor_value_is_length_known`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_length_known ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_length_known`](../document.lm2#L16151):**

```lm2
document\binary\tinycbor\cbor_value_is_length_known(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453)

Источник: [cbor.h:453](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_length_known](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)


<a id="method-capi_abfe3251c653b054"></a>
## `cbor_value_is_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_map ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_map`](../document.lm2#L16156):**

```lm2
document\binary\tinycbor\cbor_value_is_map(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567)

Источник: [cbor.h:567](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_map](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)


<a id="method-capi_21099cffbce46150"></a>
## `cbor_value_is_negative_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_negative_integer ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_negative_integer`](../document.lm2#L16161):**

```lm2
document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415)

Источник: [cbor.h:415](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_negative_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)


<a id="method-capi_af63011461e99dd4"></a>
## `cbor_value_is_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_null ( const CborValue * value )
```

Нулевой и неопределенный type

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_null`](../document.lm2#L16167):**

```lm2
document\binary\tinycbor\cbor_value_is_null(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385)

Источник: [cbor.h:384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L384) · [cbor.h:385](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_null](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)


<a id="method-capi_ebcbf7e0173784de"></a>
## `cbor_value_is_simple_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_simple_type ( const CborValue * value )
```

Простые type

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_simple_type`](../document.lm2#L16173):**

```lm2
document\binary\tinycbor\cbor_value_is_simple_type(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401)

Источник: [cbor.h:400](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L400) · [cbor.h:401](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_simple_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)


<a id="method-capi_71b4abcc695ccfdd"></a>
## `cbor_value_is_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_tag ( const CborValue * value )
```

Теги

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_tag`](../document.lm2#L16179):**

```lm2
document\binary\tinycbor\cbor_value_is_tag(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457)

Источник: [cbor.h:456](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L456) · [cbor.h:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)


<a id="method-capi_ca664bb3647a78a4"></a>
## `cbor_value_is_text_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_text_string ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_text_string`](../document.lm2#L16184):**

```lm2
document\binary\tinycbor\cbor_value_is_text_string(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470)

Источник: [cbor.h:470](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)


<a id="method-capi_c9809536c609ebe4"></a>
## `cbor_value_is_undefined`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_undefined ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_undefined`](../document.lm2#L16189):**

```lm2
document\binary\tinycbor\cbor_value_is_undefined(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387)

Источник: [cbor.h:387](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_undefined](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)


<a id="method-capi_a152960d8960cc9f"></a>
## `cbor_value_is_unsigned_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_unsigned_integer ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_unsigned_integer`](../document.lm2#L16194):**

```lm2
document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413)

Источник: [cbor.h:413](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_unsigned_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)


<a id="method-capi_e5d715e8e5b394f8"></a>
## `cbor_value_is_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_valid ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_is_valid`](../document.lm2#L16199):**

```lm2
document\binary\tinycbor\cbor_value_is_valid(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379)

Источник: [cbor.h:379](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_is_valid](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)


<a id="method-capi_76f4677539275bad"></a>
## `cbor_value_leave_container`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `recursed` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_leave_container ( CborValue * it , const CborValue * recursed )
```

Обновляет `it`, чтобы он указывал на следующий элемент после контейнера. Рекурсивный object \a должен указывать на элемент, полученный либо путем перемещения последнего элемента контейнера (через cbor_value_advance(), cbor_value_advance_fixed(), a, вложенный cbor_value_leave_container(), либо pointer \c next из cbor_value_copy_string() или cbor_value_dup_string()).

parameter `it` и `recursed` должны быть точно такими же, как переданные в cbor_value_enter_container().

**Нативный результат:** `CborError`.

са: cbor_value_enter_container(), cbor_value_at_end()

**Форма вызова [`cbor_value_leave_container`](../document.lm2#L15570):**

```lm2
document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-618)

Источник: [cborparser.c:606](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L606) · [cbor.h:370](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_leave_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)


<a id="method-capi_1d91494299aeb24a"></a>
## `cbor_value_map_find_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `map` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `element` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_map_find_value ( const CborValue * map , const char * string , CborValue * element )
```

Пытается найти значение в карте `map`, соответствующее записи текстовой string `string.`. Если iterator `value` не указывает на карту CBOR, поведение не определено, поэтому рекомендуется выполнить проверку с помощью `cbor_value_get_type` или \ref cbor_value_is_map.

Если элемент найден, он сохраняется в `element.`. Если элемент, соответствующий ключу, не найден, `element` будет содержать элемент type \ref CborInvalidType. Сопоставление выполняется с помощью cbor_value_text_string_equals(), поэтому string с тегами также будут совпадать.

Эта function имеет временную сложность O(n), где n — количество элементов на карте, которые необходимо найти. Кроме того, эта function требует O(n) memory в зависимости от количества вложенных контейнеров (карт или array), найденных в качестве элементов этой карты.

**Нативный результат:** `CborError`.

са: cbor_value_is_valid(), cbor_value_text_string_equals(), cbor_value_advance()

**Форма вызова [`cbor_value_map_find_value`](../document.lm2#L15656):**

```lm2
document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1402)

Источник: [cborparser.c:1384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1384) · [cbor.h:596](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_map_find_value](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)


<a id="method-capi_fe7dea9d4c6a1870"></a>
## `cbor_value_reparse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_reparse ( CborValue * it )
```

const uint8_t *cbor_value_get_next_byte(const CborValue *it)

Возвращает pointer на следующий byte, который был бы декодирован, если бы этот object CborValue был расширен.

Эта function полезна, если cbor_value_at_end() возвращает true для самого внешнего значения CborValue: возвращаемый pointer представляет собой первый byte данных, оставшихся в buffer, если таковой имеется. Код может решить, начинать ли декодирование нового stream данных CBOR с этой точки или анализировать некоторые другие данные, добавленные в тот же buffer.

Эту function можно использовать даже после ошибки синтаксического анализа. Если это произошло, то эта function возвращает pointer на место, где произошла ошибка синтаксического анализа.
Обратите внимание, что восстановление ошибок не является точным, и pointer может не указывать точный byte, содержащий неверные данные.

Эта function имеет смысл только при использовании линейного buffer (то есть, когда parser инициализируется с помощью cbor_parser_init()). При использовании внешнего источника эта function может возвращать мусор; вместо этого обратитесь к самому внешнему источнику, чтобы узнать более подробную информацию о наличии дополнительных данных.

**Нативный результат:** `CborError`.

са: cbor_value_at_end()

**Форма вызова [`cbor_value_reparse`](../document.lm2#L16026):**

```lm2
document\binary\tinycbor\cbor_value_reparse(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-397)

Источник: [cborparser.c:372](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L372) · [cbor.h:364](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_reparse](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)


<a id="method-capi_87b6c7149ae690cc"></a>
## `cbor_value_skip_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_skip_tag ( CborValue * it )
```

Перемещает значение CBOR `it` до тех пор, пока оно не перестанет указывать на тег. Если `it` уже не указывает на тег, то эта function возвращает его без изменений.

Эта function не работает за постоянное время: она будет работать за O(n), где n — количество тегов. Он использует постоянную memory (требования к memory O(1)).

**Нативный результат:** `CborError`.

са: cbor_value_advance_fixed(), cbor_value_advance()

**Форма вызова [`cbor_value_skip_tag`](../document.lm2#L16033):**

```lm2
document\binary\tinycbor\cbor_value_skip_tag(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-542)

Источник: [cborparser.c:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L533) · [cbor.h:465](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_skip_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)


<a id="method-capi_015f229ff25f7b26"></a>
## `cbor_value_string_iteration_at_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_string_iteration_at_end ( const CborValue * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`cbor_value_string_iteration_at_end`](../document.lm2#L16204):**

```lm2
document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526)

Источник: [cbor.h:526](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_string_iteration_at_end](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)


<a id="method-capi_71903a288229a3c0"></a>
## `cbor_value_text_string_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `result` | `@native_bool` | Принимает признак равенства декодированной текстовой строки и строки сравнения. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_text_string_equals ( const CborValue * value , const char * string , bool * result )
```

Сравнивает запись `value` со string `string` и сохраняет результат в `result.`. Если значение отличается от `string` `result` , будет содержать `false.`.

Запись по адресу `value` может быть string с тегами. Если `value` не является string или string с тегами, результат сравнения будет ложным.

CBOR требует, чтобы текстовые string были закодированы в UTF-8, , но эта function не проверяет соответствие ни string в stream, ни string `string`. Более того, сравнение выполняется при строгом сравнении кодовых точек без какой-либо нормализации Unicode.

Эта function не может выполняться за постоянное время (она будет выполняться за время O(n) в зависимости от количества фрагментов). Для этого требуется постоянная memory (O(1)).

**Нативный результат:** `CborError`.

са: cbor_value_skip_tag(), cbor_value_copy_text_string()

**Форма вызова [`cbor_value_text_string_equals`](../document.lm2#L15672):**

```lm2
document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1314)

Источник: [cborparser.c:1296](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1296) · [cbor.h:562](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562) · [cborparser.c:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborparser.c#L1296)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_text_string_equals](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562)


<a id="method-capi_49b1d2618442d29d"></a>
## `cbor_value_to_pretty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@FILE` | Файловый поток C, используемый операцией. † |
| `value` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_to_pretty ( FILE * out , const CborValue * value )
```

**Нативный результат:** `CborError`.

**Форма вызова [`cbor_value_to_pretty`](../document.lm2#L15611):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cbor.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712)

Источник: [cbor.h:712](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_to_pretty](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)


<a id="method-capi_e28bd8f6a1c33db7"></a>
## `cbor_value_to_pretty_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@FILE` | Файловый поток C, используемый операцией. † |
| `value` | `@CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_advance ( FILE * out , CborValue * value )
```

Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream `out`. Если возникает ошибка, эта function возвращает error code, аналогичный CborParsing.

Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

**Нативный результат:** `CborError`.

са: cbor_value_to_pretty(), cbor_value_to_pretty_stream(), cbor_value_to_json_advance()

**Форма вызова [`cbor_value_to_pretty_advance`](../document.lm2#L15584):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborpretty_stdio.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-63)

Источник: [cborpretty_stdio.c:51](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L51) · [cbor.h:711](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_to_pretty_advance](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)


<a id="method-capi_4a8e7fb84e3628b4"></a>
## `cbor_value_to_pretty_advance_flags`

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

Для следующего API требуется размещенная реализация C (используется FILE*).

Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream `out`. Если возникает ошибка, эта function возвращает error code, аналогичный CborParsing.

Текстовым представлением можно управлять с помощью parameter `flags` (дополнительную информацию см. в разделе CborPrettyFlags).

Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

**Нативный результат:** `CborError`.

са: cbor_value_to_pretty_stream(), cbor_value_to_pretty(), cbor_value_to_json_advance()

**Форма вызова [`cbor_value_to_pretty_advance_flags`](../document.lm2#L15599):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborpretty_stdio.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-83)

Источник: [cborpretty_stdio.c:68](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L68) · [cbor.h:708](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L708) · [cbor.h:710](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L710) · [cborpretty_stdio.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborpretty_stdio.c#L68) · [cbor.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_to_pretty_advance_flags](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L710)


<a id="method-capi_2074081b3bf81f81"></a>
## `cbor_value_to_pretty_stream`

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

Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream, вызывая `streamFunction.`. В случае возникновения ошибки эта function возвращает error code, аналогичный CborParsing.

Текстовым представлением можно управлять с помощью parameter `flags` (дополнительную информацию см. в разделе CborPrettyFlags).

Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

function `streamFunction` будет вызываться со значением `token` в качестве первого parameter и string format в стиле printf в качестве второго, с переменным количеством дополнительных parameter.

**Нативный результат:** `CborError`.

са: cbor_value_to_pretty(), cbor_value_to_json_advance()

**Форма вызова [`cbor_value_to_pretty_stream`](../document.lm2#L15251):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborpretty.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=ru#line-578)

Источник: [cborpretty.c:558](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty.c#L558) · [cbor.h:706](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706) · [cborpretty.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborpretty.c#L558)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_to_pretty_stream](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706)


<a id="method-capi_d1d1b3736292a29c"></a>
## `cbor_value_validate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |
| `flags` | `uint32_t` | Проверки и ограничения CBOR, применяемые к закодированному элементу. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_validate ( const CborValue * it , uint32_t flags )
```

Выполняет полную проверку, управляемую параметрами `flags`, stream CBOR, на который указывает `it`, и возвращает найденную ошибку. Если ошибка не обнаружена, возвращается CborNoError, и приложение может перебирать элементы с уверенностью, что во время анализа не возникнет никаких ошибок.

Если `flags` — CborValidateBasic, результат должен быть таким же, как cbor_value_validate_basic().

Эта function имеет те же требования к времени и memory, что и cbor_value_advance() и cbor_value_validate_basic().

**Нативный результат:** `CborError`.

sa: CborValidationFlags, cbor_value_validate_basic(), cbor_value_advance()

**Форма вызова [`cbor_value_validate`](../document.lm2#L15968):**

```lm2
document\binary\tinycbor\cbor_value_validate(input_it input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborvalidation.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=ru#line-640)

Источник: [cborvalidation.c:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborvalidation.c#L626) · [cbor.h:680](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680) · [cborvalidation.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborvalidation.c#L626)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_validate](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680)


<a id="method-capi_f6842a0b06e031f2"></a>
## `cbor_value_validate_basic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@const_CborValue` | Итератор, указывающий на значение в закодированных входных данных CBOR. † |

**Тип результата LMX:** `CborError`.

```c
CBOR_API CborError cbor_value_validate_basic ( const CborValue * it )
```

Выполняет базовую проверку stream CBOR, на который указывает `it`, и возвращает найденную ошибку. Если ошибка не обнаружена, возвращается CborNoError, и приложение может перебирать элементы с уверенностью, что во время анализа не возникнет никаких других ошибок.

Базовая проверка проверяет:
- отсутствие неопределенных byte дополнительной информации;
- правильность формирования всех чисел, длин и простых значений;
- содержимое string соответствует заявленным размерам;
- array и карты содержат количество элементов, о которых они сообщают;

Дополнительные проверки см. в cbor_value_validate().

Эта function имеет те же требования к времени и memory, что и cbor_value_advance().

**Нативный результат:** `CborError`.

са: cbor_value_validate(), cbor_value_advance()

**Форма вызова [`cbor_value_validate_basic`](../document.lm2#L16070):**

```lm2
document\binary\tinycbor\cbor_value_validate_basic(input_it)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [cborparser.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-433)

Источник: [cborparser.c:414](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L414) · [cbor.h:358](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_validate_basic](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)
