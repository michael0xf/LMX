# media:minimp3 — справка по методам

Закреплённая версия исходников: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`. Лицензия: CC0-1.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_78e4e0e0ed659329"></a>
## `mp3dec_decode_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_t *` | состояние декодера, инициализируемое с помощью mp3dec_init |
| `mp3` | `const uint8_t *` | buffer сжатых данных MPEG |
| `mp3_bytes` | `int` | количество byte, доступных в mp3 |
| `pcm` | `mp3d_sample_t *` | output buffer для образцов PCM или NULL для проверки только заголовка |
| `info` | `mp3dec_frame_info_t *` | получает метаданные frame; info->frame_bytes всегда установлено на количество использованных (или пропускаемых) byte, даже если возвращается 0. |

```c
int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )
```

Декодирует один frame MPEG, сначала находя следующий frame и пропуская любой начальный мусор или тег ID3v2.

**Результат:** количество выборок PCM на канал или 0 при ошибке/EOF

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_decode_frame(dec := input_dec; mp3 := input_mp3; mp3_bytes := input_mp3_bytes; pcm := input_pcm; info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)


<a id="method-capi_b313b25441d4e1f5"></a>
## `mp3dec_detect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const char *` | Параметр исходного C-объявления. |

```c
int mp3dec_detect ( const char * file_name )
```

stdio-версии обнаружения файлов, загрузки, итерации и потоковой передачи

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_detect(file_name := input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)


<a id="method-capi_7e39e65659d399ff"></a>
## `mp3dec_detect_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |

```c
int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )
```

определить format mp3/mpa

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_detect_buf(buf := input_buf; buf_size := input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)


<a id="method-capi_b5821f136a1da6ac"></a>
## `mp3dec_detect_cb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `io` | `mp3dec_io_t *` | Параметр исходного C-объявления. |
| `buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |

```c
int mp3dec_detect_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_detect_cb(io := input_io; buf := input_buf; buf_size := input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4dc354e12a705be6"></a>
## `mp3dec_detect_w`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const wchar_t *` | Параметр исходного C-объявления. |

```c
int mp3dec_detect_w ( const wchar_t * file_name )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_detect_w(file_name := input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e09c6536df236407"></a>
## `mp3dec_ex_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |

```c
void mp3dec_ex_close ( mp3dec_ex_t * dec )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_close(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52d2135103a491db"></a>
## `mp3dec_ex_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `file_name` | `const char *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_open(dec := input_dec; file_name := input_file_name; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbb82ed76de042e8"></a>
## `mp3dec_ex_open_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `buf` | `const uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )
```

потоковый декодер с возможностью поиска

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_open_buf(dec := input_dec; buf := input_buf; buf_size := input_buf_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)


<a id="method-capi_56c1d346c362e5a7"></a>
## `mp3dec_ex_open_cb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `io` | `mp3dec_io_t *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int mp3dec_ex_open_cb ( mp3dec_ex_t * dec , mp3dec_io_t * io , int flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_open_cb(dec := input_dec; io := input_io; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bc6cfce8e6365db"></a>
## `mp3dec_ex_open_w`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `file_name` | `const wchar_t *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_open_w(dec := input_dec; file_name := input_file_name; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d90207d202d0351e"></a>
## `mp3dec_ex_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `buf` | `mp3d_sample_t *` | Параметр исходного C-объявления. |
| `samples` | `size_t` | Параметр исходного C-объявления. |

```c
size_t mp3dec_ex_read ( mp3dec_ex_t * dec , mp3d_sample_t * buf , size_t samples )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_read(dec := input_dec; buf := input_buf; samples := input_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b27b07194f0c01b3"></a>
## `mp3dec_ex_read_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `buf` | `mp3d_sample_t * *` | Параметр исходного C-объявления. |
| `frame_info` | `mp3dec_frame_info_t *` | Параметр исходного C-объявления. |
| `max_samples` | `size_t` | Параметр исходного C-объявления. |

```c
size_t mp3dec_ex_read_frame ( mp3dec_ex_t * dec , mp3d_sample_t * * buf , mp3dec_frame_info_t * frame_info , size_t max_samples )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_read_frame(dec := input_dec; buf := input_buf; frame_info := input_frame_info; max_samples := input_max_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_006e1e36ac88decf"></a>
## `mp3dec_ex_seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Параметр исходного C-объявления. |
| `position` | `uint64_t` | Параметр исходного C-объявления. |

```c
int mp3dec_ex_seek ( mp3dec_ex_t * dec , uint64_t position )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_ex_seek(dec := input_dec; position := input_position)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_688dd86b048a6b71"></a>
## `mp3dec_f32_to_s16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `const float *` | Параметр исходного C-объявления. |
| `out` | `int16_t *` | Параметр исходного C-объявления. |
| `num_samples` | `int` | Параметр исходного C-объявления. |

```c
void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_f32_to_s16(in := input_in; out := input_out; num_samples := input_num_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_826d8c880af3e96c"></a>
## `mp3dec_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_t *` | Параметр исходного C-объявления. |

```c
void mp3dec_init ( mp3dec_t * dec )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_init(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48960870eab676e3"></a>
## `mp3dec_iterate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const char *` | Параметр исходного C-объявления. |
| `callback` | `MP3D_ITERATE_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_iterate(file_name := input_file_name; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c23372f0261e08c"></a>
## `mp3dec_iterate_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |
| `callback` | `MP3D_ITERATE_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

перебирать frame

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_iterate_buf(buf := input_buf; buf_size := input_buf_size; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)


<a id="method-capi_e2a7abe504114a0c"></a>
## `mp3dec_iterate_cb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `io` | `mp3dec_io_t *` | Параметр исходного C-объявления. |
| `buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |
| `callback` | `MP3D_ITERATE_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_iterate_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_iterate_cb(io := input_io; buf := input_buf; buf_size := input_buf_size; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49daa7512a1cc6a1"></a>
## `mp3dec_iterate_w`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file_name` | `const wchar_t *` | Параметр исходного C-объявления. |
| `callback` | `MP3D_ITERATE_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_iterate_w(file_name := input_file_name; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_412788c6a4131acd"></a>
## `mp3dec_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_t *` | Параметр исходного C-объявления. |
| `file_name` | `const char *` | Параметр исходного C-объявления. |
| `info` | `mp3dec_file_info_t *` | Параметр исходного C-объявления. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_load(dec := input_dec; file_name := input_file_name; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1c3fc89c8031670"></a>
## `mp3dec_load_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_t *` | Параметр исходного C-объявления. |
| `buf` | `const uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |
| `info` | `mp3dec_file_info_t *` | Параметр исходного C-объявления. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

декодировать весь буферный блок

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_load_buf(dec := input_dec; buf := input_buf; buf_size := input_buf_size; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)


<a id="method-capi_b387f78a758f511f"></a>
## `mp3dec_load_cb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_t *` | Параметр исходного C-объявления. |
| `io` | `mp3dec_io_t *` | Параметр исходного C-объявления. |
| `buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `buf_size` | `size_t` | Параметр исходного C-объявления. |
| `info` | `mp3dec_file_info_t *` | Параметр исходного C-объявления. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_load_cb ( mp3dec_t * dec , mp3dec_io_t * io , uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_load_cb(dec := input_dec; io := input_io; buf := input_buf; buf_size := input_buf_size; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09ef368158620a73"></a>
## `mp3dec_load_w`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mp3dec_t *` | Параметр исходного C-объявления. |
| `file_name` | `const wchar_t *` | Параметр исходного C-объявления. |
| `info` | `mp3dec_file_info_t *` | Параметр исходного C-объявления. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\minimp3\mp3dec_load_w(dec := input_dec; file_name := input_file_name; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
