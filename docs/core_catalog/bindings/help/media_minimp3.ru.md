# media:minimp3 — справка по методам

Закреплённая версия исходников: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`. Лицензия: CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_78e4e0e0ed659329"></a>
## `mp3dec_decode_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_t` | состояние декодера, инициализируемое с помощью mp3dec_init |
| `mp3` | `c.lmx_media_minimp3_readonly_uint8_t_1a2725103c` | buffer сжатых данных MPEG |
| `mp3_bytes` | `int` | количество byte, доступных в mp3 |
| `pcm` | `@c.mp3d_sample_t` | output buffer для образцов PCM или NULL для проверки только заголовка |
| `info` | `@c.mp3dec_frame_info_t` | получает метаданные frame; info->frame_bytes всегда установлено на количество использованных (или пропускаемых) byte, даже если возвращается 0. |

```c
int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )
```

Декодирует один frame MPEG, сначала находя следующий frame и пропуская любой начальный мусор или тег ID3v2.

**Результат:** количество выборок PCM на канал или 0 при ошибке/EOF

**Форма вызова [`mp3dec_decode_frame`](../audio.lm2#L50149):**

```lm2
audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)


<a id="method-capi_b313b25441d4e1f5"></a>
## `mp3dec_detect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `c.lmx_media_minimp3_readonly_char_b18aa9be8f` | — |

```c
int mp3dec_detect ( const char * file_name )
```

stdio-версии обнаружения файлов, загрузки, итерации и потоковой передачи

**Native result:** `int`.

**Форма вызова [`mp3dec_detect`](../audio.lm2#L49875):**

```lm2
audio\minimp3\mp3dec_detect(input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)


<a id="method-capi_7e39e65659d399ff"></a>
## `mp3dec_detect_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `c.lmx_media_minimp3_readonly_uint8_t_1a2725103c` | — |
| `buf_size` | `size_t` | — |

```c
int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )
```

определить format mp3/mpa

**Native result:** `int`.

**Форма вызова [`mp3dec_detect_buf`](../audio.lm2#L49925):**

```lm2
audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)


<a id="method-capi_b5821f136a1da6ac"></a>
## `mp3dec_detect_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `io` | `@c.mp3dec_io_t` | — |
| `buf` | `@c.uint8_t` | — |
| `buf_size` | `size_t` | — |

```c
int mp3dec_detect_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_detect_cb`](../audio.lm2#L50071):**

```lm2
audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4dc354e12a705be6"></a>
## `mp3dec_detect_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `c.lmx_media_minimp3_readonly_wchar_t_c7e5f7c12a` | — |

```c
int mp3dec_detect_w ( const wchar_t * file_name )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_detect_w`](../audio.lm2#L49885):**

```lm2
audio\minimp3\mp3dec_detect_w(input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e09c6536df236407"></a>
## `mp3dec_ex_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |

```c
void mp3dec_ex_close ( mp3dec_ex_t * dec )
```

**Native result:** `void`.

**Форма вызова [`mp3dec_ex_close`](../audio.lm2#L50198):**

```lm2
audio\minimp3\mp3dec_ex_close(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52d2135103a491db"></a>
## `mp3dec_ex_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `file_name` | `c.lmx_media_minimp3_readonly_char_b18aa9be8f` | — |
| `flags` | `int` | — |

```c
int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_ex_open`](../audio.lm2#L49970):**

```lm2
audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbb82ed76de042e8"></a>
## `mp3dec_ex_open_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `buf` | `c.lmx_media_minimp3_readonly_uint8_t_1a2725103c` | — |
| `buf_size` | `size_t` | — |
| `flags` | `int` | — |

```c
int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )
```

потоковый декодер с возможностью поиска

**Native result:** `int`.

**Форма вызова [`mp3dec_ex_open_buf`](../audio.lm2#L49987):**

```lm2
audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)


<a id="method-capi_56c1d346c362e5a7"></a>
## `mp3dec_ex_open_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `io` | `@c.mp3dec_io_t` | — |
| `flags` | `int` | — |

```c
int mp3dec_ex_open_cb ( mp3dec_ex_t * dec , mp3dec_io_t * io , int flags )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_ex_open_cb`](../audio.lm2#L50041):**

```lm2
audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bc6cfce8e6365db"></a>
## `mp3dec_ex_open_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `file_name` | `c.lmx_media_minimp3_readonly_wchar_t_c7e5f7c12a` | — |
| `flags` | `int` | — |

```c
int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_ex_open_w`](../audio.lm2#L50001):**

```lm2
audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d90207d202d0351e"></a>
## `mp3dec_ex_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `buf` | `@c.mp3d_sample_t` | — |
| `samples` | `size_t` | — |

```c
size_t mp3dec_ex_read ( mp3dec_ex_t * dec , mp3d_sample_t * buf , size_t samples )
```

**Native result:** `size_t`.

**Форма вызова [`mp3dec_ex_read`](../audio.lm2#L50027):**

```lm2
audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b27b07194f0c01b3"></a>
## `mp3dec_ex_read_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `buf` | `@@c.mp3d_sample_t` | — |
| `frame_info` | `@c.mp3dec_frame_info_t` | — |
| `max_samples` | `size_t` | — |

```c
size_t mp3dec_ex_read_frame ( mp3dec_ex_t * dec , mp3d_sample_t * * buf , mp3dec_frame_info_t * frame_info , size_t max_samples )
```

**Native result:** `size_t`.

**Форма вызова [`mp3dec_ex_read_frame`](../audio.lm2#L50057):**

```lm2
audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_006e1e36ac88decf"></a>
## `mp3dec_ex_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_ex_t` | — |
| `position` | `c.uint64_t` | — |

```c
int mp3dec_ex_seek ( mp3dec_ex_t * dec , uint64_t position )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_ex_seek`](../audio.lm2#L50013):**

```lm2
audio\minimp3\mp3dec_ex_seek(input_dec input_position)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_688dd86b048a6b71"></a>
## `mp3dec_f32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `c.lmx_media_minimp3_readonly_float_437e0ff7a9` | — |
| `out` | `@c.int16_t` | — |
| `num_samples` | `int` | — |

```c
void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )
```

**Native result:** `void`.

**Форма вызова [`mp3dec_f32_to_s16`](../audio.lm2#L49912):**

```lm2
audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_826d8c880af3e96c"></a>
## `mp3dec_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_t` | — |

```c
void mp3dec_init ( mp3dec_t * dec )
```

**Native result:** `void`.

**Форма вызова [`mp3dec_init`](../audio.lm2#L50207):**

```lm2
audio\minimp3\mp3dec_init(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48960870eab676e3"></a>
## `mp3dec_iterate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `c.lmx_media_minimp3_readonly_char_b18aa9be8f` | — |
| `callback` | `c.MP3D_ITERATE_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_iterate`](../audio.lm2#L49899):**

```lm2
audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c23372f0261e08c"></a>
## `mp3dec_iterate_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `c.lmx_media_minimp3_readonly_uint8_t_1a2725103c` | — |
| `buf_size` | `size_t` | — |
| `callback` | `c.MP3D_ITERATE_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

перебирать frame

**Native result:** `int`.

**Форма вызова [`mp3dec_iterate_buf`](../audio.lm2#L49942):**

```lm2
audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)


<a id="method-capi_e2a7abe504114a0c"></a>
## `mp3dec_iterate_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `io` | `@c.mp3dec_io_t` | — |
| `buf` | `@c.uint8_t` | — |
| `buf_size` | `size_t` | — |
| `callback` | `c.MP3D_ITERATE_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_iterate_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_iterate_cb`](../audio.lm2#L50089):**

```lm2
audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49daa7512a1cc6a1"></a>
## `mp3dec_iterate_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `c.lmx_media_minimp3_readonly_wchar_t_c7e5f7c12a` | — |
| `callback` | `c.MP3D_ITERATE_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_iterate_w`](../audio.lm2#L49956):**

```lm2
audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_412788c6a4131acd"></a>
## `mp3dec_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_t` | — |
| `file_name` | `c.lmx_media_minimp3_readonly_char_b18aa9be8f` | — |
| `info` | `@c.mp3dec_file_info_t` | — |
| `progress_cb` | `c.MP3D_PROGRESS_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_load`](../audio.lm2#L50107):**

```lm2
audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1c3fc89c8031670"></a>
## `mp3dec_load_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_t` | — |
| `buf` | `c.lmx_media_minimp3_readonly_uint8_t_1a2725103c` | — |
| `buf_size` | `size_t` | — |
| `info` | `@c.mp3dec_file_info_t` | — |
| `progress_cb` | `c.MP3D_PROGRESS_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

декодировать весь буферный блок

**Native result:** `int`.

**Форма вызова [`mp3dec_load_buf`](../audio.lm2#L50128):**

```lm2
audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)


<a id="method-capi_b387f78a758f511f"></a>
## `mp3dec_load_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_t` | — |
| `io` | `@c.mp3dec_io_t` | — |
| `buf` | `@c.uint8_t` | — |
| `buf_size` | `size_t` | — |
| `info` | `@c.mp3dec_file_info_t` | — |
| `progress_cb` | `c.MP3D_PROGRESS_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_load_cb ( mp3dec_t * dec , mp3dec_io_t * io , uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_load_cb`](../audio.lm2#L50189):**

```lm2
audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09ef368158620a73"></a>
## `mp3dec_load_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@c.mp3dec_t` | — |
| `file_name` | `c.lmx_media_minimp3_readonly_wchar_t_c7e5f7c12a` | — |
| `info` | `@c.mp3dec_file_info_t` | — |
| `progress_cb` | `c.MP3D_PROGRESS_CB` | — |
| `user_data` | `@` | — |

```c
int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Форма вызова [`mp3dec_load_w`](../audio.lm2#L50167):**

```lm2
audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
