# archives:nanopb — справка по методам

Закреплённая версия исходников: `nanopb-0.4.9.3`. Лицензия: Zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`pb_close_string_substream`](../document.lm2#L8214):**

```lm2
document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-386)

Источник: [pb_decode.h:210](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_close_string_substream](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)


<a id="method-capi_eacca447bf380600"></a>
## `pb_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `dest_struct` | `@` | C-структура сообщения, заполняемая согласно fields; поля обработчиков должны быть заранее инициализированы. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct )
```

Декодируйте сообщение buffer одного протокола из input stream в structure C. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает dest, должна соответствовать описанию в field. field callback целевой structure должны быть инициализированы вызывающей стороной. Все остальные field будут инициализированы этой function.

Пример использования:
MyMessage msg = {};
uint8_t buffer[64];
pb_istream_t stream;

// ... read some data into buffer ...

stream = pb_istream_from_buffer(buffer, count);
pb_decode(&stream, MyMessage_fields, &msg);

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode`](../document.lm2#L7816):**

```lm2
document\binary\nanopb\pb_decode(input_stream input_fields input_dest_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1280)

Источник: [pb_decode.h:81](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L81) · [pb_decode.h:97](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)


<a id="method-capi_d09f8c7bad46bb3c"></a>
## `pb_decode_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@native_bool` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_bool ( pb_istream_t * stream , bool * dest )
```

Декодируйте значение bool в format varint.

Полевые декодеры

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_bool`](../document.lm2#L7872):**

```lm2
document\binary\nanopb\pb_decode_bool(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1450)

Источник: [pb_decode.c:1448](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L1448) · [pb_decode.h:182](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L182) · [pb_decode.h:183](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_bool](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)


<a id="method-capi_ec49aebf299e2229"></a>
## `pb_decode_double_as_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@float` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )
```

Декодируйте значение double в переменную float.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_double_as_float`](../document.lm2#L7846):**

```lm2
document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1767)

Источник: [pb_decode.h:204](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L204) · [pb_decode.h:205](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_double_as_float](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)


<a id="method-capi_fa118257211c9d67"></a>
## `pb_decode_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `dest_struct` | `@` | C-структура сообщения, заполняемая согласно fields; поля обработчиков должны быть заранее инициализированы. † |
| `flags` | `uint` | Флаги PB_DECODE_*, управляющие инициализацией, префиксом длины и завершением сообщения нулевым тегом. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_ex ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct , unsigned int flags )
```

Расширенная версия pb_decode, с несколькими опциями управления процессом декодирования:

PB_DECODE_NOINIT: Не инициализируйте field значениями по умолчанию.
Это будет немного быстрее, если вам не нужны значения по умолчанию и вместо этого инициализируете structure 0, используя, например, memset(). Это также можно использовать для объединения двух сообщений, т. е. объединения уже существующих данных с новыми значениями.

PB_DECODE_DELIMITED: Входное сообщение начинается с размера сообщения как varint.
Соответствует parseDelimitedFrom() в protobuf Google API.

PB_DECODE_NULLTERMINATED: Остановить чтение, когда тег field читается как 0. Это позволяет читать сообщения с нулевым завершением.
примечание: до тех пор, пока nanopb-0.4.0, pb_decode()  также не разрешит нулевое завершение. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_DECODE_DELIMITED — лучший вариант для совместимости.

Несколько flag можно комбинировать с помощью побитового operator или (|).

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_ex`](../document.lm2#L7833):**

```lm2
document\binary\nanopb\pb_decode_ex(input_stream input_fields input_dest_struct input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1252)

Источник: [pb_decode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L99) · [pb_decode.h:125](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_ex](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)


<a id="method-capi_442a0972c3731f98"></a>
## `pb_decode_fixed32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )
```

Декодировать значение fixed32, sfixed32 или float. Нужно передать pointer на C variable размером 4 byte.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_fixed32`](../document.lm2#L7792):**

```lm2
document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1474)

Источник: [pb_decode.h:193](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L193) · [pb_decode.h:195](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_fixed32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)


<a id="method-capi_840a79ecd2f52735"></a>
## `pb_decode_fixed64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )
```

Декодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на переменную C размером 8 bytes.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_fixed64`](../document.lm2#L7799):**

```lm2
document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1497)

Источник: [pb_decode.h:198](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L198) · [pb_decode.h:200](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_fixed64](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)


<a id="method-capi_d9aadb871499d889"></a>
## `pb_decode_svarint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@int64_t` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )
```

Декодируйте integer в format зигзагообразного сваринта. Это работает для sint32 и sint64.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_svarint`](../document.lm2#L7859):**

```lm2
document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1460)

Источник: [pb_decode.h:185](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L185) · [pb_decode.h:188](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_svarint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)


<a id="method-capi_bc02e1b443fd3ecf"></a>
## `pb_decode_tag`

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

Раскодируйте тег для следующего field в stream. Указывает type провода и тег field. В конце сообщения возвращает false и присваивает eof значение true.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_tag`](../document.lm2#L7920):**

```lm2
document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-294)

Источник: [pb_decode.h:163](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L163) · [pb_decode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_tag](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)


<a id="method-capi_d4b0434a59cbbe38"></a>
## `pb_decode_varint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@uint64_t` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )
```

Декодируйте integer в format varint. Это работает для type field enum, int32, int64, uint32 и uint64.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_varint`](../document.lm2#L7946):**

```lm2
document\binary\nanopb\pb_decode_varint(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-246)

Источник: [pb_decode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L170) · [pb_decode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_varint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)


<a id="method-capi_332269acbc6c4581"></a>
## `pb_decode_varint32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `dest` | `@uint32_t` | Целевое хранилище результата операции. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )
```

Декодируйте integer в format varint. Это работает для type field enum, int32 и uint32.

**Нативный результат:** `bool`.

**Форма вызова [`pb_decode_varint32`](../document.lm2#L7933):**

```lm2
document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-240)

Источник: [pb_decode.h:178](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L178) · [pb_decode.h:180](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_decode_varint32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)


<a id="method-capi_3eab66be499737ff"></a>
## `pb_default_field_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `istream` | `@pb_istream_t` | Входной поток при декодировании поля обработчиком; null при кодировании. † |
| `ostream` | `@pb_ostream_t` | Выходной поток при кодировании поля обработчиком; null при декодировании. † |
| `field` | `@const_pb_field_t` | Дескриптор текущего поля для поиска и вызова сохранённого обработчика. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_default_field_callback`](../document.lm2#L7902):**

```lm2
document\binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-300)

Источник: [pb.h:438](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb.h#L438)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb](https://github.com/nanopb/nanopb)


<a id="method-capi_33f10b4ea11fed0d"></a>
## `pb_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const_void_ptr` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

Закодируйте сообщение buffer одного протокола из structure C в stream. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает src_struct, должна соответствовать описанию в field. Предполагается, что все обязательные field в structure заполнены.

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

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode`](../document.lm2#L8069):**

```lm2
document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-521)

Источник: [pb_encode.c:517](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.c#L517) · [pb_encode.h:63](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L63) · [pb_encode.h:77](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)


<a id="method-capi_fd5681b3d8d2645f"></a>
## `pb_encode_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const_void_ptr` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |
| `flags` | `uint` | Флаги PB_ENCODE_* для префикса длины или завершающего нулевого байта. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_ex ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct , unsigned int flags )
```

Расширенная версия pb_encode с несколькими опциями управления процессом кодирования:

PB_ENCODE_DELIMITED: добавьте длину сообщения в виде переменной.
Соответствует writeDelimitedTo() в protobuf Google API.

PB_ENCODE_NULLTERMINATED: . Добавьте к сообщению нулевой byte для завершения.
Примечание. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_ENCODE_DELIMITED — лучший вариант для совместимости.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_ex`](../document.lm2#L8096):**

```lm2
document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-545)

Источник: [pb_encode.h:79](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L79) · [pb_encode.h:93](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_ex](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)


<a id="method-capi_21725e27a32d82e2"></a>
## `pb_encode_fixed32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `const_void_ptr` | Адрес четырёхбайтового C-значения для кодирования как fixed32, sfixed32 или float. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )
```

Закодируйте значение fixed32, sfixed32 или float. Вам нужно передать pointer на C-переменную размером 4 bytes.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_fixed32`](../document.lm2#L7959):**

```lm2
document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-646)

Источник: [pb_encode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L168) · [pb_encode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_fixed32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)


<a id="method-capi_88816a066ece8c87"></a>
## `pb_encode_fixed64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `const_void_ptr` | Адрес восьмибайтового C-значения для кодирования как fixed64, sfixed64 или double. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )
```

Закодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на C-переменную размером 8 bytes.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_fixed64`](../document.lm2#L7966):**

```lm2
document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-663)

Источник: [pb_encode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L173) · [pb_encode.h:175](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_fixed64](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)


<a id="method-capi_4d8e57d91903814f"></a>
## `pb_encode_float_as_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `float` | Скалярное значение для кодирования выбранным числовым представлением Protobuf. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )
```

Закодируйте значение float, чтобы оно выглядело в закодированном сообщении как double.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_float_as_double`](../document.lm2#L7979):**

```lm2
document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-964)

Источник: [pb_encode.h:179](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L179) · [pb_encode.h:181](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_float_as_double](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)


<a id="method-capi_485f0b4ddeac7324"></a>
## `pb_encode_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `buffer` | `@const_pb_byte_t` | Данные строкового или байтового поля, записываемые после длины. † |
| `size` | `size_t` | Длина данных в байтах; завершающий ноль C-строки не кодируется. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )
```

Закодируйте field type string или byte. Для string передайте strlen(s) в качестве размера.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_string`](../document.lm2#L8038):**

```lm2
document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-725)

Источник: [pb_encode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L165) · [pb_encode.h:166](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_string](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)


<a id="method-capi_59ee3ef668f7aa1b"></a>
## `pb_encode_submessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const_void_ptr` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

Закодируйте field подсообщения. Вам нужно передать array pb_field_t и pointer на структуру, как и в случае с pb_encode(). При этом подсообщение кодируется дважды: сначала для расчета размера сообщения, а затем для его фактической записи.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_submessage`](../document.lm2#L8079):**

```lm2
document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-733)

Источник: [pb_encode.h:184](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L184) · [pb_encode.h:189](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_submessage](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)


<a id="method-capi_80b46ca6f04d3e98"></a>
## `pb_encode_svarint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `int64_t` | Скалярное значение для кодирования выбранным числовым представлением Protobuf. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )
```

Закодируйте integer в зигзагообразном format сварта. Это работает для sint32 и sint64.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_svarint`](../document.lm2#L7992):**

```lm2
document\binary\nanopb\pb_encode_svarint(input_stream input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-634)

Источник: [pb_encode.h:157](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L157) · [pb_encode.h:160](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_svarint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)


<a id="method-capi_a54e4a7cd9436da1"></a>
## `pb_encode_tag`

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

Закодируйте заголовок field, указав type провода вручную. Вам нужно использовать это, если вы хотите записать упакованные array из field callback.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_tag`](../document.lm2#L8008):**

```lm2
document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-684)

Источник: [pb_encode.h:145](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L145) · [pb_encode.h:147](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_tag](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)


<a id="method-capi_cc645e2bce8325eb"></a>
## `pb_encode_tag_for_field`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `field` | `@const_pb_field_iter_t` | Итератор, текущее поле которого задаёт номер и тип для тега. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )
```

Кодируйте заголовок field на основе type и номера field, определенных в structure field. Вызовите это из callback перед записью содержимого field.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_tag_for_field`](../document.lm2#L8052):**

```lm2
document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-690)

Источник: [pb_encode.h:141](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L141) · [pb_encode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_tag_for_field](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)


<a id="method-capi_c147d1fb808842eb"></a>
## `pb_encode_varint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `value` | `uint64_t` | Скалярное значение для кодирования выбранным числовым представлением Protobuf. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )
```

Закодируйте integer в format varint. Это работает для type field bool, enum, int32, int64, uint32 и uint64.

**Нативный результат:** `bool`.

**Форма вызова [`pb_encode_varint`](../document.lm2#L8109):**

```lm2
document\binary\nanopb\pb_encode_varint(input_stream input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-616)

Источник: [pb_encode.h:149](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L149) · [pb_encode.h:152](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_encode_varint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)


<a id="method-capi_eb471c4867fb7323"></a>
## `pb_field_iter_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `desc` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения, поля которого будут перебираться. † |
| `message` | `@` | Экземпляр C-сообщения, хранилище полей которого связывается с итератором. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )
```

Инициализируйте structure iterator field в начале. Возвращает false, если type сообщения пуст.

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin`](../document.lm2#L7740):**

```lm2
document\binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-156)

Источник: [pb_common.h:14](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L14) · [pb_common.h:16](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_begin](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)


<a id="method-capi_b893e321c12cd883"></a>
## `pb_field_iter_begin_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `desc` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения, поля которого будут перебираться. † |
| `message` | `const_void_ptr` | Экземпляр C-сообщения, хранилище полей которого связывается с итератором. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )
```

То же, что pb_field_iter_begin(), но для константного pointer сообщения. Обратите внимание, что pointer в pb_field_iter_t не будут константными, но их не следует записывать при использовании этих function.

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin_const`](../document.lm2#L7725):**

```lm2
document\binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-290)

Источник: [pb_common.h:21](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L21) · [pb_common.h:24](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_begin_const](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)


<a id="method-capi_578b259e10b59f75"></a>
## `pb_field_iter_begin_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `extension` | `@pb_extension_t` | Запись расширения с дескриптором, данными назначения и связями расширений. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )
```

Получите iterator field для field расширения.

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin_extension`](../document.lm2#L7753):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-166)

Источник: [pb_common.h:18](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L18) · [pb_common.h:19](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_begin_extension](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)


<a id="method-capi_3eb6e85baedeaa3d"></a>
## `pb_field_iter_begin_extension_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `extension` | `@const_pb_extension_t` | Запись расширения с дескриптором, данными назначения и связями расширений. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )
```

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_begin_extension_const`](../document.lm2#L7709):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-295)

Источник: [pb_common.h:25](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_begin_extension_const](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)


<a id="method-capi_9b9ee467dc069452"></a>
## `pb_field_iter_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |
| `tag` | `uint32_t` | Номер поля Protobuf для поиска в дескрипторе сообщения. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )
```

Перемещайте iterator до тех пор, пока он не укажет на field с данным тегом. Возвращает false, если такого field не существует.

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_find`](../document.lm2#L7766):**

```lm2
document\binary\nanopb\pb_field_iter_find(input_iter input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-195)

Источник: [pb_common.h:31](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L31) · [pb_common.h:33](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_find](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)


<a id="method-capi_0ce51e3e884ffe94"></a>
## `pb_field_iter_find_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_find_extension ( pb_field_iter_t * iter )
```

Найдите field type PB_LTYPE_EXTENSION или верните false, если оно не найдено. В сообщении может быть только одно field диапазона расширений.

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_find_extension`](../document.lm2#L8196):**

```lm2
document\binary\nanopb\pb_field_iter_find_extension(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-246)

Источник: [pb_common.h:35](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L35) · [pb_common.h:37](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_find_extension](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)


<a id="method-capi_b1fbdf1349b110c0"></a>
## `pb_field_iter_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Итератор полей: текущий дескриптор, тег, указатель данных, число элементов и тип поля. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_field_iter_next ( pb_field_iter_t * iter )
```

Переместить iterator к следующему field. Возвращает false, когда iterator возвращается к первому field.

**Нативный результат:** `bool`.

**Форма вызова [`pb_field_iter_next`](../document.lm2#L8202):**

```lm2
document\binary\nanopb\pb_field_iter_next(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-188)

Источник: [pb_common.h:27](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L27) · [pb_common.h:29](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_field_iter_next](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)


<a id="method-capi_2c2de848b28f8979"></a>
## `pb_get_encoded_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `@size_t` | Принимает длину в байтах, которую даст кодирование указанного сообщения. † |
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `src_struct` | `const_void_ptr` | Инициализированная C-структура, соответствующая fields; её значения кодируются либо используются для расчёта размера. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )
```

Закодируйте сообщение, чтобы получить размер закодированных данных, но не сохраняйте данные.

**Нативный результат:** `bool`.

**Форма вызова [`pb_get_encoded_size`](../document.lm2#L8124):**

```lm2
document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-566)

Источник: [pb_encode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L99) · [pb_encode.h:101](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_get_encoded_size](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)


<a id="method-capi_749724f6a09cbfc0"></a>
## `pb_istream_from_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@const_pb_byte_t` | Байты закодированного сообщения для входного потока. † |
| `msglen` | `size_t` | Фактическая длина закодированного сообщения в байтах, а не вместимость выделенного буфера. † |

**Тип результата LMX:** `pb_istream_t`.

```c
pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )
```

Создайте input stream для чтения из buffer memory.

msglen должна быть фактической длиной сообщения, а не полным размером выделенного buffer.

В качестве альтернативы вы можете использовать собственный stream, который читается непосредственно, например.
файл или сетевой socket.

**Нативный результат:** `pb_istream_t`.

**Форма вызова [`pb_istream_from_buffer`](../document.lm2#L7669):**

```lm2
document\binary\nanopb\pb_istream_from_buffer(input_buf input_msglen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-143)

Источник: [pb_decode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L143) · [pb_decode.h:151](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_istream_from_buffer](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)


<a id="method-capi_310818ad93097060"></a>
## `pb_make_string_substream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `substream` | `@pb_istream_t` | Принимает входной подпоток, ограниченный длиной следующих данных с префиксом длины. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

Создайте подпоток ограниченной длины для чтения field PB_WT_STRING.

Декодировать длину string из stream и вернуть подпоток ограниченной длины.
Не забудьте закрыть подпоток с помощью pb_close_string_substream().

**Нативный результат:** `bool`.

**Форма вызова [`pb_make_string_substream`](../document.lm2#L8221):**

```lm2
document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-365)

Источник: [pb_decode.c:362](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L362) · [pb_decode.h:208](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L208) · [pb_decode.h:209](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_make_string_substream](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)


<a id="method-capi_8176051447849d37"></a>
## `pb_ostream_from_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@pb_byte_t` | Доступный для записи буфер для закодированного сообщения. † |
| `bufsize` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `pb_ostream_t`.

```c
pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )
```

Создайте output stream для записи в buffer memory. Количество записанных byte можно узнать в потокеstream.bytes_written после кодирования сообщения.

В качестве альтернативы вы можете использовать собственный stream, который записывает непосредственно, например.
файл или сетевой socket.

**Нативный результат:** `pb_ostream_t`.

**Форма вызова [`pb_ostream_from_buffer`](../document.lm2#L7697):**

```lm2
document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-72)

Источник: [pb_encode.h:107](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L107) · [pb_encode.h:114](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_ostream_from_buffer](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)


<a id="method-capi_82670cb00e26698b"></a>
## `pb_read`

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

function для чтения из pb_istream_t. Вы можете использовать это, если вам нужно прочитать некоторые данные пользовательского заголовка или прочитать данные в callback field.

**Нативный результат:** `bool`.

**Форма вызова [`pb_read`](../document.lm2#L7888):**

```lm2
document\binary\nanopb\pb_read(input_stream input_buf input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-82)

Источник: [pb_decode.h:153](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L153) · [pb_decode.h:156](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_read](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)


<a id="method-capi_e214601120be9049"></a>
## `pb_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fields` | `@const_pb_msgdesc_t` | Сгенерированный дескриптор сообщения: номера полей, размещение, типы и обработчики для C-структуры сообщения. † |
| `dest_struct` | `@` | Декодированная C-структура сообщения, динамически выделенные поля которой освобождаются. † |

```c
void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )
```

Освободите все выделенные field pointer. Если вы используете динамическое размещение, вам следует вызывать это для любого успешно декодированного сообщения, когда вы закончите с ним. Если pb_decode() возвращает ошибку, сообщение уже выпущено.

**Нативный результат:** `void`.

**Форма вызова [`pb_release`](../document.lm2#L7683):**

```lm2
document\binary\nanopb\pb_release(input_fields input_dest_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [pb_decode.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1424) · [pb_decode.c:1440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-1440)

Источник: [pb_decode.h:133](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L133) · [pb_decode.h:137](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_release](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)


<a id="method-capi_ce05218773a74065"></a>
## `pb_skip_field`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_istream_t` | Входной поток Protobuf: обработчик чтения, его состояние, лимит оставшихся байтов и сведения об ошибке. † |
| `wire_type` | `pb_wire_type_t` | Тип кодирования пропускаемых данных поля, уже полученный из тега. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )
```

Пропустите данные payload field, учитывая type провода.

**Нативный результат:** `bool`.

**Форма вызова [`pb_skip_field`](../document.lm2#L7779):**

```lm2
document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_decode.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=ru#line-311)

Источник: [pb_decode.h:167](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L167) · [pb_decode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_skip_field](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)


<a id="method-capi_a91b7bd7b30e865e"></a>
## `pb_validate_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Байтовая строка UTF-8 с завершающим нулём для проверки кодировки. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_validate_utf8 ( const char * s )
```

Проверьте текстовую string UTF-8 .

**Нативный результат:** `bool`.

**Форма вызова [`pb_validate_utf8`](../document.lm2#L7606):**

```lm2
document\binary\nanopb\pb_validate_utf8(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_common.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=ru#line-334)

Источник: [pb_common.h:40](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L40) · [pb_common.h:41](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_validate_utf8](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)


<a id="method-capi_7cbc287123f968c0"></a>
## `pb_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@pb_ostream_t` | Выходной поток Protobuf: обработчик записи, его состояние, лимит байтов и число записанных байтов. † |
| `buf` | `@const_pb_byte_t` | Исходные байты для добавления в выходной поток. † |
| `count` | `size_t` | Число байтов для передачи через поток. † |

**Тип результата LMX:** `native_bool`.

```c
bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )
```

function для записи в stream pb_ostream_t. Вы можете использовать это, если вам нужно добавить к сообщению некоторые пользовательские заголовки.

**Нативный результат:** `bool`.

**Форма вызова [`pb_write`](../document.lm2#L8024):**

```lm2
document\binary\nanopb\pb_write(input_stream input_buf input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pb_encode.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=ru#line-93)

Источник: [pb_encode.h:131](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L131) · [pb_encode.h:134](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Protocol Buffers](https://ru.wikipedia.org/wiki/Protocol_Buffers) · [Репозиторий: nanopb: pb_write](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)
