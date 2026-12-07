# netsurf_extra:libparserutils — справка по методам

Закреплённая версия исходников: `0.2.5`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_d21de8e81c08d6f6"></a>
## `parserutils_buffer_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | buffer, к которому нужно добавить |
| `data` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | Данные для добавления |
| `len` | `size_t` | Длина добавляемых данных в byte. |

```c
parserutils_error parserutils_buffer_append ( parserutils_buffer * buffer , const uint8_t * data , size_t len )
```

Добавить данные в buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_append`](../text.lm2#L8998):**

```lm2
text\unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:112](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L112) · [buffer.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)


<a id="method-capi_1e156a884096905a"></a>
## `parserutils_buffer_appendv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | buffer, к которому нужно добавить |
| `count` | `size_t` | Число data blocks, которые требуется добавить. |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
parserutils_error parserutils_buffer_appendv ( parserutils_buffer * buffer , size_t count , ... )
```

**Native result:** `parserutils_error`.

**Форма вызова `parserutils_buffer_appendv`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [buffer.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33) · [buffer.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libparserutils/src/utils/buffer.c#L139) · [buffer.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libparserutils/src/utils/buffer.c#L140)


<a id="method-capi_a69a57eb940bae13"></a>
## `parserutils_buffer_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@@c.parserutils_buffer` | pointer на место для получения buffer memory |

```c
parserutils_error parserutils_buffer_create ( parserutils_buffer * * buffer )
```

Создать buffer memory

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter, PARSERUTILS_NOMEM при нехватке memory.

**Форма вызова [`parserutils_buffer_create`](../text.lm2#L9392):**

```lm2
text\unicode\libparserutils\parserutils_buffer_create(input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:15](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L15) · [buffer.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)


<a id="method-capi_b619cbe29f2671f5"></a>
## `parserutils_buffer_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | buffer для уничтожения |

```c
parserutils_error parserutils_buffer_destroy ( parserutils_buffer * buffer )
```

Уничтожить buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_destroy`](../text.lm2#L9288):**

```lm2
text\unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L49) · [buffer.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)


<a id="method-capi_10d0a5d1797e2861"></a>
## `parserutils_buffer_discard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | buffer, из которого удаляются данные |
| `offset` | `size_t` | offset в buffer начала раздела |
| `len` | `size_t` | Количество byte, которые нужно отбросить |

```c
parserutils_error parserutils_buffer_discard ( parserutils_buffer * buffer , size_t offset , size_t len )
```

Отбросить раздел buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_discard`](../text.lm2#L9032):**

```lm2
text\unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:200](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L200) · [buffer.h:37](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)


<a id="method-capi_cb8a4a9f70641602"></a>
## `parserutils_buffer_grow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | buffer для расширения |

```c
parserutils_error parserutils_buffer_grow ( parserutils_buffer * buffer )
```

Расширить объем пространства, выделенного для buffer memory.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_grow`](../text.lm2#L9295):**

```lm2
text\unicode\libparserutils\parserutils_buffer_grow(input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:229](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L229) · [buffer.h:40](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)


<a id="method-capi_acf24a41f17c67d9"></a>
## `parserutils_buffer_insert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | buffer для вставки |
| `offset` | `size_t` | offset в buffer для вставки. |
| `data` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | Данные для вставки |
| `len` | `size_t` | Длина в byte данных для вставки. |

```c
parserutils_error parserutils_buffer_insert ( parserutils_buffer * buffer , size_t offset , const uint8_t * data , size_t len )
```

Вставка данных в buffer memory

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_insert`](../text.lm2#L9016):**

```lm2
text\unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.c:166](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L166) · [buffer.h:35](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)


<a id="method-capi_93d408d1105e17fa"></a>
## `parserutils_buffer_randomise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@c.parserutils_buffer` | — |

```c
parserutils_error parserutils_buffer_randomise ( parserutils_buffer * buffer )
```

**Native result:** `parserutils_error`.

**Форма вызова [`parserutils_buffer_randomise`](../text.lm2#L9300):**

```lm2
text\unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer.h:42](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04c781057d8334f5"></a>
## `parserutils_charset_codec_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `charset` | `c.lmx_netsurf_extra_libparserutils_readonly_char_cc6d89c7f8` | Целевая кодировка |
| `codec` | `@@c.parserutils_charset_codec` | pointer на место для получения instance кодека |

```c
parserutils_error parserutils_charset_codec_create ( const char * charset , parserutils_charset_codec * * codec )
```

Создайте кодек кодировки

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

**Форма вызова [`parserutils_charset_codec_create`](../text.lm2#L8747):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L28) · [codec.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L91) · [codec.h:92](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L92)


<a id="method-capi_c049d180df59dd7c"></a>
## `parserutils_charset_codec_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@c.parserutils_charset_codec` | Кодек, который нужно использовать |
| `source` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_3e4dbf13c3` | pointer на pointer на исходные данные |
| `sourcelen` | `@size_t` | pointer на длину (в byte) исходных данных |
| `dest` | `@@c.uint8_t` | pointer на pointer на output buffer |
| `destlen` | `@size_t` | pointer на длину (в byte) output buffer |

```c
parserutils_error parserutils_charset_codec_decode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

Декодируйте фрагмент данных в кодировке кодека в UCS-4.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

Вызовите это с исходной длиной 0, чтобы очистить все buffer.

**Форма вызова [`parserutils_charset_codec_decode`](../text.lm2#L9053):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L149) · [codec.h:110](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L110) · [codec.h:111](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L111)


<a id="method-capi_debcb3d5f7419d5a"></a>
## `parserutils_charset_codec_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@c.parserutils_charset_codec` | Кодек для уничтожения |

```c
parserutils_error parserutils_charset_codec_destroy ( parserutils_charset_codec * codec )
```

Уничтожить кодек кодировки

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_codec_destroy`](../text.lm2#L9312):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L80) · [codec.h:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L94) · [codec.h:95](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L95)


<a id="method-capi_7bd8f79ee87a27f5"></a>
## `parserutils_charset_codec_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@c.parserutils_charset_codec` | Кодек, который нужно использовать |
| `source` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_3e4dbf13c3` | pointer на pointer на исходные данные |
| `sourcelen` | `@size_t` | pointer на длину (в byte) исходных данных |
| `dest` | `@@c.uint8_t` | pointer на pointer на output buffer |
| `destlen` | `@size_t` | pointer на длину (в byte) output buffer |

```c
parserutils_error parserutils_charset_codec_encode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

Закодируйте фрагмент данных UCS-4  в кодировку кодека.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

**Форма вызова [`parserutils_charset_codec_encode`](../text.lm2#L9065):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:124](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L124) · [codec.h:104](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L104) · [codec.h:105](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L105)


<a id="method-capi_4ddda6200d64308c"></a>
## `parserutils_charset_codec_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@c.parserutils_charset_codec` | Кодек для сброса |

```c
parserutils_error parserutils_charset_codec_reset ( parserutils_charset_codec * codec )
```

Сбросить кодек кодировки

Очистить состояние кодировки кодека кодировки

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_codec_reset`](../text.lm2#L9319):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L176) · [codec.h:116](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L116) · [codec.h:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L117)


<a id="method-capi_ef302159dd710cef"></a>
## `parserutils_charset_codec_setopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@c.parserutils_charset_codec` | Кодек для настройки |
| `type` | `c.parserutils_charset_codec_opttype` | type опции кодека для настройки |
| `params` | `@c.parserutils_charset_codec_optparams` | parameter, специфичные для опции |

```c
parserutils_error parserutils_charset_codec_setopt ( parserutils_charset_codec * codec , parserutils_charset_codec_opttype type , parserutils_charset_codec_optparams * params )
```

Настройте кодек кодировки

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_codec_setopt`](../text.lm2#L9081):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [codec.c:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L99) · [codec.h:98](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L98) · [codec.h:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L99)


<a id="method-capi_3cad491b1a01facf"></a>
## `parserutils_charset_mibenum_from_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alias` | `c.lmx_netsurf_extra_libparserutils_readonly_char_cc6d89c7f8` | Псевдоним для поиска |
| `len` | `size_t` | Длина string псевдонима |

```c
uint16_t parserutils_charset_mibenum_from_name ( const char * alias , size_t len )
```

Преобразование псевдонима кодировки в значение перечисления MIB.

Получите значение перечисления MIB, присвоенное имени кодировки.

**Результат:** Значение перечисления MIB или 0, если не найдено.

**Форма вызова [`parserutils_charset_mibenum_from_name`](../text.lm2#L8761):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [aliases.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L100) · [mibenum.h:22](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L22) · [mibenum.h:23](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L23)


<a id="method-capi_cdf1f7738e4412c0"></a>
## `parserutils_charset_mibenum_is_unicode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mibenum` | `c.uint16_t` | Перечисление MIB, которое следует учитывать. |

```c
bool parserutils_charset_mibenum_is_unicode ( uint16_t mibenum )
```

Определите, представляет ли значение перечисления MIB вариант Юникода.

Определить, является ли parserutils_charset Unicode

**Результат:** true, если вариант Unicode, и false в противном случае

**Форма вызова [`parserutils_charset_mibenum_is_unicode`](../text.lm2#L8700):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [aliases.c:141](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L141) · [mibenum.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L26) · [mibenum.h:27](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L27)


<a id="method-capi_6840abf2d887854c"></a>
## `parserutils_charset_mibenum_to_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mibenum` | `c.uint16_t` | Значение перечисления MIB |

```c
const char * parserutils_charset_mibenum_to_name ( uint16_t mibenum )
```

Преобразование значения перечисления MIB в псевдоним кодировки.

Получите каноническое имя кодировки из перечисления MIB.

**Результат:** pointer на каноническое имя или NULL, если не найден.

**Форма вызова [`parserutils_charset_mibenum_to_name`](../text.lm2#L8711):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [aliases.c:121](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L121) · [mibenum.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L24) · [mibenum.h:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L25)


<a id="method-capi_93f153b163b8b053"></a>
## `parserutils_charset_utf16_char_byte_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | pointer на начало символа |
| `len` | `@size_t` | pointer на местоположение для получения длины |

```c
parserutils_error parserutils_charset_utf16_char_byte_length ( const uint8_t * s , size_t * len )
```

Вычислить длину (в byte) символа UTF-16 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_char_byte_length`](../text.lm2#L8917):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:126](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L126) · [utf16.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L31)


<a id="method-capi_26c262fad9d07c2d"></a>
## `parserutils_charset_utf16_from_ucs4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ucs4` | `c.uint32_t` | Символ для обработки (0 <= c <= 0x7FFFFFFF) (порядок байтов хоста) |
| `s` | `@c.uint8_t` | pointer на output buffer длиной 4 byte |
| `len` | `@size_t` | pointer на местоположение для получения длины многобайтовой последовательности |

```c
parserutils_error parserutils_charset_utf16_from_ucs4 ( uint32_t ucs4 , uint8_t * s , size_t * len )
```

Преобразование одного символа UCS-4  в последовательность UTF-16 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_from_ucs4`](../text.lm2#L8966):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:62](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L62) · [utf16.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L26)


<a id="method-capi_4dea5386af0e80ae"></a>
## `parserutils_charset_utf16_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string |
| `max` | `size_t` | Максимальная длина |
| `len` | `@size_t` | pointer на местоположение для получения длины string |

```c
parserutils_error parserutils_charset_utf16_length ( const uint8_t * s , size_t max , size_t * len )
```

Вычислить длину (в символах) ограниченной string UTF-16

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_length`](../text.lm2#L8941):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L94) · [utf16.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L29)


<a id="method-capi_160b021ed14ce03c"></a>
## `parserutils_charset_utf16_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string (предполагается допустимой) |
| `len` | `c.uint32_t` | Максимальное offset в string |
| `off` | `c.uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@c.uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf16_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-16 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_next`](../text.lm2#L8873):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L176) · [utf16.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L36)


<a id="method-capi_0452c044155478b6"></a>
## `parserutils_charset_utf16_next_paranoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string (предположительно имеет сомнительную достоверность) |
| `len` | `c.uint32_t` | Максимальное offset в string |
| `off` | `c.uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@c.uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf16_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-16 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_next_paranoid`](../text.lm2#L8883):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:204](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L204) · [utf16.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L39)


<a id="method-capi_d47d8579e47d8dd3"></a>
## `parserutils_charset_utf16_prev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string |
| `off` | `c.uint32_t` | offset в string, с которой она начинается |
| `prevoff` | `@c.uint32_t` | pointer на место для получения offset первого byte предыдущего допустимого символа. |

```c
parserutils_error parserutils_charset_utf16_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

Найти предыдущую легальную string UTF-16 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_prev`](../text.lm2#L8818):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L149) · [utf16.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L34)


<a id="method-capi_f463b7e3aae915c8"></a>
## `parserutils_charset_utf16_to_ucs4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | Последовательность обработки |
| `len` | `size_t` | Длина последовательности в byte |
| `ucs4` | `@c.uint32_t` | pointer на местоположение для получения символа UCS-4  (порядок байтов хоста) |
| `clen` | `@size_t` | pointer на место для получения байтовой длины последовательности UTF-16 |

```c
parserutils_error parserutils_charset_utf16_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

Преобразование последовательности UTF-16  в один символ UCS-4 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_to_ucs4`](../text.lm2#L8845):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf16.c:18](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L18) · [utf16.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L24)


<a id="method-capi_1463e704c4b4154e"></a>
## `parserutils_charset_utf8_char_byte_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | pointer на начало символа |
| `len` | `@size_t` | pointer на местоположение для получения длины |

```c
parserutils_error parserutils_charset_utf8_char_byte_length ( const uint8_t * s , size_t * len )
```

Вычислить длину (в byte) символа UTF-8 .

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_char_byte_length`](../text.lm2#L8925):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L100) · [utf8.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L31)


<a id="method-capi_adc30cec288227d4"></a>
## `parserutils_charset_utf8_from_ucs4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ucs4` | `c.uint32_t` | Символ для обработки (0 <= c <= 0x7FFFFFFF) (порядок байтов хоста) |
| `s` | `@@c.uint8_t` | pointer на pointer на output buffer, обновляемый при выходе |
| `len` | `@size_t` | pointer на длину output buffer в byte, обновляемый при выходе |

```c
parserutils_error parserutils_charset_utf8_from_ucs4 ( uint32_t ucs4 , uint8_t * * s , size_t * len )
```

Преобразование одного символа UCS-4  в многобайтовую последовательность UTF-8 .

Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_from_ucs4`](../text.lm2#L8982):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L61) · [utf8.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L26)


<a id="method-capi_2dff577fc7fcdab5"></a>
## `parserutils_charset_utf8_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string |
| `max` | `size_t` | Максимальная длина |
| `len` | `@size_t` | pointer на местоположение для получения длины string |

```c
parserutils_error parserutils_charset_utf8_length ( const uint8_t * s , size_t max , size_t * len )
```

Вычислить длину (в символах) ограниченной string UTF-8

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_length`](../text.lm2#L8950):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:82](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L82) · [utf8.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L29)


<a id="method-capi_2ae203aaf4047d5e"></a>
## `parserutils_charset_utf8_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string (предполагается допустимой) |
| `len` | `c.uint32_t` | Максимальное offset в string |
| `off` | `c.uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@c.uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf8_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-8 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_next`](../text.lm2#L8893):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:136](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L136) · [utf8.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L36)


<a id="method-capi_8dd06372deeb00e9"></a>
## `parserutils_charset_utf8_next_paranoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string (предположительно имеет сомнительную достоверность) |
| `len` | `c.uint32_t` | Максимальное offset в string |
| `off` | `c.uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@c.uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

```c
parserutils_error parserutils_charset_utf8_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

Найти следующую легальную string UTF-8 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_next_paranoid`](../text.lm2#L8903):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:156](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L156) · [utf8.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L39)


<a id="method-capi_a13930b2a05273c6"></a>
## `parserutils_charset_utf8_prev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | string |
| `off` | `c.uint32_t` | offset в string, с которой она начинается |
| `prevoff` | `@c.uint32_t` | pointer на место для получения offset первого byte предыдущего допустимого символа. |

```c
parserutils_error parserutils_charset_utf8_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

Найти предыдущую легальную string UTF-8 char in.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_prev`](../text.lm2#L8827):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L117) · [utf8.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L34)


<a id="method-capi_cd9cb5717e85bcd9"></a>
## `parserutils_charset_utf8_to_ucs4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | Последовательность обработки |
| `len` | `size_t` | Длина последовательности |
| `ucs4` | `@c.uint32_t` | pointer на местоположение для получения символа UCS-4  (порядок байтов хоста) |
| `clen` | `@size_t` | pointer на место для получения байтовой длины последовательности UTF-8 |

```c
parserutils_error parserutils_charset_utf8_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

Преобразование многобайтовой последовательности UTF-8  в один символ UCS-4 .

Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_to_ucs4`](../text.lm2#L8855):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utf8.c:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L39) · [utf8.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L24)


<a id="method-capi_99e3cf4a3252993f"></a>
## `parserutils_error_from_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_netsurf_extra_libparserutils_readonly_char_cc6d89c7f8` | string, содержащая имя ошибки |
| `len` | `size_t` | Длина string (byte) |

```c
parserutils_error parserutils_error_from_string ( const char * str , size_t len )
```

Преобразование string в значение ошибки parserutils

Преобразование строкового представления имени ошибки в error code parserutils.

**Результат:** error code или PARSERUTILS_OK, если неизвестен.

**Форма вызова [`parserutils_error_from_string`](../text.lm2#L8774):**

```lm2
text\unicode\libparserutils\parserutils_error_from_string(input_str input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [errors.c:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L52) · [errors.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L32) · [errors.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L33)


<a id="method-capi_63e55d793af8587b"></a>
## `parserutils_error_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `c.parserutils_error` | error code для преобразования |

```c
const char * parserutils_error_to_string ( parserutils_error error )
```

Преобразование значения ошибки parserutils в string

Преобразование error code parserutils в string

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова [`parserutils_error_to_string`](../text.lm2#L8688):**

```lm2
text\unicode\libparserutils\parserutils_error_to_string(input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [errors.c:12](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L12) · [errors.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L30) · [errors.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L31)


<a id="method-capi_2c34957c0bb6eecd"></a>
## `parserutils_inputstream_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | stream, позицию которого продвигать |
| `bytes` | `size_t` | Количество byte для продвижения |

```c
static inline void parserutils_inputstream_advance ( parserutils_inputstream * stream , size_t bytes )
```

Переместить текущую позицию stream

**Native result:** `void`.

**Форма вызова [`parserutils_inputstream_advance`](../text.lm2#L9150):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.h:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L145) · [inputstream.h:151](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)


<a id="method-capi_7942889af8a252d3"></a>
## `parserutils_inputstream_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | input stream для добавления данных |
| `data` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | Данные для добавления (в кодировке документа) или NULL для flag EOF. |
| `len` | `size_t` | Длина данных в byte |

```c
parserutils_error parserutils_inputstream_append ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

Добавить данные во input stream

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_inputstream_append`](../text.lm2#L9097):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:161](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L161) · [inputstream.h:56](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L56) · [inputstream.h:57](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L57)


<a id="method-capi_b0ea4f7728cf491e"></a>
## `parserutils_inputstream_change_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | input stream для изменения |
| `enc` | `c.lmx_netsurf_extra_libparserutils_readonly_char_cc6d89c7f8` | Имя кодировки |
| `source` | `c.uint32_t` | Идентификатор источника кодировки |

```c
parserutils_error parserutils_inputstream_change_charset ( parserutils_inputstream * stream , const char * enc , uint32_t source )
```

Изменить кодировку документа

Измените исходную кодировку input stream

**Результат:** PARSERUTILS_OK в случае успеха, PARSERUTILS_BADPARM в случае неверных parameter, PARSERUTILS_INVALID, если вызывается после чтения данных из stream, PARSERUTILS_BADENCODING, если кодировка не поддерживается, PARSERUTILS_NOMEM в случае исчерпания memory.

**Форма вызова [`parserutils_inputstream_change_charset`](../text.lm2#L9124):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:309](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L309) · [inputstream.h:174](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L174) · [inputstream.h:175](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L175)


<a id="method-capi_4df13508fa7c1813"></a>
## `parserutils_inputstream_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `c.lmx_netsurf_extra_libparserutils_readonly_char_cc6d89c7f8` | Кодировка документа или NULL для автоматического определения |
| `encsrc` | `c.uint32_t` | Значение источника кодирования, если указано, или 0. |
| `csdetect` | `c.parserutils_charset_detect_func` | function определения кодировки или NULL |
| `stream` | `@@c.parserutils_inputstream` | pointer на место для получения instance stream |

```c
parserutils_error parserutils_inputstream_create ( const char * enc , uint32_t encsrc , parserutils_charset_detect_func csdetect , parserutils_inputstream * * stream )
```

Создать input stream

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

Значение 0 определяется как источник кодирования с самым низким приоритетом (т. е. резервная кодировка по умолчанию). Помимо этого, никакая дальнейшая интерпретация источника кодирования не производится.

**Форма вызова [`parserutils_inputstream_create`](../text.lm2#L8732):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:43](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L43) · [inputstream.h:48](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L48) · [inputstream.h:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L49)


<a id="method-capi_9cf443765e870cef"></a>
## `parserutils_inputstream_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | input stream для уничтожения |

```c
parserutils_error parserutils_inputstream_destroy ( parserutils_inputstream * stream )
```

Уничтожить input stream

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_inputstream_destroy`](../text.lm2#L9331):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:138](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L138) · [inputstream.h:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L52) · [inputstream.h:53](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L53)


<a id="method-capi_935aadb691a208c5"></a>
## `parserutils_inputstream_insert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | input stream для вставки в |
| `data` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_8cf3aafe3c` | Данные для вставки (UTF-8 encoded) |
| `len` | `size_t` | Длина данных в byte |

```c
parserutils_error parserutils_inputstream_insert ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

Вставить данные в stream в текущем местоположении

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_inputstream_insert`](../text.lm2#L9106):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:187](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L187) · [inputstream.h:60](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L60) · [inputstream.h:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L61)


<a id="method-capi_4a25dca357aa3913"></a>
## `parserutils_inputstream_peek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | Стрим для просмотра |
| `offset` | `size_t` | Байтовое offset начала символа |
| `ptr` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_3e4dbf13c3` | pointer на местоположение для получения pointer на символьные данные |
| `length` | `@size_t` | pointer на место для получения длины символа (в byte) |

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

**Форма вызова [`parserutils_inputstream_peek`](../text.lm2#L9173):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.h:70](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L70) · [inputstream.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)


<a id="method-capi_b79a2aa160f8aa4c"></a>
## `parserutils_inputstream_peek_slow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | Стрим для просмотра |
| `offset` | `size_t` | Байтовое offset начала символа |
| `ptr` | `c.lmx_netsurf_extra_libparserutils_readonly_uint8_t_3e4dbf13c3` | pointer на местоположение для получения pointer на символьные данные |
| `length` | `@size_t` | pointer на место для получения длины символа (в byte) |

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

**Форма вызова [`parserutils_inputstream_peek_slow`](../text.lm2#L9188):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:211](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L211) · [inputstream.h:65](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L65) · [inputstream.h:66](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L66)


<a id="method-capi_b4999d551a756095"></a>
## `parserutils_inputstream_read_charset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@c.parserutils_inputstream` | input stream для запроса |
| `source` | `@c.uint32_t` | pointer на местоположение для получения идентификатора источника кодировки |

```c
const char * parserutils_inputstream_read_charset ( parserutils_inputstream * stream , uint32_t * source )
```

Прочитать кодировку документа

Прочитайте исходную кодировку input stream.

**Результат:** pointer на имя кодировки (постоянный; не освобождать)

**Форма вызова [`parserutils_inputstream_read_charset`](../text.lm2#L9138):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inputstream.c:285](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L285) · [inputstream.h:171](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L171) · [inputstream.h:172](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L172)


<a id="method-capi_9ff3080f9aa1aa5d"></a>
## `parserutils_stack_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item_size` | `size_t` | Длина в byte элемента в stack |
| `chunk_size` | `size_t` | Количество слотов stack в чанке |
| `stack` | `@@c.parserutils_stack` | pointer на место для получения instance stack |

```c
parserutils_error parserutils_stack_create ( size_t item_size , size_t chunk_size , parserutils_stack * * stack )
```

Создать stack

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter PARSERUTILS_NOMEM при нехватке memory

**Форма вызова [`parserutils_stack_create`](../text.lm2#L9260):**

```lm2
text\unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L25) · [stack.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L24)


<a id="method-capi_ef8677069caf987b"></a>
## `parserutils_stack_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@c.parserutils_stack` | stack, который нужно уничтожить |

```c
parserutils_error parserutils_stack_destroy ( parserutils_stack * stack )
```

Уничтожить instance stack

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_stack_destroy`](../text.lm2#L9343):**

```lm2
text\unicode\libparserutils\parserutils_stack_destroy(input_stack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L63) · [stack.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L26)


<a id="method-capi_911edf4d67cb15ec"></a>
## `parserutils_stack_get_current`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@c.parserutils_stack` | stack для проверки |

```c
void * parserutils_stack_get_current ( parserutils_stack * stack )
```

Получить pointer на текущий элемент в stack

**Результат:** pointer на элемент в stack или NULL, если его нет.

**Форма вызова [`parserutils_stack_get_current`](../text.lm2#L9354):**

```lm2
text\unicode\libparserutils\parserutils_stack_get_current(input_stack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L145) · [stack.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L32)


<a id="method-capi_62acb99751c38669"></a>
## `parserutils_stack_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@c.parserutils_stack` | stack, из которого нужно извлечь |
| `item` | `@` | pointer на место для получения выскочившего предмета или NULL |

```c
parserutils_error parserutils_stack_pop ( parserutils_stack * stack , void * item )
```

Вытащить элемент из stack

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_stack_pop`](../text.lm2#L9216):**

```lm2
text\unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:119](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L119) · [stack.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L30)


<a id="method-capi_8ab6e302a470f631"></a>
## `parserutils_stack_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@c.parserutils_stack` | stack, в который нужно вставить |
| `item` | `c.lmx_netsurf_extra_libparserutils_readonly_void_6c6be85fbc` | Элемент, который нужно нажать |

```c
parserutils_error parserutils_stack_push ( parserutils_stack * stack , const void * item )
```

Поместите элемент в stack

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_stack_push`](../text.lm2#L9202):**

```lm2
text\unicode\libparserutils\parserutils_stack_push(input_stack input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stack.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L80) · [stack.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L28)


<a id="method-capi_711ead8bf76592cd"></a>
## `parserutils_vector_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@c.parserutils_vector` | Вектор, к которому нужно добавить |
| `item` | `@` | Элемент для добавления |

```c
parserutils_error parserutils_vector_append ( parserutils_vector * vector , void * item )
```

Добавить элемент в вектор

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_append`](../text.lm2#L9230):**

```lm2
text\unicode\libparserutils\parserutils_vector_append(input_vector input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L80) · [vector.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)


<a id="method-capi_184c390952db5836"></a>
## `parserutils_vector_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@c.parserutils_vector` | Вектор для очистки |

```c
parserutils_error parserutils_vector_clear ( parserutils_vector * vector )
```

Очистить вектор

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_clear`](../text.lm2#L9366):**

```lm2
text\unicode\libparserutils\parserutils_vector_clear(input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:130](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L130) · [vector.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)


<a id="method-capi_08a182e582fef122"></a>
## `parserutils_vector_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item_size` | `size_t` | Длина в byte элемента вектора |
| `chunk_size` | `size_t` | Количество векторных слотов в фрагменте |
| `vector` | `@@c.parserutils_vector` | pointer на местоположение для получения instance вектора |

```c
parserutils_error parserutils_vector_create ( size_t item_size , size_t chunk_size , parserutils_vector * * vector )
```

Создать вектор

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory

**Форма вызова [`parserutils_vector_create`](../text.lm2#L9276):**

```lm2
text\unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L25) · [vector.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)


<a id="method-capi_74e0c63baae83f74"></a>
## `parserutils_vector_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@c.parserutils_vector` | Вектор разрушения |

```c
parserutils_error parserutils_vector_destroy ( parserutils_vector * vector )
```

Уничтожить instance вектора

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_destroy`](../text.lm2#L9373):**

```lm2
text\unicode\libparserutils\parserutils_vector_destroy(input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L63) · [vector.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)


<a id="method-capi_8c0aae38811a975b"></a>
## `parserutils_vector_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@c.parserutils_vector` | Вектор для допроса. |
| `length` | `@size_t` | pointer на местоположение для получения информации о длине. |

```c
parserutils_error parserutils_vector_get_length ( parserutils_vector * vector , size_t * length )
```

Получите длину (в элементах) вектора.

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_get_length`](../text.lm2#L9244):**

```lm2
text\unicode\libparserutils\parserutils_vector_get_length(input_vector input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:168](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L168) · [vector.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)


<a id="method-capi_0682add936719ca5"></a>
## `parserutils_vector_iterate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `c.lmx_netsurf_extra_libparserutils_readonly_parserutils_vector_e8f6544983` | Вектор для перебора |
| `ctx` | `@c.int32_t` | pointer на integer, которое iterator будет использовать в качестве context. |

```c
const void * parserutils_vector_iterate ( const parserutils_vector * vector , int32_t * ctx )
```

Перебрать вектор

**Результат:** pointer на текущий элемент или NULL, если его больше нет.

Примечание. Чтобы начать итерацию, значение, указанное `ctx`, должно быть равно нулю.

**Форма вызова [`parserutils_vector_iterate`](../text.lm2#L8802):**

```lm2
text\unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:189](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L189) · [vector.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)


<a id="method-capi_ab370ec5422c0da5"></a>
## `parserutils_vector_peek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `c.lmx_netsurf_extra_libparserutils_readonly_parserutils_vector_e8f6544983` | Вектор для перебора |
| `ctx` | `c.int32_t` | integer, которое iterator будет использовать в качестве context. |

```c
const void * parserutils_vector_peek ( const parserutils_vector * vector , int32_t ctx )
```

Просмотр элемента в векторе

**Результат:** pointer на элемент или NULL, если его больше нет.

**Форма вызова [`parserutils_vector_peek`](../text.lm2#L8788):**

```lm2
text\unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:216](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L216) · [vector.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)


<a id="method-capi_185e653fa767d1be"></a>
## `parserutils_vector_remove_last`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@c.parserutils_vector` | Вектор, из которого нужно удалить |

```c
parserutils_error parserutils_vector_remove_last ( parserutils_vector * vector )
```

Удалить последний элемент из вектора

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_remove_last`](../text.lm2#L9380):**

```lm2
text\unicode\libparserutils\parserutils_vector_remove_last(input_vector)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [vector.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L149) · [vector.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)
