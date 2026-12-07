# archives:nanopb — справка по методам

Закреплённая версия исходников: `nanopb-0.4.9.3`. Лицензия: Zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_1695c2b640333caa"></a>
## `pb_close_string_substream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `substream` | `pb_istream_t *` | Параметр исходного C-объявления. |

```c
bool pb_close_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_close_string_substream(stream := input_stream; substream := input_substream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:210](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eacca447bf380600"></a>
## `pb_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `dest_struct` | `void *` | Параметр исходного C-объявления. |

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

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode(stream := input_stream; fields := input_fields; dest_struct := input_dest_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:81](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L81) · [pb_decode.h:97](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)


<a id="method-capi_d09f8c7bad46bb3c"></a>
## `pb_decode_bool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `bool *` | Параметр исходного C-объявления. |

```c
bool pb_decode_bool ( pb_istream_t * stream , bool * dest )
```

Декодируйте значение bool в format varint.

Полевые декодеры

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_bool(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.c:1448](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L1448) · [pb_decode.h:182](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L182) · [pb_decode.h:183](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)


<a id="method-capi_ec49aebf299e2229"></a>
## `pb_decode_double_as_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `float *` | Параметр исходного C-объявления. |

```c
bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )
```

Декодируйте значение double в переменную float.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_double_as_float(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:204](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L204) · [pb_decode.h:205](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)


<a id="method-capi_fa118257211c9d67"></a>
## `pb_decode_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `dest_struct` | `void *` | Параметр исходного C-объявления. |
| `flags` | `unsigned int` | Параметр исходного C-объявления. |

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

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_ex(stream := input_stream; fields := input_fields; dest_struct := input_dest_struct; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L99) · [pb_decode.h:125](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)


<a id="method-capi_442a0972c3731f98"></a>
## `pb_decode_fixed32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `void *` | Параметр исходного C-объявления. |

```c
bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )
```

Декодировать значение fixed32, sfixed32 или float. Нужно передать pointer на C variable размером 4 byte.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_fixed32(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:193](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L193) · [pb_decode.h:195](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)


<a id="method-capi_840a79ecd2f52735"></a>
## `pb_decode_fixed64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `void *` | Параметр исходного C-объявления. |

```c
bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )
```

Декодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на переменную C размером 8 bytes.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_fixed64(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:198](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L198) · [pb_decode.h:200](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)


<a id="method-capi_d9aadb871499d889"></a>
## `pb_decode_svarint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `int64_t *` | Параметр исходного C-объявления. |

```c
bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )
```

Декодируйте integer в format зигзагообразного сваринта. Это работает для sint32 и sint64.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_svarint(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:185](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L185) · [pb_decode.h:188](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)


<a id="method-capi_bc02e1b443fd3ecf"></a>
## `pb_decode_tag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `wire_type` | `pb_wire_type_t *` | Параметр исходного C-объявления. |
| `tag` | `uint32_t *` | Параметр исходного C-объявления. |
| `eof` | `bool *` | Параметр исходного C-объявления. |

```c
bool pb_decode_tag ( pb_istream_t * stream , pb_wire_type_t * wire_type , uint32_t * tag , bool * eof )
```

Раскодируйте тег для следующего field в stream. Указывает type провода и тег field. В конце сообщения возвращает false и присваивает eof значение true.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_tag(stream := input_stream; wire_type := input_wire_type; tag := input_tag; eof := input_eof)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:163](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L163) · [pb_decode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)


<a id="method-capi_d4b0434a59cbbe38"></a>
## `pb_decode_varint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `uint64_t *` | Параметр исходного C-объявления. |

```c
bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )
```

Декодируйте integer в format varint. Это работает для type field enum, int32, int64, uint32 и uint64.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_varint(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L170) · [pb_decode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)


<a id="method-capi_332269acbc6c4581"></a>
## `pb_decode_varint32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `dest` | `uint32_t *` | Параметр исходного C-объявления. |

```c
bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )
```

Декодируйте integer в format varint. Это работает для type field enum, int32 и uint32.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_decode_varint32(stream := input_stream; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:178](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L178) · [pb_decode.h:180](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)


<a id="method-capi_3eab66be499737ff"></a>
## `pb_default_field_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `istream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `ostream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `field` | `const pb_field_t *` | Параметр исходного C-объявления. |

```c
extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_default_field_callback(istream := input_istream; ostream := input_ostream; field := input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb.h:438](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb.h#L438)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33f10b4ea11fed0d"></a>
## `pb_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `src_struct` | `const void *` | Параметр исходного C-объявления. |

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

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode(stream := input_stream; fields := input_fields; src_struct := input_src_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.c:517](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.c#L517) · [pb_encode.h:63](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L63) · [pb_encode.h:77](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)


<a id="method-capi_fd5681b3d8d2645f"></a>
## `pb_encode_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `src_struct` | `const void *` | Параметр исходного C-объявления. |
| `flags` | `unsigned int` | Параметр исходного C-объявления. |

```c
bool pb_encode_ex ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct , unsigned int flags )
```

Расширенная версия pb_encode с несколькими опциями управления процессом кодирования:

PB_ENCODE_DELIMITED: добавьте длину сообщения в виде переменной.
Соответствует writeDelimitedTo() в protobuf Google API.

PB_ENCODE_NULLTERMINATED: . Добавьте к сообщению нулевой byte для завершения.
Примечание. Такое поведение не поддерживается в большинстве других реализаций protobuf, поэтому PB_ENCODE_DELIMITED — лучший вариант для совместимости.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_ex(stream := input_stream; fields := input_fields; src_struct := input_src_struct; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:79](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L79) · [pb_encode.h:93](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)


<a id="method-capi_21725e27a32d82e2"></a>
## `pb_encode_fixed32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `value` | `const void *` | Параметр исходного C-объявления. |

```c
bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )
```

Закодируйте значение fixed32, sfixed32 или float. Вам нужно передать pointer на C-переменную размером 4 bytes.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_fixed32(stream := input_stream; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L168) · [pb_encode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)


<a id="method-capi_88816a066ece8c87"></a>
## `pb_encode_fixed64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `value` | `const void *` | Параметр исходного C-объявления. |

```c
bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )
```

Закодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на C-переменную размером 8 bytes.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_fixed64(stream := input_stream; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L173) · [pb_encode.h:175](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)


<a id="method-capi_4d8e57d91903814f"></a>
## `pb_encode_float_as_double`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `value` | `float` | Параметр исходного C-объявления. |

```c
bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )
```

Закодируйте значение float, чтобы оно выглядело в закодированном сообщении как double.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_float_as_double(stream := input_stream; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:179](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L179) · [pb_encode.h:181](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)


<a id="method-capi_485f0b4ddeac7324"></a>
## `pb_encode_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `buffer` | `const pb_byte_t *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )
```

Закодируйте field type string или byte. Для string передайте strlen(s) в качестве размера.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_string(stream := input_stream; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L165) · [pb_encode.h:166](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)


<a id="method-capi_59ee3ef668f7aa1b"></a>
## `pb_encode_submessage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `src_struct` | `const void *` | Параметр исходного C-объявления. |

```c
bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

Закодируйте field подсообщения. Вам нужно передать array pb_field_t и pointer на структуру, как и в случае с pb_encode(). При этом подсообщение кодируется дважды: сначала для расчета размера сообщения, а затем для его фактической записи.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_submessage(stream := input_stream; fields := input_fields; src_struct := input_src_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:184](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L184) · [pb_encode.h:189](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)


<a id="method-capi_80b46ca6f04d3e98"></a>
## `pb_encode_svarint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `value` | `int64_t` | Параметр исходного C-объявления. |

```c
bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )
```

Закодируйте integer в зигзагообразном format сварта. Это работает для sint32 и sint64.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_svarint(stream := input_stream; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:157](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L157) · [pb_encode.h:160](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)


<a id="method-capi_a54e4a7cd9436da1"></a>
## `pb_encode_tag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `wiretype` | `pb_wire_type_t` | Параметр исходного C-объявления. |
| `field_number` | `uint32_t` | Параметр исходного C-объявления. |

```c
bool pb_encode_tag ( pb_ostream_t * stream , pb_wire_type_t wiretype , uint32_t field_number )
```

Закодируйте заголовок field, указав type провода вручную. Вам нужно использовать это, если вы хотите записать упакованные array из field callback.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_tag(stream := input_stream; wiretype := input_wiretype; field_number := input_field_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:145](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L145) · [pb_encode.h:147](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)


<a id="method-capi_cc645e2bce8325eb"></a>
## `pb_encode_tag_for_field`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `field` | `const pb_field_iter_t *` | Параметр исходного C-объявления. |

```c
bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )
```

Кодируйте заголовок field на основе type и номера field, определенных в structure field. Вызовите это из callback перед записью содержимого field.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_tag_for_field(stream := input_stream; field := input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:141](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L141) · [pb_encode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)


<a id="method-capi_c147d1fb808842eb"></a>
## `pb_encode_varint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `value` | `uint64_t` | Параметр исходного C-объявления. |

```c
bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )
```

Закодируйте integer в format varint. Это работает для type field bool, enum, int32, int64, uint32 и uint64.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_encode_varint(stream := input_stream; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:149](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L149) · [pb_encode.h:152](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)


<a id="method-capi_eb471c4867fb7323"></a>
## `pb_field_iter_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |
| `desc` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `message` | `void *` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )
```

Инициализируйте structure iterator field в начале. Возвращает false, если type сообщения пуст.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_begin(iter := input_iter; desc := input_desc; message := input_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:14](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L14) · [pb_common.h:16](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)


<a id="method-capi_b893e321c12cd883"></a>
## `pb_field_iter_begin_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |
| `desc` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `message` | `const void *` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )
```

То же, что pb_field_iter_begin(), но для константного pointer сообщения. Обратите внимание, что pointer в pb_field_iter_t не будут константными, но их не следует записывать при использовании этих function.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_begin_const(iter := input_iter; desc := input_desc; message := input_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:21](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L21) · [pb_common.h:24](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)


<a id="method-capi_578b259e10b59f75"></a>
## `pb_field_iter_begin_extension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |
| `extension` | `pb_extension_t *` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )
```

Получите iterator field для field расширения.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension(iter := input_iter; extension := input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:18](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L18) · [pb_common.h:19](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)


<a id="method-capi_3eb6e85baedeaa3d"></a>
## `pb_field_iter_begin_extension_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |
| `extension` | `const pb_extension_t *` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension_const(iter := input_iter; extension := input_extension)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:25](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b9ee467dc069452"></a>
## `pb_field_iter_find`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |
| `tag` | `uint32_t` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )
```

Перемещайте iterator до тех пор, пока он не укажет на field с данным тегом. Возвращает false, если такого field не существует.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_find(iter := input_iter; tag := input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:31](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L31) · [pb_common.h:33](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)


<a id="method-capi_0ce51e3e884ffe94"></a>
## `pb_field_iter_find_extension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_find_extension ( pb_field_iter_t * iter )
```

Найдите field type PB_LTYPE_EXTENSION или верните false, если оно не найдено. В сообщении может быть только одно field диапазона расширений.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_find_extension(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:35](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L35) · [pb_common.h:37](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)


<a id="method-capi_b1fbdf1349b110c0"></a>
## `pb_field_iter_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Параметр исходного C-объявления. |

```c
bool pb_field_iter_next ( pb_field_iter_t * iter )
```

Переместить iterator к следующему field. Возвращает false, когда iterator возвращается к первому field.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_field_iter_next(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:27](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L27) · [pb_common.h:29](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)


<a id="method-capi_2c2de848b28f8979"></a>
## `pb_get_encoded_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t *` | Параметр исходного C-объявления. |
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `src_struct` | `const void *` | Параметр исходного C-объявления. |

```c
bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )
```

Закодируйте сообщение, чтобы получить размер закодированных данных, но не сохраняйте данные.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_get_encoded_size(size := input_size; fields := input_fields; src_struct := input_src_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L99) · [pb_encode.h:101](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)


<a id="method-capi_749724f6a09cbfc0"></a>
## `pb_istream_from_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const pb_byte_t *` | Параметр исходного C-объявления. |
| `msglen` | `size_t` | Параметр исходного C-объявления. |

```c
pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )
```

Создайте input stream для чтения из buffer memory.

msglen должна быть фактической длиной сообщения, а не полным размером выделенного buffer.

В качестве альтернативы вы можете использовать собственный stream, который читается непосредственно, например.
файл или сетевой socket.

**Native result:** `pb_istream_t`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_istream_from_buffer(buf := input_buf; msglen := input_msglen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L143) · [pb_decode.h:151](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)


<a id="method-capi_310818ad93097060"></a>
## `pb_make_string_substream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `substream` | `pb_istream_t *` | Параметр исходного C-объявления. |

```c
bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

Создайте подпоток ограниченной длины для чтения field PB_WT_STRING.

Декодировать длину string из stream и вернуть подпоток ограниченной длины.
Не забудьте закрыть подпоток с помощью pb_close_string_substream().

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_make_string_substream(stream := input_stream; substream := input_substream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.c:362](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L362) · [pb_decode.h:208](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L208) · [pb_decode.h:209](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)


<a id="method-capi_8176051447849d37"></a>
## `pb_ostream_from_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `pb_byte_t *` | Параметр исходного C-объявления. |
| `bufsize` | `size_t` | Параметр исходного C-объявления. |

```c
pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )
```

Создайте output stream для записи в buffer memory. Количество записанных byte можно узнать в потокеstream.bytes_written после кодирования сообщения.

В качестве альтернативы вы можете использовать собственный stream, который записывает непосредственно, например.
файл или сетевой socket.

**Native result:** `pb_ostream_t`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_ostream_from_buffer(buf := input_buf; bufsize := input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:107](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L107) · [pb_encode.h:114](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)


<a id="method-capi_82670cb00e26698b"></a>
## `pb_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `buf` | `pb_byte_t *` | Параметр исходного C-объявления. |
| `count` | `size_t` | Параметр исходного C-объявления. |

```c
bool pb_read ( pb_istream_t * stream , pb_byte_t * buf , size_t count )
```

function для чтения из pb_istream_t. Вы можете использовать это, если вам нужно прочитать некоторые данные пользовательского заголовка или прочитать данные в callback field.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_read(stream := input_stream; buf := input_buf; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:153](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L153) · [pb_decode.h:156](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)


<a id="method-capi_e214601120be9049"></a>
## `pb_release`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fields` | `const pb_msgdesc_t *` | Параметр исходного C-объявления. |
| `dest_struct` | `void *` | Параметр исходного C-объявления. |

```c
void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )
```

Освободите все выделенные field pointer. Если вы используете динамическое размещение, вам следует вызывать это для любого успешно декодированного сообщения, когда вы закончите с ним. Если pb_decode() возвращает ошибку, сообщение уже выпущено.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_release(fields := input_fields; dest_struct := input_dest_struct)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:133](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L133) · [pb_decode.h:137](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)


<a id="method-capi_ce05218773a74065"></a>
## `pb_skip_field`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_istream_t *` | Параметр исходного C-объявления. |
| `wire_type` | `pb_wire_type_t` | Параметр исходного C-объявления. |

```c
bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )
```

Пропустите данные payload field, учитывая type провода.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_skip_field(stream := input_stream; wire_type := input_wire_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_decode.h:167](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L167) · [pb_decode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)


<a id="method-capi_a91b7bd7b30e865e"></a>
## `pb_validate_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
bool pb_validate_utf8 ( const char * s )
```

Проверьте текстовую string UTF-8 .

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_validate_utf8(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_common.h:40](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L40) · [pb_common.h:41](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)


<a id="method-capi_7cbc287123f968c0"></a>
## `pb_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `pb_ostream_t *` | Параметр исходного C-объявления. |
| `buf` | `const pb_byte_t *` | Параметр исходного C-объявления. |
| `count` | `size_t` | Параметр исходного C-объявления. |

```c
bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )
```

function для записи в stream pb_ostream_t. Вы можете использовать это, если вам нужно добавить к сообщению некоторые пользовательские заголовки.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\binary\nanopb\pb_write(stream := input_stream; buf := input_buf; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pb_encode.h:131](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L131) · [pb_encode.h:134](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)
