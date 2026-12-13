# archives:nanopb — справка по методам

Закреплённая версия исходников: `nanopb-0.4.9.3`. Лицензия: Zlib.

<a id="example"></a>
## Пример на LMX · `pb_encode_varint`

Сохраним счётчик 150 в формате Protocol Buffers. Создадим поток `stream` поверх двух доступных для записи байтов функцией `pb_ostream_from_buffer`.

```lm2
WriteCounter:
    @document\binary\nanopb\pb_ostream_t: stream
    return: native_bool
    run:
        uint64_t: counter := 150
        return: document\binary\nanopb\pb_encode_varint(stream counter)
```

При успехе в буфере окажутся байты `96 01` в шестнадцатеричной записи. Старший бит первого байта сообщает, что число продолжается.

[`pb_encode_varint`](#method-capi_c147d1fb808842eb)

## Практические примеры

- [Записать поле Protocol Buffers вручную](#scenario-more_data_nanopb_varint)

## Примеры вызовов

[`pb_decode_bool`](#worked-capi_d09f8c7bad46bb3c) · [`pb_skip_field`](#worked-capi_ce05218773a74065) · [`pb_validate_utf8`](#worked-capi_a91b7bd7b30e865e)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_1695c2b640333caa"></a>
## `pb_close_string_substream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `substream` | `@pb_istream_t` | Подпоток с ограничением длины; непрочитанные байты пропускаются, состояние передаётся родительскому потоку. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_close_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_close_string_substream`](../document.lm2#L8441):**

```lm2
document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
```

**Реализация C:** [pb_decode.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-386)

Источник: [pb_decode.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:8432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:210 (nanopb: pb_close_string_substream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:8432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8432)


<a id="method-capi_eacca447bf380600"></a>
## `pb_decode`

Декодируйте сообщение buffer одного протокола из input stream в structure C. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает dest, должна соответствовать описанию в field. field callback целевой structure должны быть инициализированы вызывающей стороной. Все остальные field будут инициализированы этой function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `dest_struct` | `@` | C-структура сообщения, заполняемая согласно fields; поля обработчиков должны быть заранее инициализированы. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode`](../document.lm2#L7988):**

```lm2
document\binary\nanopb\pb_decode(input_stream input_fields input_dest_struct)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пример использования:
MyMessage msg = {};
uint8_t buffer[64];
pb_istream_t stream;

// ... read some data into buffer ...

stream = pb_istream_from_buffer(buffer, count);
pb_decode(&stream, MyMessage_fields, &msg);

</details>

**Реализация C:** [pb_decode.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1280)

Источник: [pb_decode.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:7973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7973) · [pb_decode.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:7973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7973)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:97 (nanopb: pb_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:7973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7973)


<a id="method-capi_d09f8c7bad46bb3c"></a>
## `pb_decode_bool`

Декодируйте значение bool в format varint.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@native_bool` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_bool ( pb_istream_t * stream , bool * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_bool`](../document.lm2#L8051):**

```lm2
document\binary\nanopb\pb_decode_bool(input_stream input_dest)
```

<a id="worked-capi_d09f8c7bad46bb3c"></a>
**Пример на LMX · `pb_decode_bool`**

Сохраним ответ `pb_decode_bool` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\nanopb\pb_decode_bool(stream dest)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

Полевые декодеры

</details>

**Реализация C:** [pb_decode.c:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1450)

Источник: [pb_decode.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1448) · [pb_decode.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8042) · [pb_decode.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8042)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:183 (nanopb: pb_decode_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:8042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8042)


<a id="method-capi_ec49aebf299e2229"></a>
## `pb_decode_double_as_float`

Декодируйте значение double в переменную float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@float` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_double_as_float`](../document.lm2#L8023):**

```lm2
document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
```

**Реализация C:** [pb_decode.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1767)

Источник: [pb_decode.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:8014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8014) · [pb_decode.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:8014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8014)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:205 (nanopb: pb_decode_double_as_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:8014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8014)


<a id="method-capi_fa118257211c9d67"></a>
## `pb_decode_ex`

Расширенная версия pb_decode, с несколькими опциями управления процессом декодирования:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `dest_struct` | `@` | C-структура сообщения, заполняемая согласно fields; поля обработчиков должны быть заранее инициализированы. † |
| `flags` | `uint` | Флаги PB_DECODE_*, управляющие инициализацией, префиксом длины и завершением сообщения нулевым тегом. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_ex ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct , unsigned int flags )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_ex`](../document.lm2#L8009):**

```lm2
document\binary\nanopb\pb_decode_ex(input_stream input_fields input_dest_struct input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PB_DECODE_NOINIT: Не инициализируйте field значениями по умолчанию.
Это будет немного быстрее, если вам не нужны значения по умолчанию и вместо этого инициализируете structure 0, используя, например, memset(). Это также можно использовать для объединения двух сообщений, т. е. объединения уже существующих данных с новыми значениями.

PB_DECODE_DELIMITED: Входное сообщение начинается с размера сообщения как varint.
Соответствует parseDelimitedFrom() в protobuf Google API.

PB_DECODE_NULLTERMINATED: Остановить чтение, когда тег field читается как 0. Это позволяет читать сообщения с нулевым завершением.
примечание: до тех пор, пока nanopb-0.4.0, pb_decode()  также не разрешит нулевое завершение. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_DECODE_DELIMITED — лучший вариант для совместимости.

Несколько flag можно комбинировать с помощью побитового operator или (|).

</details>

**Реализация C:** [pb_decode.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1252)

Источник: [pb_decode.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:7993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7993) · [pb_decode.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:7993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7993)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:125 (nanopb: pb_decode_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:7993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7993)


<a id="method-capi_442a0972c3731f98"></a>
## `pb_decode_fixed32`

Декодировать значение fixed32, sfixed32 или float. Нужно передать pointer на C variable размером 4 byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_fixed32`](../document.lm2#L7960):**

```lm2
document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
```

**Реализация C:** [pb_decode.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1474)

Источник: [pb_decode.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:7951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7951) · [pb_decode.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:7951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7951)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:195 (nanopb: pb_decode_fixed32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:7951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7951)


<a id="method-capi_840a79ecd2f52735"></a>
## `pb_decode_fixed64`

Декодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на переменную C размером 8 bytes.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_fixed64`](../document.lm2#L7968):**

```lm2
document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
```

**Реализация C:** [pb_decode.c:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1497)

Источник: [pb_decode.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:7951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7951) · [pb_decode.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:7951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7951)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:200 (nanopb: pb_decode_fixed64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:7951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7951)


<a id="method-capi_d9aadb871499d889"></a>
## `pb_decode_svarint`

Декодируйте integer в format зигзагообразного сваринта. Это работает для sint32 и sint64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@int64_t` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_svarint`](../document.lm2#L8037):**

```lm2
document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
```

**Реализация C:** [pb_decode.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1460)

Источник: [pb_decode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:8028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8028) · [pb_decode.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:8028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8028)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:188 (nanopb: pb_decode_svarint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:8028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8028)


<a id="method-capi_bc02e1b443fd3ecf"></a>
## `pb_decode_tag`

Раскодируйте тег для следующего field в stream. Указывает type провода и тег field. В конце сообщения возвращает false и присваивает eof значение true.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `wire_type` | `@pb_wire_type_t` | Принимает тип кодирования Protobuf, прочитанный из тега поля. † |
| `tag` | `@uint32_t` | Принимает прочитанный номер поля Protobuf. † |
| `eof` | `@native_bool` | Устанавливается при достижении конца сообщения вместо очередного поля. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_tag ( pb_istream_t * stream , pb_wire_type_t * wire_type , uint32_t * tag , bool * eof )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_tag`](../document.lm2#L8101):**

```lm2
document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
```

**Реализация C:** [pb_decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-294)

Источник: [pb_decode.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8087) · [pb_decode.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8087)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:165 (nanopb: pb_decode_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8087)


<a id="method-capi_d4b0434a59cbbe38"></a>
## `pb_decode_varint`

Декодируйте integer в format varint. Это работает для type field enum, int32, int64, uint32 и uint64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@uint64_t` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_varint`](../document.lm2#L8129):**

```lm2
document\binary\nanopb\pb_decode_varint(input_stream input_dest)
```

**Реализация C:** [pb_decode.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-246)

Источник: [pb_decode.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8120) · [pb_decode.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8120)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:173 (nanopb: pb_decode_varint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8120)


<a id="method-capi_332269acbc6c4581"></a>
## `pb_decode_varint32`

Декодируйте integer в format varint. Это работает для type field enum, int32 и uint32.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@uint32_t` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_varint32`](../document.lm2#L8115):**

```lm2
document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
```

**Реализация C:** [pb_decode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-240)

Источник: [pb_decode.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:8106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8106) · [pb_decode.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:8106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:180 (nanopb: pb_decode_varint32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:8106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8106)


<a id="method-capi_3eab66be499737ff"></a>
## `pb_default_field_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `istream` | `@pb_istream_t` | Входной поток при декодировании поля обработчиком; null при кодировании. † |
| `ostream` | `@pb_ostream_t` | Выходной поток при кодировании поля обработчиком; null при декодировании. † |
| `field` | `const: @pb_field_t` | Дескриптор текущего поля для поиска и вызова сохранённого обработчика. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_default_field_callback`](../document.lm2#L8082):**

```lm2
document\binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
```

**Реализация C:** [pb_common.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-300)

Источник: [pb.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb.h&lang=ru#line-438) · [Адаптер LMX: document.lm2:8073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8073)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb](https://github.com/nanopb/nanopb)


<a id="method-capi_33f10b4ea11fed0d"></a>
## `pb_encode`

Закодируйте сообщение buffer одного протокола из structure C в stream. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает src_struct, должна соответствовать описанию в field. Предполагается, что все обязательные field в structure заполнены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const: @` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode`](../document.lm2#L8263):**

```lm2
document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пример использования:
MyMessage msg = {};
uint8_t buffer[64];
pb_ostream_t stream;

msg.field1 = 42;
stream = pb_ostream_from_buffer(buffer, sizeof(buffer));
pb_encode(&stream, MyMessage_fields, &msg);

******************
Закодировать все field *
*******************

</details>

**Реализация C:** [pb_encode.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-521)

Источник: [pb_encode.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-517) · [pb_encode.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:8248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8248) · [pb_encode.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:8248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:77 (nanopb: pb_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:8248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8248)


<a id="method-capi_fd5681b3d8d2645f"></a>
## `pb_encode_ex`

Расширенная версия pb_encode с несколькими опциями управления процессом кодирования:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const: @` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |
| `flags` | `uint` | Флаги PB_ENCODE_* для префикса длины или завершающего нулевого байта. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_ex ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct , unsigned int flags )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_ex`](../document.lm2#L8296):**

```lm2
document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PB_ENCODE_DELIMITED: добавьте длину сообщения в виде переменной.
Соответствует writeDelimitedTo() в protobuf Google API.

PB_ENCODE_NULLTERMINATED: . Добавьте к сообщению нулевой byte для завершения.
Примечание. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_ENCODE_DELIMITED — лучший вариант для совместимости.

</details>

**Реализация C:** [pb_encode.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-545)

Источник: [pb_encode.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:8281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8281) · [pb_encode.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:8281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8281)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:93 (nanopb: pb_encode_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:8281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8281)


<a id="method-capi_21725e27a32d82e2"></a>
## `pb_encode_fixed32`

Закодируйте значение fixed32, sfixed32 или float. Вам нужно передать pointer на C-переменную размером 4 bytes.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `const: @` | Адрес четырёхбайтового C-значения для кодирования как fixed32, sfixed32 или float. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_fixed32`](../document.lm2#L8143):**

```lm2
document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
```

**Реализация C:** [pb_encode.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-646)

Источник: [pb_encode.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134) · [pb_encode.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:170 (nanopb: pb_encode_fixed32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134)


<a id="method-capi_88816a066ece8c87"></a>
## `pb_encode_fixed64`

Закодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на C-переменную размером 8 bytes.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `const: @` | Адрес восьмибайтового C-значения для кодирования как fixed64, sfixed64 или double. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_fixed64`](../document.lm2#L8151):**

```lm2
document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
```

**Реализация C:** [pb_encode.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-663)

Источник: [pb_encode.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134) · [pb_encode.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:175 (nanopb: pb_encode_fixed64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8134)


<a id="method-capi_4d8e57d91903814f"></a>
## `pb_encode_float_as_double`

Закодируйте значение float, чтобы оно выглядело в закодированном сообщении как double.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `float` | Скалярное значение для кодирования выбранным числовым представлением Protobuf. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_float_as_double`](../document.lm2#L8165):**

```lm2
document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
```

**Реализация C:** [pb_encode.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-964)

Источник: [pb_encode.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:8156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8156) · [pb_encode.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:8156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8156)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:181 (nanopb: pb_encode_float_as_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:8156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8156)


<a id="method-capi_485f0b4ddeac7324"></a>
## `pb_encode_string`

Закодируйте field type string или byte. Для string передайте strlen(s) в качестве размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `buffer` | `const: @pb_byte_t` | Данные строкового или байтового поля, записываемые после длины. † |
| `size` | `size_t` | Длина данных в байтах; завершающий ноль C-строки не кодируется. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_string`](../document.lm2#L8228):**

```lm2
document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
```

**Реализация C:** [pb_encode.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-725)

Источник: [pb_encode.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:8217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8217) · [pb_encode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:8217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:166 (nanopb: pb_encode_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:8217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8217)


<a id="method-capi_59ee3ef668f7aa1b"></a>
## `pb_encode_submessage`

Закодируйте field подсообщения. Вам нужно передать array pb_field_t и pointer на структуру, как и в случае с pb_encode(). При этом подсообщение кодируется дважды: сначала для расчета размера сообщения, а затем для его фактической записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const: @` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_submessage`](../document.lm2#L8276):**

```lm2
document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
```

**Реализация C:** [pb_encode.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-733)

Источник: [pb_encode.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:8248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8248) · [pb_encode.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:8248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:189 (nanopb: pb_encode_submessage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:8248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8248)


<a id="method-capi_80b46ca6f04d3e98"></a>
## `pb_encode_svarint`

Закодируйте integer в зигзагообразном format сварта. Это работает для sint32 и sint64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `int64_t` | Скалярное значение для кодирования выбранным числовым представлением Protobuf. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_svarint`](../document.lm2#L8179):**

```lm2
document\binary\nanopb\pb_encode_svarint(input_stream input_value)
```

**Реализация C:** [pb_encode.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-634)

Источник: [pb_encode.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:8170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8170) · [pb_encode.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:8170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8170)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:160 (nanopb: pb_encode_svarint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:8170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8170)


<a id="method-capi_a54e4a7cd9436da1"></a>
## `pb_encode_tag`

Закодируйте заголовок field, указав type провода вручную. Вам нужно использовать это, если вы хотите записать упакованные array из field callback.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `wiretype` | `pb_wire_type_t` | Тип кодирования Protobuf, записываемый в заголовок поля. † |
| `field_number` | `uint32_t` | Номер поля Protobuf, записываемый в тег. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_tag ( pb_ostream_t * stream , pb_wire_type_t wiretype , uint32_t field_number )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_tag`](../document.lm2#L8196):**

```lm2
document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
```

**Реализация C:** [pb_encode.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-684)

Источник: [pb_encode.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:8184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8184) · [pb_encode.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:8184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8184)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:147 (nanopb: pb_encode_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:8184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8184)

<a id="scenario-more_data_nanopb_varint"></a>
**Записать поле Protocol Buffers вручную**

Соберём одно поле: номер 1, целое значение 150. Тег задаёт номер поля и способ записи, а varint хранит небольшие целые в переменном числе байтов.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/archives_nanopb.lm2"

NanopbVarint:
    return: int
    run:
        [16]uint8_t: bytes
        document\binary\nanopb\pb_ostream_t: output := document\binary\pb_ostream_from_buffer(@bytes[0], 16)
        document\binary\nanopb\pb_istream_t: input
        document\binary\nanopb\pb_wire_type_t: wire
        uint32_t: field
        uint64_t: value
        native_bool: eof
        Standard\assert(document\binary\pb_encode_tag(@output, NanopbNative\PB_WT_VARINT(), 1))
        Standard\assert(document\binary\pb_encode_varint(@output, 150))
        Standard\assert(output\bytes_written = 3 && bytes[0] = 8 && bytes[1] = 150 && bytes[2] = 1)
        input := document\binary\pb_istream_from_buffer(@bytes[0], output\bytes_written)
        Standard\assert(document\binary\pb_decode_tag(@input, @wire, @field, @eof))
        Standard\assert(!eof && wire = NanopbNative\PB_WT_VARINT() && field = 1)
        Standard\assert(document\binary\pb_decode_varint(@input, @value))
        Standard\assert(value = 150 && input\bytes_left = 0)
        Standard\puts("field 1: 150; encoded bytes: 3")
        return: 0
```

Получаем точные байты 08 96 01; чтение восстанавливает тег и значение 150 и исчерпывает вход. Оба потока используют буфер вызывающей стороны.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_cc645e2bce8325eb"></a>
## `pb_encode_tag_for_field`

Кодируйте заголовок field на основе type и номера field, определенных в structure field. Вызовите это из callback перед записью содержимого field.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `field` | `const: @pb_field_iter_t` | Итератор, текущее поле которого задаёт номер и тип для тега. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_tag_for_field`](../document.lm2#L8243):**

```lm2
document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
```

**Реализация C:** [pb_encode.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-690)

Источник: [pb_encode.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:8233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8233) · [pb_encode.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:8233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:143 (nanopb: pb_encode_tag_for_field)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:8233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8233)


<a id="method-capi_c147d1fb808842eb"></a>
## `pb_encode_varint`

Закодируйте integer в format varint. Это работает для type field bool, enum, int32, int64, uint32 и uint64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `uint64_t` | Скалярное значение для кодирования выбранным числовым представлением Protobuf. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_varint`](../document.lm2#L8310):**

```lm2
document\binary\nanopb\pb_encode_varint(input_stream input_value)
```

**Реализация C:** [pb_encode.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-616)

Источник: [pb_encode.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:8301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8301) · [pb_encode.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:8301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8301)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:152 (nanopb: pb_encode_varint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:8301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8301)


<a id="method-capi_eb471c4867fb7323"></a>
## `pb_field_iter_begin`

Инициализируйте structure iterator field в начале. Возвращает false, если type сообщения пуст.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `desc` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения, поля которого будут перебираться. † |
| `message` | `@` | Экземпляр C-сообщения, хранилище полей которого связывается с итератором. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin`](../document.lm2#L7903):**

```lm2
document\binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
```

**Реализация C:** [pb_common.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-156)

Источник: [pb_common.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-14) · [Адаптер LMX: document.lm2:7892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7892) · [pb_common.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-16) · [Адаптер LMX: document.lm2:7892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7892)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:16 (nanopb: pb_field_iter_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-16) · [Адаптер LMX: document.lm2:7892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7892)


<a id="method-capi_b893e321c12cd883"></a>
## `pb_field_iter_begin_const`

То же, что pb_field_iter_begin(), но для константного pointer сообщения. Обратите внимание, что pointer в pb_field_iter_t не будут константными, но их не следует записывать при использовании этих function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `desc` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения, поля которого будут перебираться. † |
| `message` | `const: @` | Экземпляр C-сообщения, хранилище полей которого связывается с итератором. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin_const`](../document.lm2#L7887):**

```lm2
document\binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
```

**Реализация C:** [pb_common.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-290)

Источник: [pb_common.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-21) · [Адаптер LMX: document.lm2:7875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7875) · [pb_common.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:7875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7875)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:24 (nanopb: pb_field_iter_begin_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-24) · [Адаптер LMX: document.lm2:7875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7875)


<a id="method-capi_578b259e10b59f75"></a>
## `pb_field_iter_begin_extension`

Получите iterator field для field расширения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `extension` | `@pb_extension_t` | Запись расширения с дескриптором, данными назначения и связями расширений. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin_extension`](../document.lm2#L7918):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
```

**Реализация C:** [pb_common.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-166)

Источник: [pb_common.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-18) · [Адаптер LMX: document.lm2:7908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7908) · [pb_common.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:7908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7908)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:19 (nanopb: pb_field_iter_begin_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-19) · [Адаптер LMX: document.lm2:7908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7908)


<a id="method-capi_3eb6e85baedeaa3d"></a>
## `pb_field_iter_begin_extension_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `extension` | `const: @pb_extension_t` | Запись расширения с дескриптором, данными назначения и связями расширений. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin_extension_const`](../document.lm2#L7870):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
```

**Реализация C:** [pb_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-295)

Источник: [pb_common.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:7861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7861)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:25 (nanopb: pb_field_iter_begin_extension_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-25) · [Адаптер LMX: document.lm2:7861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7861)


<a id="method-capi_9b9ee467dc069452"></a>
## `pb_field_iter_find`

Перемещайте iterator до тех пор, пока он не укажет на field с данным тегом. Возвращает false, если такого field не существует.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `tag` | `uint32_t` | Номер поля Protobuf для поиска в дескрипторе сообщения. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_find`](../document.lm2#L7932):**

```lm2
document\binary\nanopb\pb_field_iter_find(input_iter input_tag)
```

**Реализация C:** [pb_common.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-195)

Источник: [pb_common.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:7923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7923) · [pb_common.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:7923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7923)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:33 (nanopb: pb_field_iter_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:7923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7923)


<a id="method-capi_0ce51e3e884ffe94"></a>
## `pb_field_iter_find_extension`

Найдите field type PB_LTYPE_EXTENSION или верните false, если оно не найдено. В сообщении может быть только одно field диапазона расширений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_find_extension ( pb_field_iter_t * iter )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_find_extension`](../document.lm2#L8420):**

```lm2
document\binary\nanopb\pb_field_iter_find_extension(input_iter)
```

**Реализация C:** [pb_common.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-246)

Источник: [pb_common.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:8412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8412) · [pb_common.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:8412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8412)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:37 (nanopb: pb_field_iter_find_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:8412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8412)


<a id="method-capi_b1fbdf1349b110c0"></a>
## `pb_field_iter_next`

Переместить iterator к следующему field. Возвращает false, когда iterator возвращается к первому field.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_next ( pb_field_iter_t * iter )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_next`](../document.lm2#L8427):**

```lm2
document\binary\nanopb\pb_field_iter_next(input_iter)
```

**Реализация C:** [pb_common.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-188)

Источник: [pb_common.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:8412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8412) · [pb_common.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:8412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8412)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:29 (nanopb: pb_field_iter_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:8412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8412)


<a id="method-capi_2c2de848b28f8979"></a>
## `pb_get_encoded_size`

Закодируйте сообщение, чтобы получить размер закодированных данных, но не сохраняйте данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `@size_t` | Принимает длину в байтах, которую даст кодирование указанного сообщения. † |
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const: @` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_get_encoded_size`](../document.lm2#L8327):**

```lm2
document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
```

**Реализация C:** [pb_encode.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-566)

Источник: [pb_encode.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:8315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8315) · [pb_encode.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:8315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8315)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:101 (nanopb: pb_get_encoded_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:8315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8315)


<a id="method-capi_749724f6a09cbfc0"></a>
## `pb_istream_from_buffer`

Создайте input stream для чтения из buffer memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @pb_byte_t` | Байты закодированного сообщения для входного потока. † |
| `msglen` | `size_t` | Фактическая длина закодированного сообщения в байтах, а не вместимость выделенного буфера. † |

**Тип результата LMX:** `pb_istream_t`.

```c
pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )
```

**Нативный результат:** `pb_istream_t`.

**Форма вызова [`pb_istream_from_buffer`](../document.lm2#L7827):**

```lm2
document\binary\nanopb\pb_istream_from_buffer(input_buf input_msglen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

msglen должна быть фактической длиной сообщения, а не полным размером выделенного buffer.

В качестве альтернативы вы можете использовать собственный stream, который читается непосредственно, например.
файл или сетевой socket.

</details>

**Реализация C:** [pb_decode.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-143)

Источник: [pb_decode.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:7819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7819) · [pb_decode.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:7819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7819)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:151 (nanopb: pb_istream_from_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:7819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7819)


<a id="method-capi_310818ad93097060"></a>
## `pb_make_string_substream`

Создайте подпоток ограниченной длины для чтения field PB_WT_STRING.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `substream` | `@pb_istream_t` | Принимает входной подпоток, ограниченный длиной следующих данных с префиксом длины. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_make_string_substream`](../document.lm2#L8449):**

```lm2
document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Декодировать длину string из stream и вернуть подпоток ограниченной длины.
Не забудьте закрыть подпоток с помощью pb_close_string_substream().

</details>

**Реализация C:** [pb_decode.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-365)

Источник: [pb_decode.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-362) · [pb_decode.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:8432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8432) · [pb_decode.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:8432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:209 (nanopb: pb_make_string_substream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:8432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8432)


<a id="method-capi_8176051447849d37"></a>
## `pb_ostream_from_buffer`

Создайте output stream для записи в buffer memory. Количество записанных byte можно узнать в потокеstream.bytes_written после кодирования сообщения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@pb_byte_t` | Доступный для записи буфер для закодированного сообщения. † |
| `bufsize` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `pb_ostream_t`.

```c
pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )
```

**Нативный результат:** `pb_ostream_t`.

**Форма вызова [`pb_ostream_from_buffer`](../document.lm2#L7856):**

```lm2
document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В качестве альтернативы вы можете использовать собственный stream, который записывает непосредственно, например.
файл или сетевой socket.

</details>

**Реализация C:** [pb_encode.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-72)

Источник: [pb_encode.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:7847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7847) · [pb_encode.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:7847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7847)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:114 (nanopb: pb_ostream_from_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:7847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7847)


<a id="method-capi_82670cb00e26698b"></a>
## `pb_read`

function для чтения из pb_istream_t. Вы можете использовать это, если вам нужно прочитать некоторые данные пользовательского заголовка или прочитать данные в callback field.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `buf` | `@pb_byte_t` | Буфер для прочитанных байтов; нулевой указатель означает пропуск байтов. † |
| `count` | `size_t` | Число байтов для передачи через поток. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_read ( pb_istream_t * stream , pb_byte_t * buf , size_t count )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_read`](../document.lm2#L8068):**

```lm2
document\binary\nanopb\pb_read(input_stream input_buf input_count)
```

**Реализация C:** [pb_decode.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-82)

Источник: [pb_decode.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:8056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8056) · [pb_decode.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:8056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8056)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:156 (nanopb: pb_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:8056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8056)


<a id="method-capi_e214601120be9049"></a>
## `pb_release`

Освободите все выделенные field pointer. Если вы используете динамическое размещение, вам следует вызывать это для любого успешно декодированного сообщения, когда вы закончите с ним. Если pb_decode() возвращает ошибку, сообщение уже выпущено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fields` | `const: @pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `dest_struct` | `@` | Декодированная C-структура сообщения, динамически выделенные поля которой освобождаются. † |

```c
void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )
```

**Нативный результат:** `void`.

**Форма вызова [`pb_release`](../document.lm2#L7842):**

```lm2
document\binary\nanopb\pb_release(input_fields input_dest_struct)
```

**Реализация C — варианты исходников:** [pb_decode.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1424) · [pb_decode.c:1440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1440)

Источник: [pb_decode.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:7832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7832) · [pb_decode.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:7832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7832)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:137 (nanopb: pb_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:7832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7832)


<a id="method-capi_ce05218773a74065"></a>
## `pb_skip_field`

Пропустите данные payload field, учитывая type провода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `wire_type` | `pb_wire_type_t` | Тип кодирования пропускаемых данных поля, уже полученный из тега. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_skip_field`](../document.lm2#L7946):**

```lm2
document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
```

<a id="worked-capi_ce05218773a74065"></a>
**Пример на LMX · `pb_skip_field`**

Сохраним ответ `pb_skip_field` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\nanopb\pb_skip_field(stream wire_type)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [pb_decode.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-311)

Источник: [pb_decode.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:7937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7937) · [pb_decode.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:7937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7937)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_decode.h:168 (nanopb: pb_skip_field)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:7937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7937)


<a id="method-capi_a91b7bd7b30e865e"></a>
## `pb_validate_utf8`

Проверьте текстовую string UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байтовая строка UTF-8 с завершающим нулём для проверки кодировки. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_validate_utf8 ( const char * s )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_validate_utf8`](../document.lm2#L7814):**

```lm2
document\binary\nanopb\pb_validate_utf8(input_s)
```

<a id="worked-capi_a91b7bd7b30e865e"></a>
**Пример на LMX · `pb_validate_utf8`**

Сохраним ответ `pb_validate_utf8` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\nanopb\pb_validate_utf8(s)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [pb_common.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-334)

Источник: [pb_common.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:7808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7808) · [pb_common.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:7808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7808)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_common.h:41 (nanopb: pb_validate_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:7808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7808)


<a id="method-capi_7cbc287123f968c0"></a>
## `pb_write`

function для записи в stream pb_ostream_t. Вы можете использовать это, если вам нужно добавить к сообщению некоторые пользовательские заголовки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `buf` | `const: @pb_byte_t` | Исходные байты для добавления в выходной поток. † |
| `count` | `size_t` | Число байтов для передачи через поток. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_write`](../document.lm2#L8213):**

```lm2
document\binary\nanopb\pb_write(input_stream input_buf input_count)
```

**Реализация C:** [pb_encode.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-93)

Источник: [pb_encode.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:8201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8201) · [pb_encode.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:8201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Исходник C: pb_encode.h:134 (nanopb: pb_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:8201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8201)
