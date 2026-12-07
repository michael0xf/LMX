# netsurf_extra:libparserutils — справка по методам

Закреплённая версия исходников: `0.2.5`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_d21de8e81c08d6f6"></a>
## `parserutils_buffer_append`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | buffer, к которому нужно добавить |
| `data` | `const uint8_t *` | Данные для добавления |
| `len` | `size_t` | Длина добавляемых данных в byte. |

```c
parserutils_error parserutils_buffer_append ( parserutils_buffer * buffer , const uint8_t * data , size_t len )
```

Добавить данные в buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_append(buffer := input_buffer; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:112](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L112) · [buffer.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)


<a id="method-capi_1e156a884096905a"></a>
## `parserutils_buffer_appendv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | Параметр исходного C-объявления. |
| `count` | `size_t` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
parserutils_error parserutils_buffer_appendv ( parserutils_buffer * buffer , size_t count , ... )
```

**Native result:** `parserutils_error`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [buffer.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a69a57eb940bae13"></a>
## `parserutils_buffer_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer * *` | pointer на место для получения buffer memory |

```c
parserutils_error parserutils_buffer_create ( parserutils_buffer * * buffer )
```

Создать buffer memory

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter, PARSERUTILS_NOMEM при нехватке memory.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_create(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:15](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L15) · [buffer.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)


<a id="method-capi_b619cbe29f2671f5"></a>
## `parserutils_buffer_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | buffer для уничтожения |

```c
parserutils_error parserutils_buffer_destroy ( parserutils_buffer * buffer )
```

Уничтожить buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_destroy(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L49) · [buffer.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)


<a id="method-capi_10d0a5d1797e2861"></a>
## `parserutils_buffer_discard`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | buffer, из которого удаляются данные |
| `offset` | `size_t` | offset в buffer начала раздела |
| `len` | `size_t` | Количество byte, которые нужно отбросить |

```c
parserutils_error parserutils_buffer_discard ( parserutils_buffer * buffer , size_t offset , size_t len )
```

Отбросить раздел buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_discard(buffer := input_buffer; offset := input_offset; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:200](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L200) · [buffer.h:37](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)


<a id="method-capi_cb8a4a9f70641602"></a>
## `parserutils_buffer_grow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | buffer для расширения |

```c
parserutils_error parserutils_buffer_grow ( parserutils_buffer * buffer )
```

Расширить объем пространства, выделенного для buffer memory.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_grow(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:229](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L229) · [buffer.h:40](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)


<a id="method-capi_acf24a41f17c67d9"></a>
## `parserutils_buffer_insert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | buffer для вставки |
| `offset` | `size_t` | offset в buffer для вставки. |
| `data` | `const uint8_t *` | Данные для вставки |
| `len` | `size_t` | Длина в byte данных для вставки. |

```c
parserutils_error parserutils_buffer_insert ( parserutils_buffer * buffer , size_t offset , const uint8_t * data , size_t len )
```

Вставка данных в buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_insert(buffer := input_buffer; offset := input_offset; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:166](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L166) · [buffer.h:35](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)


<a id="method-capi_93d408d1105e17fa"></a>
## `parserutils_buffer_randomise`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `parserutils_buffer *` | Параметр исходного C-объявления. |

```c
parserutils_error parserutils_buffer_randomise ( parserutils_buffer * buffer )
```

**Native result:** `parserutils_error`.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_buffer_randomise(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.h:42](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04c781057d8334f5"></a>
## `parserutils_charset_codec_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `charset` | `const char *` | Целевая кодировка |
| `codec` | `parserutils_charset_codec * *` | pointer на место для получения instance кодека |

```c
parserutils_error parserutils_charset_codec_create ( const char * charset , parserutils_charset_codec * * codec )
```

Создайте кодек кодировки

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_create(charset := input_charset; codec := input_codec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L28) · [codec.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L91) · [codec.h:92](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L92)


<a id="method-capi_c049d180df59dd7c"></a>
## `parserutils_charset_codec_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `codec` | `parserutils_charset_codec *` | Кодек, который нужно использовать |
| `source` | `const uint8_t * *` | pointer на pointer на исходные данные |
| `sourcelen` | `size_t *` | pointer на длину (в byte) исходных данных |
| `dest` | `uint8_t * *` | pointer на pointer на output buffer |
| `destlen` | `size_t *` | pointer на длину (в byte) output buffer |

```c
parserutils_error parserutils_charset_codec_decode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

Декодируйте фрагмент данных в кодировке кодека в UCS-4.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

Вызовите это с исходной длиной 0, чтобы очистить все buffer.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_decode(codec := input_codec; source := input_source; sourcelen := input_sourcelen; dest := input_dest; destlen := input_destlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L149) · [codec.h:110](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L110) · [codec.h:111](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L111)


<a id="method-capi_debcb3d5f7419d5a"></a>
## `parserutils_charset_codec_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `codec` | `parserutils_charset_codec *` | Кодек для уничтожения |

```c
parserutils_error parserutils_charset_codec_destroy ( parserutils_charset_codec * codec )
```

Уничтожить кодек кодировки

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_destroy(codec := input_codec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L80) · [codec.h:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L94) · [codec.h:95](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L95)


<a id="method-capi_7bd8f79ee87a27f5"></a>
## `parserutils_charset_codec_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `codec` | `parserutils_charset_codec *` | Кодек, который нужно использовать |
| `source` | `const uint8_t * *` | pointer на pointer на исходные данные |
| `sourcelen` | `size_t *` | pointer на длину (в byte) исходных данных |
| `dest` | `uint8_t * *` | pointer на pointer на output buffer |
| `destlen` | `size_t *` | pointer на длину (в byte) output buffer |

```c
parserutils_error parserutils_charset_codec_encode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

Закодируйте фрагмент данных UCS-4  в кодировку кодека.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_encode(codec := input_codec; source := input_source; sourcelen := input_sourcelen; dest := input_dest; destlen := input_destlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:124](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L124) · [codec.h:104](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L104) · [codec.h:105](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L105)


<a id="method-capi_4ddda6200d64308c"></a>
## `parserutils_charset_codec_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `codec` | `parserutils_charset_codec *` | Кодек для сброса |

```c
parserutils_error parserutils_charset_codec_reset ( parserutils_charset_codec * codec )
```

Сбросить кодек кодировки

Очистить состояние кодировки кодека кодировки

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_reset(codec := input_codec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L176) · [codec.h:116](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L116) · [codec.h:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L117)


<a id="method-capi_ef302159dd710cef"></a>
## `parserutils_charset_codec_setopt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `codec` | `parserutils_charset_codec *` | Кодек для настройки |
| `type` | `parserutils_charset_codec_opttype` | type опции кодека для настройки |
| `params` | `parserutils_charset_codec_optparams *` | parameter, специфичные для опции |

```c
parserutils_error parserutils_charset_codec_setopt ( parserutils_charset_codec * codec , parserutils_charset_codec_opttype type , parserutils_charset_codec_optparams * params )
```

Настройте кодек кодировки

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_setopt(codec := input_codec; type := input_type; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L99) · [codec.h:98](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L98) · [codec.h:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L99)


<a id="method-capi_3cad491b1a01facf"></a>
## `parserutils_charset_mibenum_from_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alias` | `const char *` | Псевдоним для поиска |
| `len` | `size_t` | Длина string псевдонима |

```c
uint16_t parserutils_charset_mibenum_from_name ( const char * alias , size_t len )
```

Преобразование псевдонима кодировки в значение перечисления MIB.

Получите значение перечисления MIB, присвоенное имени кодировки.

**Результат:** Значение перечисления MIB или 0, если не найдено.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_from_name(alias := input_alias; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [aliases.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L100) · [mibenum.h:22](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L22) · [mibenum.h:23](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L23)


<a id="method-capi_cdf1f7738e4412c0"></a>
## `parserutils_charset_mibenum_is_unicode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mibenum` | `uint16_t` | Перечисление MIB, которое следует учитывать. |

```c
bool parserutils_charset_mibenum_is_unicode ( uint16_t mibenum )
```

Определите, представляет ли значение перечисления MIB вариант Юникода.

Определить, является ли parserutils_charset Unicode

**Результат:** true, если вариант Unicode, и false в противном случае

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(mibenum := input_mibenum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [aliases.c:141](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L141) · [mibenum.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L26) · [mibenum.h:27](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L27)


<a id="method-capi_6840abf2d887854c"></a>
## `parserutils_charset_mibenum_to_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mibenum` | `uint16_t` | Значение перечисления MIB |

```c
const char * parserutils_charset_mibenum_to_name ( uint16_t mibenum )
```

Преобразование значения перечисления MIB в псевдоним кодировки.

Получите каноническое имя кодировки из перечисления MIB.

**Результат:** pointer на каноническое имя или NULL, если не найден.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_to_name(mibenum := input_mibenum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [aliases.c:121](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L121) · [mibenum.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L24) · [mibenum.h:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L25)


<a id="method-capi_93f153b163b8b053"></a>
## `parserutils_charset_utf16_char_byte_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | pointer на начало символа |
| `len` | `size_t *` | pointer на местоположение для получения длины |

```c
parserutils_error parserutils_charset_utf16_char_byte_length ( const uint8_t * s , size_t * len )
```

Вычислить длину (в byte) символа UTF-16 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:126](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L126) · [utf16.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L31)


<a id="method-capi_26c262fad9d07c2d"></a>
## `parserutils_charset_utf16_from_ucs4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ucs4` | `uint32_t` | Символ для обработки (0 <= c <= 0x7FFFFFFF) (порядок байтов хоста) |
| `s` | `uint8_t *` | pointer на output buffer длиной 4 byte |
| `len` | `size_t *` | pointer на местоположение для получения длины многобайтовой последовательности |

```c
parserutils_error parserutils_charset_utf16_from_ucs4 ( uint32_t ucs4 , uint8_t * s , size_t * len )
```

Преобразование одного символа UCS-4  в последовательность UTF-16 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(ucs4 := input_ucs4; s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:62](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L62) · [utf16.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L26)


<a id="method-capi_4dea5386af0e80ae"></a>
## `parserutils_charset_utf16_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string |
| `max` | `size_t` | Максимальная длина |
| `len` | `size_t *` | pointer на местоположение для получения длины string |

```c
parserutils_error parserutils_charset_utf16_length ( const uint8_t * s , size_t max , size_t * len )
```

Вычислить длину (в символах) ограниченной string UTF-16

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_length(s := input_s; max := input_max; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L94) · [utf16.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L29)


<a id="method-capi_160b021ed14ce03c"></a>
## `parserutils_charset_utf16_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string (предполагается допустимой) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `uint32_t *` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf16_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-16 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next(s := input_s; len := input_len; off := input_off; nextoff := input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L176) · [utf16.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L36)


<a id="method-capi_0452c044155478b6"></a>
## `parserutils_charset_utf16_next_paranoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string (предположительно имеет сомнительную достоверность) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `uint32_t *` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf16_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-16 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(s := input_s; len := input_len; off := input_off; nextoff := input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:204](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L204) · [utf16.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L39)


<a id="method-capi_d47d8579e47d8dd3"></a>
## `parserutils_charset_utf16_prev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `prevoff` | `uint32_t *` | pointer на место для получения offset первого byte предыдущего допустимого символа. |

```c
parserutils_error parserutils_charset_utf16_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

Найти предыдущую легальную string UTF-16 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_prev(s := input_s; off := input_off; prevoff := input_prevoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L149) · [utf16.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L34)


<a id="method-capi_f463b7e3aae915c8"></a>
## `parserutils_charset_utf16_to_ucs4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | Последовательность обработки |
| `len` | `size_t` | Длина последовательности в byte |
| `ucs4` | `uint32_t *` | pointer на местоположение для получения символа UCS-4  (порядок байтов хоста) |
| `clen` | `size_t *` | pointer на место для получения байтовой длины последовательности UTF-16 |

```c
parserutils_error parserutils_charset_utf16_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

Преобразование последовательности UTF-16  в один символ UCS-4 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(s := input_s; len := input_len; ucs4 := input_ucs4; clen := input_clen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:18](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L18) · [utf16.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L24)


<a id="method-capi_1463e704c4b4154e"></a>
## `parserutils_charset_utf8_char_byte_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | pointer на начало символа |
| `len` | `size_t *` | pointer на местоположение для получения длины |

```c
parserutils_error parserutils_charset_utf8_char_byte_length ( const uint8_t * s , size_t * len )
```

Вычислить длину (в byte) символа UTF-8 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L100) · [utf8.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L31)


<a id="method-capi_adc30cec288227d4"></a>
## `parserutils_charset_utf8_from_ucs4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ucs4` | `uint32_t` | Символ для обработки (0 <= c <= 0x7FFFFFFF) (порядок байтов хоста) |
| `s` | `uint8_t * *` | pointer на pointer на output buffer, обновляемый при выходе |
| `len` | `size_t *` | pointer на длину output buffer в byte, обновляемый при выходе |

```c
parserutils_error parserutils_charset_utf8_from_ucs4 ( uint32_t ucs4 , uint8_t * * s , size_t * len )
```

Преобразование одного символа UCS-4  в многобайтовую последовательность UTF-8 .

Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(ucs4 := input_ucs4; s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L61) · [utf8.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L26)


<a id="method-capi_2dff577fc7fcdab5"></a>
## `parserutils_charset_utf8_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string |
| `max` | `size_t` | Максимальная длина |
| `len` | `size_t *` | pointer на местоположение для получения длины string |

```c
parserutils_error parserutils_charset_utf8_length ( const uint8_t * s , size_t max , size_t * len )
```

Вычислить длину (в символах) ограниченной string UTF-8

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_length(s := input_s; max := input_max; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:82](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L82) · [utf8.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L29)


<a id="method-capi_2ae203aaf4047d5e"></a>
## `parserutils_charset_utf8_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string (предполагается допустимой) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `uint32_t *` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf8_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-8 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next(s := input_s; len := input_len; off := input_off; nextoff := input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:136](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L136) · [utf8.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L36)


<a id="method-capi_8dd06372deeb00e9"></a>
## `parserutils_charset_utf8_next_paranoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string (предположительно имеет сомнительную достоверность) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `uint32_t *` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf8_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-8 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(s := input_s; len := input_len; off := input_off; nextoff := input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:156](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L156) · [utf8.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L39)


<a id="method-capi_a13930b2a05273c6"></a>
## `parserutils_charset_utf8_prev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `prevoff` | `uint32_t *` | pointer на место для получения offset первого byte предыдущего допустимого символа. |

```c
parserutils_error parserutils_charset_utf8_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

Найти предыдущую легальную string UTF-8 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_prev(s := input_s; off := input_off; prevoff := input_prevoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L117) · [utf8.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L34)


<a id="method-capi_cd9cb5717e85bcd9"></a>
## `parserutils_charset_utf8_to_ucs4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const uint8_t *` | Последовательность обработки |
| `len` | `size_t` | Длина последовательности |
| `ucs4` | `uint32_t *` | pointer на местоположение для получения символа UCS-4  (порядок байтов хоста) |
| `clen` | `size_t *` | pointer на место для получения байтовой длины последовательности UTF-8 |

```c
parserutils_error parserutils_charset_utf8_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

Преобразование многобайтовой последовательности UTF-8  в один символ UCS-4 .

Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(s := input_s; len := input_len; ucs4 := input_ucs4; clen := input_clen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L39) · [utf8.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L24)


<a id="method-capi_99e3cf4a3252993f"></a>
## `parserutils_error_from_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | string, содержащая имя ошибки |
| `len` | `size_t` | Длина string (byte) |

```c
parserutils_error parserutils_error_from_string ( const char * str , size_t len )
```

Преобразование string в значение ошибки parserutils

Преобразование строкового представления имени ошибки в error code parserutils.

**Результат:** error code или PARSERUTILS_OK, если неизвестен.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_error_from_string(str := input_str; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [errors.c:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L52) · [errors.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L32) · [errors.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L33)


<a id="method-capi_63e55d793af8587b"></a>
## `parserutils_error_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `error` | `parserutils_error` | error code для преобразования |

```c
const char * parserutils_error_to_string ( parserutils_error error )
```

Преобразование значения ошибки parserutils в string

Преобразование error code parserutils в string

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_error_to_string(error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [errors.c:12](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L12) · [errors.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L30) · [errors.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L31)


<a id="method-capi_2c34957c0bb6eecd"></a>
## `parserutils_inputstream_advance`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | stream, позицию которого продвигать |
| `bytes` | `size_t` | Количество byte для продвижения |

```c
static inline void parserutils_inputstream_advance ( parserutils_inputstream * stream , size_t bytes )
```

Переместить текущую позицию stream

**Native result:** `void`.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_advance(stream := input_stream; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.h:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L145) · [inputstream.h:151](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)


<a id="method-capi_7942889af8a252d3"></a>
## `parserutils_inputstream_append`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | input stream для добавления данных |
| `data` | `const uint8_t *` | Данные для добавления (в кодировке документа) или NULL для flag EOF. |
| `len` | `size_t` | Длина данных в byte |

```c
parserutils_error parserutils_inputstream_append ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

Добавить данные во input stream

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_append(stream := input_stream; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:161](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L161) · [inputstream.h:56](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L56) · [inputstream.h:57](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L57)


<a id="method-capi_b0ea4f7728cf491e"></a>
## `parserutils_inputstream_change_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | input stream для изменения |
| `enc` | `const char *` | Имя кодировки |
| `source` | `uint32_t` | Идентификатор источника кодировки |

```c
parserutils_error parserutils_inputstream_change_charset ( parserutils_inputstream * stream , const char * enc , uint32_t source )
```

Изменить кодировку документа

Измените исходную кодировку input stream

**Результат:** PARSERUTILS_OK в случае успеха, PARSERUTILS_BADPARM в случае неверных parameter, PARSERUTILS_INVALID, если вызывается после чтения данных из stream, PARSERUTILS_BADENCODING, если кодировка не поддерживается, PARSERUTILS_NOMEM в случае исчерпания memory.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_change_charset(stream := input_stream; enc := input_enc; source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:309](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L309) · [inputstream.h:174](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L174) · [inputstream.h:175](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L175)


<a id="method-capi_4df13508fa7c1813"></a>
## `parserutils_inputstream_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `const char *` | Кодировка документа или NULL для автоматического определения |
| `encsrc` | `uint32_t` | Значение источника кодирования, если указано, или 0. |
| `csdetect` | `parserutils_charset_detect_func` | function определения кодировки или NULL |
| `stream` | `parserutils_inputstream * *` | pointer на место для получения instance stream |

```c
parserutils_error parserutils_inputstream_create ( const char * enc , uint32_t encsrc , parserutils_charset_detect_func csdetect , parserutils_inputstream * * stream )
```

Создать input stream

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

Значение 0 определяется как источник кодирования с самым низким приоритетом (т. е. резервная кодировка по умолчанию). Помимо этого, никакая дальнейшая интерпретация источника кодирования не производится.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_create(enc := input_enc; encsrc := input_encsrc; csdetect := input_csdetect; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:43](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L43) · [inputstream.h:48](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L48) · [inputstream.h:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L49)


<a id="method-capi_9cf443765e870cef"></a>
## `parserutils_inputstream_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | input stream для уничтожения |

```c
parserutils_error parserutils_inputstream_destroy ( parserutils_inputstream * stream )
```

Уничтожить input stream

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_destroy(stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:138](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L138) · [inputstream.h:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L52) · [inputstream.h:53](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L53)


<a id="method-capi_935aadb691a208c5"></a>
## `parserutils_inputstream_insert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | input stream для вставки в |
| `data` | `const uint8_t *` | Данные для вставки (UTF-8 encoded) |
| `len` | `size_t` | Длина данных в byte |

```c
parserutils_error parserutils_inputstream_insert ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

Вставить данные в stream в текущем местоположении

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_insert(stream := input_stream; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:187](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L187) · [inputstream.h:60](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L60) · [inputstream.h:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L61)


<a id="method-capi_4a25dca357aa3913"></a>
## `parserutils_inputstream_peek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | Стрим для просмотра |
| `offset` | `size_t` | Байтовое offset начала символа |
| `ptr` | `const uint8_t * *` | pointer на местоположение для получения pointer на символьные данные |
| `length` | `size_t *` | pointer на место для получения длины символа (в byte) |

```c
static inline parserutils_error parserutils_inputstream_peek ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )
```

Посмотрите на символ в stream, который начинается со offset byte от курсора.

**Результат:** PARSERUTILS_OK — при успехе,
_NEEDDATA — при достижении конца доступных входных данных,
_EOF — при достижении конца всех входных данных,
_BADENCODING — если входные данные невозможно декодировать,
_NOMEM — при нехватке memory,
_BADPARM — при неверных parameter.

После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek(stream := input_stream; offset := input_offset; ptr := input_ptr; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.h:70](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L70) · [inputstream.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)


<a id="method-capi_b79a2aa160f8aa4c"></a>
## `parserutils_inputstream_peek_slow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | Стрим для просмотра |
| `offset` | `size_t` | Байтовое offset начала символа |
| `ptr` | `const uint8_t * *` | pointer на местоположение для получения pointer на символьные данные |
| `length` | `size_t *` | pointer на место для получения длины символа (в byte) |

```c
parserutils_error parserutils_inputstream_peek_slow ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )
```

Медленная форма css_inputstream_peek.

Посмотрите на символ в stream, который начинается со offset byte от курсора (медленная версия).

**Результат:** PARSERUTILS_OK — при успехе,
_NEEDDATA — при достижении конца доступных входных данных,
_EOF — при достижении конца всех входных данных,
_BADENCODING — если входные данные невозможно декодировать,
_NOMEM — при нехватке memory,
_BADPARM — при неверных parameter.

После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek_slow(stream := input_stream; offset := input_offset; ptr := input_ptr; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:211](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L211) · [inputstream.h:65](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L65) · [inputstream.h:66](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L66)


<a id="method-capi_b4999d551a756095"></a>
## `parserutils_inputstream_read_charset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `parserutils_inputstream *` | input stream для запроса |
| `source` | `uint32_t *` | pointer на местоположение для получения идентификатора источника кодировки |

```c
const char * parserutils_inputstream_read_charset ( parserutils_inputstream * stream , uint32_t * source )
```

Прочитать кодировку документа

Прочитайте исходную кодировку input stream.

**Результат:** pointer на имя кодировки (постоянный; не освобождать)

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_inputstream_read_charset(stream := input_stream; source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:285](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L285) · [inputstream.h:171](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L171) · [inputstream.h:172](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L172)


<a id="method-capi_9ff3080f9aa1aa5d"></a>
## `parserutils_stack_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item_size` | `size_t` | Длина в byte элемента в stack |
| `chunk_size` | `size_t` | Количество слотов stack в чанке |
| `stack` | `parserutils_stack * *` | pointer на место для получения instance stack |

```c
parserutils_error parserutils_stack_create ( size_t item_size , size_t chunk_size , parserutils_stack * * stack )
```

Создать stack

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter PARSERUTILS_NOMEM при нехватке memory

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_stack_create(item_size := input_item_size; chunk_size := input_chunk_size; stack := input_stack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L25) · [stack.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L24)


<a id="method-capi_ef8677069caf987b"></a>
## `parserutils_stack_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stack` | `parserutils_stack *` | stack, который нужно уничтожить |

```c
parserutils_error parserutils_stack_destroy ( parserutils_stack * stack )
```

Уничтожить instance stack

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_stack_destroy(stack := input_stack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L63) · [stack.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L26)


<a id="method-capi_911edf4d67cb15ec"></a>
## `parserutils_stack_get_current`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stack` | `parserutils_stack *` | stack для проверки |

```c
void * parserutils_stack_get_current ( parserutils_stack * stack )
```

Получить pointer на текущий элемент в stack

**Результат:** pointer на элемент в stack или NULL, если его нет.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_stack_get_current(stack := input_stack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L145) · [stack.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L32)


<a id="method-capi_62acb99751c38669"></a>
## `parserutils_stack_pop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stack` | `parserutils_stack *` | stack, из которого нужно извлечь |
| `item` | `void *` | pointer на место для получения выскочившего предмета или NULL |

```c
parserutils_error parserutils_stack_pop ( parserutils_stack * stack , void * item )
```

Вытащить элемент из stack

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_stack_pop(stack := input_stack; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:119](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L119) · [stack.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L30)


<a id="method-capi_8ab6e302a470f631"></a>
## `parserutils_stack_push`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stack` | `parserutils_stack *` | stack, в который нужно вставить |
| `item` | `const void *` | Элемент, который нужно нажать |

```c
parserutils_error parserutils_stack_push ( parserutils_stack * stack , const void * item )
```

Поместите элемент в stack

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_stack_push(stack := input_stack; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L80) · [stack.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L28)


<a id="method-capi_711ead8bf76592cd"></a>
## `parserutils_vector_append`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `parserutils_vector *` | Вектор, к которому нужно добавить |
| `item` | `void *` | Элемент для добавления |

```c
parserutils_error parserutils_vector_append ( parserutils_vector * vector , void * item )
```

Добавить элемент в вектор

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_append(vector := input_vector; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L80) · [vector.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)


<a id="method-capi_184c390952db5836"></a>
## `parserutils_vector_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `parserutils_vector *` | Вектор для очистки |

```c
parserutils_error parserutils_vector_clear ( parserutils_vector * vector )
```

Очистить вектор

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_clear(vector := input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:130](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L130) · [vector.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)


<a id="method-capi_08a182e582fef122"></a>
## `parserutils_vector_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `item_size` | `size_t` | Длина в byte элемента вектора |
| `chunk_size` | `size_t` | Количество векторных слотов в фрагменте |
| `vector` | `parserutils_vector * *` | pointer на местоположение для получения instance вектора |

```c
parserutils_error parserutils_vector_create ( size_t item_size , size_t chunk_size , parserutils_vector * * vector )
```

Создать вектор

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_create(item_size := input_item_size; chunk_size := input_chunk_size; vector := input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L25) · [vector.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)


<a id="method-capi_74e0c63baae83f74"></a>
## `parserutils_vector_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `parserutils_vector *` | Вектор разрушения |

```c
parserutils_error parserutils_vector_destroy ( parserutils_vector * vector )
```

Уничтожить instance вектора

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_destroy(vector := input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L63) · [vector.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)


<a id="method-capi_8c0aae38811a975b"></a>
## `parserutils_vector_get_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `parserutils_vector *` | Вектор для допроса. |
| `length` | `size_t *` | pointer на местоположение для получения информации о длине. |

```c
parserutils_error parserutils_vector_get_length ( parserutils_vector * vector , size_t * length )
```

Получите длину (в элементах) вектора.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_get_length(vector := input_vector; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:168](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L168) · [vector.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)


<a id="method-capi_0682add936719ca5"></a>
## `parserutils_vector_iterate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `const parserutils_vector *` | Вектор для перебора |
| `ctx` | `int32_t *` | pointer на integer, которое iterator будет использовать в качестве context. |

```c
const void * parserutils_vector_iterate ( const parserutils_vector * vector , int32_t * ctx )
```

Перебрать вектор

**Результат:** pointer на текущий элемент или NULL, если его больше нет.

Примечание. Чтобы начать итерацию, значение, указанное `ctx`, должно быть равно нулю.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_iterate(vector := input_vector; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:189](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L189) · [vector.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)


<a id="method-capi_ab370ec5422c0da5"></a>
## `parserutils_vector_peek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `const parserutils_vector *` | Вектор для перебора |
| `ctx` | `int32_t` | integer, которое iterator будет использовать в качестве context. |

```c
const void * parserutils_vector_peek ( const parserutils_vector * vector , int32_t ctx )
```

Просмотр элемента в векторе

**Результат:** pointer на элемент или NULL, если его больше нет.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_peek(vector := input_vector; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:216](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L216) · [vector.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)


<a id="method-capi_185e653fa767d1be"></a>
## `parserutils_vector_remove_last`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `parserutils_vector *` | Вектор, из которого нужно удалить |

```c
parserutils_error parserutils_vector_remove_last ( parserutils_vector * vector )
```

Удалить последний элемент из вектора

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова:**

```lm2
text\unicode\libparserutils\parserutils_vector_remove_last(vector := input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L149) · [vector.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)
