# media:dr_wav — справка по методам

Закреплённая версия исходников: `0.14.7`. Лицензия: Unlicense OR MIT-0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_50ba181697b2e286"></a>
## `drwav_alaw_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_alaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок по закону A в выборки с плавающей запятой IEEE 32-bit.

**Native result:** `void`.

**Форма вызова [`drwav_alaw_to_f32`](../audio.lm2#L3592):**

```lm2
audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1193) · [dr_wav.h:1194](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)


<a id="method-capi_ab16f5d45c205097"></a>
## `drwav_alaw_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_alaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок A-law в подписанные 16-битные выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_alaw_to_s16`](../audio.lm2#L3303):**

```lm2
audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1158](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1158) · [dr_wav.h:1159](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)


<a id="method-capi_f88f3b8907790d75"></a>
## `drwav_alaw_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_alaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок A-law в подписанные 32-битные выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_alaw_to_s32`](../audio.lm2#L3384):**

```lm2
audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1228](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1228) · [dr_wav.h:1229](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)


<a id="method-capi_a879fc2356f232b2"></a>
## `drwav_bytes_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API float drwav_bytes_to_f32 ( const drwav_uint8 * data )
```

**Native result:** `float`.

**Форма вызова [`drwav_bytes_to_f32`](../audio.lm2#L2411):**

```lm2
audio\dr_wav\drwav_bytes_to_f32(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1337](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_019ad58396e9b129"></a>
## `drwav_bytes_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API drwav_int16 drwav_bytes_to_s16 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int16`.

**Форма вызова [`drwav_bytes_to_s16`](../audio.lm2#L2356):**

```lm2
audio\dr_wav\drwav_bytes_to_s16(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1332](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3ac8e0380cf3b81"></a>
## `drwav_bytes_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API drwav_int32 drwav_bytes_to_s32 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int32`.

**Форма вызова [`drwav_bytes_to_s32`](../audio.lm2#L2365):**

```lm2
audio\dr_wav\drwav_bytes_to_s32(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1334](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_282be5d5b487e620"></a>
## `drwav_bytes_to_s64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API drwav_int64 drwav_bytes_to_s64 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int64`.

**Форма вызова [`drwav_bytes_to_s64`](../audio.lm2#L2374):**

```lm2
audio\dr_wav\drwav_bytes_to_s64(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1336](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a94760335a88863"></a>
## `drwav_bytes_to_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API drwav_uint16 drwav_bytes_to_u16 ( const drwav_uint8 * data )
```

Преобразует byte из stream WAV в размерный type с собственным порядком byte.

**Native result:** `drwav_uint16`.

**Форма вызова [`drwav_bytes_to_u16`](../audio.lm2#L2384):**

```lm2
audio\dr_wav\drwav_bytes_to_u16(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1330](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1330) · [dr_wav.h:1331](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)


<a id="method-capi_b21078314434359a"></a>
## `drwav_bytes_to_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API drwav_uint32 drwav_bytes_to_u32 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint32`.

**Форма вызова [`drwav_bytes_to_u32`](../audio.lm2#L2393):**

```lm2
audio\dr_wav\drwav_bytes_to_u32(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1333](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a30e011ce2be5874"></a>
## `drwav_bytes_to_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |

```c
DRWAV_API drwav_uint64 drwav_bytes_to_u64 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_bytes_to_u64`](../audio.lm2#L2402):**

```lm2
audio\dr_wav\drwav_bytes_to_u64(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1335](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cb3d4533bf79bda"></a>
## `drwav_f32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_float_965ace7e6a` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_f32_to_s16 ( drwav_int16 * pOut , const float * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 16-bit PCM со знаком.

**Native result:** `void`.

**Форма вызова [`drwav_f32_to_s16`](../audio.lm2#L3342):**

```lm2
audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1152](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1152) · [dr_wav.h:1153](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)


<a id="method-capi_57774f7e9170ec67"></a>
## `drwav_f32_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_float_965ace7e6a` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_f32_to_s32 ( drwav_int32 * pOut , const float * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 32-bit PCM со знаком.

**Native result:** `void`.

**Форма вызова [`drwav_f32_to_s32`](../audio.lm2#L3423):**

```lm2
audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1222) · [dr_wav.h:1223](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)


<a id="method-capi_489b6061adc0fe7f"></a>
## `drwav_f64_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_double_229eb338aa` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_f64_to_f32 ( float * pOut , const double * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки с плавающей запятой IEEE 32-bit.

**Native result:** `void`.

**Форма вызова [`drwav_f64_to_f32`](../audio.lm2#L3550):**

```lm2
audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1190](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1190) · [dr_wav.h:1191](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)


<a id="method-capi_68c40252bc7395a7"></a>
## `drwav_f64_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_double_229eb338aa` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_f64_to_s16 ( drwav_int16 * pOut , const double * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 16-bit PCM со знаком.

**Native result:** `void`.

**Форма вызова [`drwav_f64_to_s16`](../audio.lm2#L3275):**

```lm2
audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1155) · [dr_wav.h:1156](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)


<a id="method-capi_d1769036ef2fabe2"></a>
## `drwav_f64_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_double_229eb338aa` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_f64_to_s32 ( drwav_int32 * pOut , const double * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 32-bit PCM со знаком.

**Native result:** `void`.

**Форма вызова [`drwav_f64_to_s32`](../audio.lm2#L3356):**

```lm2
audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1225](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1225) · [dr_wav.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)


<a id="method-capi_889c7ea4839bccac"></a>
## `drwav_fmt_get_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFMT` | `c.lmx_media_dr_wav_readonly_drwav_fmt_02574b1a9e` | — |

```c
DRWAV_API drwav_uint16 drwav_fmt_get_format ( const drwav_fmt * pFMT )
```

**Native result:** `drwav_uint16`.

**Форма вызова [`drwav_fmt_get_format`](../audio.lm2#L2333):**

```lm2
audio\dr_wav\drwav_fmt_get_format(input_pFMT)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:381](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_001fdb51ec9c13d9"></a>
## `drwav_fourcc_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `b` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |

```c
DRWAV_API drwav_bool32 drwav_fourcc_equal ( const drwav_uint8 * a , const char * b )
```

Сравнивает четырехсимвольный код с целью проверки type фрагмента RIFF.

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_fourcc_equal`](../audio.lm2#L2566):**

```lm2
audio\dr_wav\drwav_fourcc_equal(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1342](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1342) · [dr_wav.h:1343](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)


<a id="method-capi_4a4b1f85831acf7e"></a>
## `drwav_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API void drwav_free ( void * p , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Освобождает данные, которые были выделены внутри dr_wav.

**Native result:** `void`.

**Форма вызова [`drwav_free`](../audio.lm2#L2689):**

```lm2
audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1327](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1327) · [dr_wav.h:1328](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)


<a id="method-capi_68d4c98938a7aa04"></a>
## `drwav_get_cursor_in_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `pCursor` | `@c.drwav_uint64` | — |

```c
DRWAV_API drwav_result drwav_get_cursor_in_pcm_frames ( drwav * pWav , drwav_uint64 * pCursor )
```

Получает текущую позицию чтения в frame PCM.

**Native result:** `drwav_result`.

**Форма вызова [`drwav_get_cursor_in_pcm_frames`](../audio.lm2#L3436):**

```lm2
audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1097](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1097) · [dr_wav.h:1100](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)


<a id="method-capi_f215a85078f5a346"></a>
## `drwav_get_length_in_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `pLength` | `@c.drwav_uint64` | — |

```c
DRWAV_API drwav_result drwav_get_length_in_pcm_frames ( drwav * pWav , drwav_uint64 * pLength )
```

Получает длину файла.

**Native result:** `drwav_result`.

**Форма вызова [`drwav_get_length_in_pcm_frames`](../audio.lm2#L3448):**

```lm2
audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1102](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1102) · [dr_wav.h:1105](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)


<a id="method-capi_38e735d69d31ee59"></a>
## `drwav_guid_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_media_dr_wav_readonly_drwav_uint8_16_cc7e42d058` | — |
| `b` | `c.lmx_media_dr_wav_readonly_drwav_uint8_16_cc7e42d058` | — |

```c
DRWAV_API drwav_bool32 drwav_guid_equal ( const drwav_uint8 a [ 16 ] , const drwav_uint8 b [ 16 ] )
```

Сравнивает GUID с целью проверки type чанка Wave64.

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_guid_equal`](../audio.lm2#L2346):**

```lm2
audio\dr_wav\drwav_guid_equal(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1339](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1339) · [dr_wav.h:1340](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)


<a id="method-capi_bf92eed806b5b001"></a>
## `drwav_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `onRead` | `c.drwav_read_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `onTell` | `c.drwav_tell_proc` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует предварительно выделенный object drwav для чтения.

pWav                         [out]          A pointer на инициализируемый object drwav.
onRead                       [in]           function, вызываемая, когда данные необходимо прочитать с клиента.
onSeek                       [in]           function, вызываемая при необходимости перемещения позиции чтения клиентских данных.
onChunk [in, необязательно] function, вызываемая при перечислении фрагмента в момент инициализации.
pUserData, pReadSeekUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onRead и onSeek.
pChunkUserData               [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onChunk.
flags [in, необязательный] Набор flag для управления загрузкой.

Возвращает true в случае успеха; ложь в противном случае.

Закройте loader с помощью drwav_uninit().

Это function самого низкого уровня для инициализации файла WAV. Вы также можете использовать drwav_init_file() и drwav_init_memory(), чтобы открыть stream из файла или из блока memory соответственно.

Возможные значения flag:
DRWAV_SEQUENTIAL: Никогда не выполняйте поиск назад во время загрузки. Это отключает callback фрагмента и приведет к тому, что эта function вернется, как только фрагмент данных будет найден. Любые фрагменты после фрагмента данных будут игнорироваться.

drwav_init() эквивалентен "drwav_init_ex(pWav, onRead, onSeek, NULL, pUserData, NULL, 0);".

callback onChunk не вызывается для фрагментов WAVE или FMT. Содержимое чанка FMT можно прочитать из pWav->fmt после завершения function.

См. также: drwav_init_file(), drwav_init_memory(), drwav_uninit()

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init`](../audio.lm2#L2736):**

```lm2
audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:967](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L967) · [dr_wav.h:996](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)


<a id="method-capi_664a01799b441110"></a>
## `drwav_init_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `onRead` | `c.drwav_read_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `onTell` | `c.drwav_tell_proc` | — |
| `onChunk` | `c.drwav_chunk_proc` | — |
| `pReadSeekTellUserData` | `@` | — |
| `pChunkUserData` | `@` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_ex ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , drwav_chunk_proc onChunk , void * pReadSeekTellUserData , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_ex`](../audio.lm2#L2715):**

```lm2
audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:997](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d78958808f43284"></a>
## `drwav_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file ( drwav * pWav , const char * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации волнового файла для чтения с помощью stdio.

Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file`](../audio.lm2#L2967):**

```lm2
audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1240](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1240) · [dr_wav.h:1247](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)


<a id="method-capi_bdb4ba251bae1f39"></a>
## `drwav_init_file_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `onChunk` | `c.drwav_chunk_proc` | — |
| `pChunkUserData` | `@` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_ex ( drwav * pWav , const char * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_ex`](../audio.lm2#L2952):**

```lm2
audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1248](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dbcb2b914e434eb"></a>
## `drwav_init_file_ex_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `onChunk` | `c.drwav_chunk_proc` | — |
| `pChunkUserData` | `@` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_ex_w ( drwav * pWav , const wchar_t * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_ex_w`](../audio.lm2#L3180):**

```lm2
audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1250](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae6952e90e5b4c19"></a>
## `drwav_init_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_w ( drwav * pWav , const wchar_t * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_w`](../audio.lm2#L3210):**

```lm2
audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1249](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f4312725931e61f"></a>
## `drwav_init_file_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata ( drwav * pWav , const char * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_with_metadata`](../audio.lm2#L2932):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1251](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc9efb2203fd2538"></a>
## `drwav_init_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata_w ( drwav * pWav , const wchar_t * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_with_metadata_w`](../audio.lm2#L3196):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1252](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db60c6ab041f16ff"></a>
## `drwav_init_file_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_write ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации волнового файла для записи с помощью stdio.

Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write`](../audio.lm2#L3019):**

```lm2
audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1255) · [dr_wav.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)


<a id="method-capi_ac9ae8dcf2e64baf"></a>
## `drwav_init_file_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalSampleCount` | `c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential`](../audio.lm2#L3002):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1263](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12e57dc248a5d080"></a>
## `drwav_init_file_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalPCMFrameCount` | `c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_pcm_frames`](../audio.lm2#L2985):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1264](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d82ea451ad3ce6c"></a>
## `drwav_init_file_write_sequential_pcm_frames_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalPCMFrameCount` | `c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_pcm_frames_w`](../audio.lm2#L3228):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1267](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25c77a1b7346429d"></a>
## `drwav_init_file_write_sequential_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalSampleCount` | `c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_w`](../audio.lm2#L3245):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1266](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b03cdc1bd25015b"></a>
## `drwav_init_file_write_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_w`](../audio.lm2#L3261):**

```lm2
audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1265](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ed06742887fccb8"></a>
## `drwav_init_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `data` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |
| `dataSize` | `size_t` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_memory ( drwav * pWav , const void * data , size_t dataSize , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации loader из заранее выделенного buffer memory.

Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drwav.

buffer должен содержать содержимое всего волнового файла, а не только данные выборки.

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory`](../audio.lm2#L3120):**

```lm2
audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1270](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1270) · [dr_wav.h:1278](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)


<a id="method-capi_9bb5d557a237e455"></a>
## `drwav_init_memory_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `data` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |
| `dataSize` | `size_t` | — |
| `onChunk` | `c.drwav_chunk_proc` | — |
| `pChunkUserData` | `@` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_memory_ex ( drwav * pWav , const void * data , size_t dataSize , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_ex`](../audio.lm2#L3160):**

```lm2
audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1279](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3e6635e89d45395"></a>
## `drwav_init_memory_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `data` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |
| `dataSize` | `size_t` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_memory_with_metadata ( drwav * pWav , const void * data , size_t dataSize , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_with_metadata`](../audio.lm2#L3138):**

```lm2
audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1280](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f98514bfe0f9373f"></a>
## `drwav_init_memory_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `ppData` | `@@` | — |
| `pDataSize` | `@size_t` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_memory_write ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации модуля записи, который выводит данные в buffer memory.

dr_wav будет управлять выделением memory, однако освобождать данные с помощью drwav_free() должен вызывающий абонент.

buffer останется выделенным даже после вызова drwav_uninit(). buffer не следует считать действительным до тех пор, пока не будет вызван drwav_uninit().

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write`](../audio.lm2#L3467):**

```lm2
audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1282](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1282) · [dr_wav.h:1290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290)


<a id="method-capi_73d71d2acb2d9525"></a>
## `drwav_init_memory_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `ppData` | `@@` | — |
| `pDataSize` | `@size_t` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalSampleCount` | `c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write_sequential`](../audio.lm2#L3506):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1291](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ab3db6729362b0e"></a>
## `drwav_init_memory_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `ppData` | `@@` | — |
| `pDataSize` | `@size_t` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalPCMFrameCount` | `c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential_pcm_frames ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write_sequential_pcm_frames`](../audio.lm2#L3487):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1292](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4d5473131f1a8f2"></a>
## `drwav_init_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `onRead` | `c.drwav_read_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `onTell` | `c.drwav_tell_proc` | — |
| `pUserData` | `@` | — |
| `flags` | `c.drwav_uint32` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_with_metadata ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_with_metadata`](../audio.lm2#L2758):**

```lm2
audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:998](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f882198d69d8dd6"></a>
## `drwav_init_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `onWrite` | `c.drwav_write_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_write ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует предварительно выделенный object drwav для записи.

onWrite               [in]           function, вызываемая при необходимости записи данных.
onSeek                [in]           function, вызываемая при необходимости перемещения позиции записи.
pUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onWrite и onSeek.
метаданные, numMetadata [in, необязательно] array object метаданных, которые следует записать в файл. array не редактируется. Вы несете ответственность за эту memory метаданных, и она должна оставаться актуальной до тех пор, пока не будет вызван drwav_uninit().

Возвращает true в случае успеха; ложь в противном случае.

Закройте средство записи с помощью drwav_uninit().

Это function самого низкого уровня для инициализации файла WAV. Вы также можете использовать drwav_init_file_write() и drwav_init_memory_write(), чтобы открыть stream из файла или из блока memory соответственно.

Если общее количество выборок известно, вы можете использовать drwav_init_write_sequential(). Это позволяет избежать необходимости для dr_wav выполнять этап постобработки для сохранения общего количества выборок и размера фрагмента данных, который требует обратного поиска.

См. также: drwav_init_file_write(), drwav_init_memory_write(), drwav_uninit()

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_write`](../audio.lm2#L3103):**

```lm2
audio\dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1000](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1000) · [dr_wav.h:1020](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)


<a id="method-capi_4a9606290c578405"></a>
## `drwav_init_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalSampleCount` | `c.drwav_uint64` | — |
| `onWrite` | `c.drwav_write_proc` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_sequential`](../audio.lm2#L3082):**

```lm2
audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1021](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d348bbd54e12a2c"></a>
## `drwav_init_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalPCMFrameCount` | `c.drwav_uint64` | — |
| `onWrite` | `c.drwav_write_proc` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential_pcm_frames ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_sequential_pcm_frames`](../audio.lm2#L3063):**

```lm2
audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1022](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_645be2f8bc53cf30"></a>
## `drwav_init_write_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `onWrite` | `c.drwav_write_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |
| `pMetadata` | `@c.drwav_metadata` | — |
| `metadataCount` | `c.drwav_uint32` | — |

```c
DRWAV_API drwav_bool32 drwav_init_write_with_metadata ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_with_metadata`](../audio.lm2#L3043):**

```lm2
audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1023](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d109876f7a7ed32f"></a>
## `drwav_mulaw_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_mulaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок U-law в выборки IEEE 32-bit с плавающей запятой.

**Native result:** `void`.

**Форма вызова [`drwav_mulaw_to_f32`](../audio.lm2#L3600):**

```lm2
audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1196) · [dr_wav.h:1197](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)


<a id="method-capi_76893a747d24d299"></a>
## `drwav_mulaw_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_mulaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок U-law в подписанные 16-битные выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_mulaw_to_s16`](../audio.lm2#L3311):**

```lm2
audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1161) · [dr_wav.h:1162](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)


<a id="method-capi_aa01665184b3d8e7"></a>
## `drwav_mulaw_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_mulaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок U-law в подписанные 32-битные выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_mulaw_to_s32`](../audio.lm2#L3392):**

```lm2
audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1231](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1231) · [dr_wav.h:1232](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)


<a id="method-capi_f5fcd4760cf15ddf"></a>
## `drwav_open_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drwav_read_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `onTell` | `c.drwav_tell_proc` | — |
| `pUserData` | `@` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API float * drwav_open_and_read_pcm_frames_f32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_f32`](../audio.lm2#L2435):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1302](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77ff4621b798a080"></a>
## `drwav_open_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drwav_read_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `onTell` | `c.drwav_tell_proc` | — |
| `pUserData` | `@` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int16 * drwav_open_and_read_pcm_frames_s16 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Открывает и читает весь WAV-файл за одну операцию.

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

**Native result:** `drwav_int16 *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_s16`](../audio.lm2#L2482):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1296](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1296) · [dr_wav.h:1301](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)


<a id="method-capi_167eb6d7fe93afa5"></a>
## `drwav_open_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drwav_read_proc` | — |
| `onSeek` | `c.drwav_seek_proc` | — |
| `onTell` | `c.drwav_tell_proc` | — |
| `pUserData` | `@` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int32 * drwav_open_and_read_pcm_frames_s32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_s32`](../audio.lm2#L2458):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1303](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f35251402823d34b"></a>
## `drwav_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_f32`](../audio.lm2#L2535):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca17a62c788ce4c2"></a>
## `drwav_open_file_and_read_pcm_frames_f32_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_f32_w`](../audio.lm2#L2677):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1314](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74821280f041fba7"></a>
## `drwav_open_file_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Открывает и декодирует весь WAV-файл за одну операцию.

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

**Native result:** `drwav_int16 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s16`](../audio.lm2#L2501):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1305) · [dr_wav.h:1310](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)


<a id="method-capi_c1af2b5ae0c356ca"></a>
## `drwav_open_file_and_read_pcm_frames_s16_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int16 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s16_w`](../audio.lm2#L2643):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1313](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6052c3db8740cc7b"></a>
## `drwav_open_file_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_wav_readonly_char_3a716e89db` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s32`](../audio.lm2#L2518):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eed503c64fe737a3"></a>
## `drwav_open_file_and_read_pcm_frames_s32_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_wav_readonly_wchar_t_e58d349567` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s32_w`](../audio.lm2#L2660):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1315](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c84cea94cae767c"></a>
## `drwav_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |
| `dataSize` | `size_t` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API float * drwav_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L2605):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1323](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_117d7d0a27773e19"></a>
## `drwav_open_memory_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |
| `dataSize` | `size_t` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int16 * drwav_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Открывает и декодирует весь WAV-файл из блока memory за одну операцию.

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

**Native result:** `drwav_int16 *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L2625):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1317](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1317) · [dr_wav.h:1322](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)


<a id="method-capi_913fb1d9b85f4ca0"></a>
## `drwav_open_memory_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |
| `dataSize` | `size_t` | — |
| `channelsOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `sampleRateOut` | `c.lmx_media_dr_wav_unsigned_int_6c0c25d573` | — |
| `totalFrameCountOut` | `@c.drwav_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_wav_readonly_drwav_allocation_callbacks_93bddf73a6` | — |

```c
DRWAV_API drwav_int32 * drwav_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L2586):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1324](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a67d69966095e3f"></a>
## `drwav_read_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

Считывает указанное количество frame PCM из файла WAV.

Выходные данные будут иметь внутренний format файла, преобразованный в собственный byte order. Используйте drwav_read_pcm_frames_s16/f32/s32() для чтения данных в определенном format.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла или вы запросили больше frame PCM, чем может поместиться в output buffer.

Эта function будет работать только в том случае, если выборочные данные имеют фиксированный размер и несжаты. Если вы используете сжатый format, рассмотрите возможность использования drwav_read_raw() или drwav_read_pcm_frames_s16/s32/f32().

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames`](../audio.lm2#L2815):**

```lm2
audio\dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1072](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1072) · [dr_wav.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)


<a id="method-capi_ddb265b12d242270"></a>
## `drwav_read_pcm_frames_be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_be`](../audio.lm2#L2822):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1088](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22fbebefbef5e9eb"></a>
## `drwav_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@float` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32 ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

Считывает фрагмент аудиоданных и преобразует его в образцы с плавающей запятой IEEE 32-bit.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32`](../audio.lm2#L2902):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1165](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1165) · [dr_wav.h:1174](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)


<a id="method-capi_12f5ed0e72f48cf0"></a>
## `drwav_read_pcm_frames_f32be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@float` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32be ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32be`](../audio.lm2#L2909):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90046c70917c294d"></a>
## `drwav_read_pcm_frames_f32le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@float` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32le ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32le`](../audio.lm2#L2916):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85c25c75e85248bb"></a>
## `drwav_read_pcm_frames_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_le`](../audio.lm2#L2829):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1087](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_320367d21209cd34"></a>
## `drwav_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@c.drwav_int16` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

Считывает фрагмент аудиоданных и преобразует его в подписанные 16-битные сэмплы PCM.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16`](../audio.lm2#L2844):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1130](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1130) · [dr_wav.h:1139](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)


<a id="method-capi_eea3e89123a29b8f"></a>
## `drwav_read_pcm_frames_s16be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@c.drwav_int16` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16be`](../audio.lm2#L2851):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1141](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fd5eea3255302be"></a>
## `drwav_read_pcm_frames_s16le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@c.drwav_int16` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16le`](../audio.lm2#L2858):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1140](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9752ad971985c899"></a>
## `drwav_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@c.drwav_int32` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

Считывает фрагмент аудиоданных и преобразует его в подписанные 32-битные семплы PCM.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32`](../audio.lm2#L2873):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1200](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1200) · [dr_wav.h:1209](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)


<a id="method-capi_db39b5f2ce2827fb"></a>
## `drwav_read_pcm_frames_s32be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@c.drwav_int32` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32be`](../audio.lm2#L2880):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1211](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fe3860e12a2027f"></a>
## `drwav_read_pcm_frames_s32le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToRead` | `c.drwav_uint64` | — |
| `pBufferOut` | `@c.drwav_int32` | — |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32le`](../audio.lm2#L2887):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1210](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9fc407beecafe0c6"></a>
## `drwav_read_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `bytesToRead` | `size_t` | — |
| `pBufferOut` | `@` | — |

```c
DRWAV_API size_t drwav_read_raw ( drwav * pWav , size_t bytesToRead , void * pBufferOut )
```

Считывает необработанные аудиоданные.

Это function самого низкого уровня для чтения аудиоданных. Он просто считывает заданное количество byte необработанных данных внутренней выборки.

Рассмотрите возможность использования drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() или drwav_read_pcm_frames_f32() для чтения выборочных данных в согласованном format.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных byte.

**Native result:** `size_t`.

**Форма вызова [`drwav_read_raw`](../audio.lm2#L3536):**

```lm2
audio\dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1057](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1057) · [dr_wav.h:1070](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070)


<a id="method-capi_ce6ed1c6f5da1a71"></a>
## `drwav_s16_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_int16_9250b515d7` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s16_to_f32 ( float * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 16-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

**Native result:** `void`.

**Форма вызова [`drwav_s16_to_f32`](../audio.lm2#L3564):**

```lm2
audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1181](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1181) · [dr_wav.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)


<a id="method-capi_ff26cbd7a1b69c77"></a>
## `drwav_s16_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_int16_9250b515d7` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s16_to_s32 ( drwav_int32 * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 16-битных выборок PCM в подписанные 32-битовые выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_s16_to_s32`](../audio.lm2#L3370):**

```lm2
audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1216) · [dr_wav.h:1217](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)


<a id="method-capi_d58252c9ef3ae40e"></a>
## `drwav_s24_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s24_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы IEEE 32-bit с плавающей запятой.

**Native result:** `void`.

**Форма вызова [`drwav_s24_to_f32`](../audio.lm2#L3609):**

```lm2
audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1184](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1184) · [dr_wav.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)


<a id="method-capi_9ad4e033e44ef42a"></a>
## `drwav_s24_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s24_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 16-bit PCM со знаком.

**Native result:** `void`.

**Форма вызова [`drwav_s24_to_s16`](../audio.lm2#L3320):**

```lm2
audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1146](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1146) · [dr_wav.h:1147](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)


<a id="method-capi_bd1512e94bf85461"></a>
## `drwav_s24_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s24_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 32-bit PCM со знаком.

**Native result:** `void`.

**Форма вызова [`drwav_s24_to_s32`](../audio.lm2#L3401):**

```lm2
audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1219](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1219) · [dr_wav.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)


<a id="method-capi_5455c8aeab8280ee"></a>
## `drwav_s32_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_int32_c8f796e693` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s32_to_f32 ( float * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 32-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

**Native result:** `void`.

**Форма вызова [`drwav_s32_to_f32`](../audio.lm2#L3578):**

```lm2
audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1187](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1187) · [dr_wav.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)


<a id="method-capi_10f3c5c600bbb7b1"></a>
## `drwav_s32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_int32_c8f796e693` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_s32_to_s16 ( drwav_int16 * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 32-битных выборок PCM в подписанные 16-битовые выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_s32_to_s16`](../audio.lm2#L3289):**

```lm2
audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1149](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1149) · [dr_wav.h:1150](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)


<a id="method-capi_820ca0f0465b43c5"></a>
## `drwav_seek_to_pcm_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `targetFrameIndex` | `c.drwav_uint64` | — |

```c
DRWAV_API drwav_bool32 drwav_seek_to_pcm_frame ( drwav * pWav , drwav_uint64 targetFrameIndex )
```

Ищет заданный frame PCM.

Возвращает true в случае успеха; ложь в противном случае.

**Native result:** `drwav_bool32`.

**Форма вызова [`drwav_seek_to_pcm_frame`](../audio.lm2#L2771):**

```lm2
audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1090](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1090) · [dr_wav.h:1095](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)


<a id="method-capi_4871cdaee08a9380"></a>
## `drwav_take_ownership_of_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |

```c
DRWAV_API drwav_metadata * drwav_take_ownership_of_metadata ( drwav * pWav )
```

Возьмите на себя ответственность за object метаданных, которые были выделены с помощью одного из вызовов function init_with_metadata(). function init_with_metdata выполняют выделение одной heap для этих метаданных.

Полезно, если вы хотите, чтобы данные сохранялись после срока существования object drwav.

Вы должны освободить данные, возвращаемые этой function, с помощью drwav_free().

**Native result:** `drwav_metadata *`.

**Форма вызова [`drwav_take_ownership_of_metadata`](../audio.lm2#L3648):**

```lm2
audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1040](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1040) · [dr_wav.h:1047](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)


<a id="method-capi_e05e581e04562fc8"></a>
## `drwav_target_write_size_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFormat` | `c.lmx_media_dr_wav_readonly_drwav_data_format_628b24dbed` | — |
| `totalFrameCount` | `c.drwav_uint64` | — |
| `pMetadata` | `@c.drwav_metadata` | — |
| `metadataCount` | `c.drwav_uint32` | — |

```c
DRWAV_API drwav_uint64 drwav_target_write_size_bytes ( const drwav_data_format * pFormat , drwav_uint64 totalFrameCount , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

Служебная function для определения целевого размера всех записываемых данных (включая все заголовки и фрагменты).

Возвращает целевой размер в byte.

argument метаданных может быть NULL, что означает отсутствие метаданных.

Полезно, если приложению необходимо знать размер для выделения.

В настоящее время поддерживается запись только в фрагмент RIFF и один фрагмент данных.

См. также: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_target_write_size_bytes`](../audio.lm2#L2553):**

```lm2
audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1025](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1025) · [dr_wav.h:1038](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)


<a id="method-capi_f698380d4dca2a05"></a>
## `drwav_u8_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_u8_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования unsigned выборок 8-bit PCM в выборки с плавающей запятой IEEE 32-bit.

**Native result:** `void`.

**Форма вызова [`drwav_u8_to_f32`](../audio.lm2#L3617):**

```lm2
audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1178) · [dr_wav.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)


<a id="method-capi_409274b761970e24"></a>
## `drwav_u8_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int16` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_u8_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 16-битовые выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_u8_to_s16`](../audio.lm2#L3328):**

```lm2
audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1143](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1143) · [dr_wav.h:1144](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)


<a id="method-capi_678a7efe1fc214b3"></a>
## `drwav_u8_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@c.drwav_int32` | — |
| `pIn` | `c.lmx_media_dr_wav_readonly_drwav_uint8_7b206236a5` | — |
| `sampleCount` | `size_t` | — |

```c
DRWAV_API void drwav_u8_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 32-битовые выборки PCM.

**Native result:** `void`.

**Форма вызова [`drwav_u8_to_s32`](../audio.lm2#L3409):**

```lm2
audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1213](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1213) · [dr_wav.h:1214](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)


<a id="method-capi_ca3865903a08d756"></a>
## `drwav_uninit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |

```c
DRWAV_API drwav_result drwav_uninit ( drwav * pWav )
```

Деинициализирует данный object drwav.

Используйте это только для object, инициализированных с помощью function drwav_init*() (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

**Native result:** `drwav_result`.

**Форма вызова [`drwav_uninit`](../audio.lm2#L3637):**

```lm2
audio\dr_wav\drwav_uninit(input_pWav)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1049) · [dr_wav.h:1054](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)


<a id="method-capi_4fc665aa28ce59d9"></a>
## `drwav_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@c.drwav_uint32` | — |
| `pMinor` | `@c.drwav_uint32` | — |
| `pRevision` | `@c.drwav_uint32` | — |

```c
DRWAV_API void drwav_version ( drwav_uint32 * pMajor , drwav_uint32 * pMinor , drwav_uint32 * pRevision )
```

flag для передачи в drwav_init_ex() и т. д.

**Native result:** `void`.

**Форма вызова [`drwav_version`](../audio.lm2#L3662):**

```lm2
audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L290) · [dr_wav.h:294](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)


<a id="method-capi_79e3a0ca719132df"></a>
## `drwav_version_string`

### Аргументы

Без аргументов.

```c
DRWAV_API const char * drwav_version_string ( void )
```

**Native result:** `const char *`.

**Форма вызова [`drwav_version_string`](../audio.lm2#L3626):**

```lm2
audio\dr_wav\drwav_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dr_wav.h:295](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e5eff81e939f0e6"></a>
## `drwav_write_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToWrite` | `c.drwav_uint64` | — |
| `pData` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

Записывает frame PCM.

Возвращает количество записанных frame PCM.

Входные образцы должны быть в byte order с прямым byte order. В архитектурах с прямым byte order входные данные будут преобразованы в формат с прямым byte order. Используйте drwav_write_raw() для записи необработанных аудиоданных без выполнения какого-либо преобразования.

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames`](../audio.lm2#L2786):**

```lm2
audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1115](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1115) · [dr_wav.h:1123](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)


<a id="method-capi_938b48c63c9d3c39"></a>
## `drwav_write_pcm_frames_be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToWrite` | `c.drwav_uint64` | — |
| `pData` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames_be`](../audio.lm2#L2793):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1125](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ca2b78155888432"></a>
## `drwav_write_pcm_frames_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `framesToWrite` | `c.drwav_uint64` | — |
| `pData` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames_le`](../audio.lm2#L2800):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1124](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_235f8ad2d7519af8"></a>
## `drwav_write_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@c.drwav` | — |
| `bytesToWrite` | `size_t` | — |
| `pData` | `c.lmx_media_dr_wav_readonly_void_6a23e8ab77` | — |

```c
DRWAV_API size_t drwav_write_raw ( drwav * pWav , size_t bytesToWrite , const void * pData )
```

Записывает необработанные аудиоданные.

Возвращает количество фактически записанных byte. Если оно отличается от bytesToWrite, это указывает на ошибку.

**Native result:** `size_t`.

**Форма вызова [`drwav_write_raw`](../audio.lm2#L3521):**

```lm2
audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_wav.h:1108](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1108) · [dr_wav.h:1113](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)
