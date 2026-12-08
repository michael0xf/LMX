# media:dr_wav — справка по методам

Закреплённая версия исходников: `0.14.7`. Лицензия: Unlicense OR MIT-0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_50ba181697b2e286"></a>
## `drwav_alaw_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `@const_drwav_uint8` | Входной массив отсчётов, закодированных по A-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_alaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок по закону A в выборки с плавающей запятой IEEE 32-bit.

**Нативный результат:** `void`.

**Форма вызова [`drwav_alaw_to_f32`](../audio.lm2#L4298):**

```lm2
audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7689)

Источник: [dr_wav.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1193) · [dr_wav.h:1194](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_alaw_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)


<a id="method-capi_ab16f5d45c205097"></a>
## `drwav_alaw_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив отсчётов, закодированных по A-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_alaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок A-law в подписанные 16-битные выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_alaw_to_s16`](../audio.lm2#L3939):**

```lm2
audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7258)

Источник: [dr_wav.h:1158](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1158) · [dr_wav.h:1159](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_alaw_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)


<a id="method-capi_f88f3b8907790d75"></a>
## `drwav_alaw_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив отсчётов, закодированных по A-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_alaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок A-law в подписанные 32-битные выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_alaw_to_s32`](../audio.lm2#L4020):**

```lm2
audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8137)

Источник: [dr_wav.h:1228](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1228) · [dr_wav.h:1229](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_alaw_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)


<a id="method-capi_a879fc2356f232b2"></a>
## `drwav_bytes_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 4 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `float`.

```c
DRWAV_API float drwav_bytes_to_f32 ( const drwav_uint8 * data )
```

**Нативный результат:** `float`.

**Форма вызова [`drwav_bytes_to_f32`](../audio.lm2#L4407):**

```lm2
audio\dr_wav\drwav_bytes_to_f32(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8594)

Источник: [dr_wav.h:1337](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337)


<a id="method-capi_019ad58396e9b129"></a>
## `drwav_bytes_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 2 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_int16`.

```c
DRWAV_API drwav_int16 drwav_bytes_to_s16 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_int16`.

**Форма вызова [`drwav_bytes_to_s16`](../audio.lm2#L4352):**

```lm2
audio\dr_wav\drwav_bytes_to_s16(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8584)

Источник: [dr_wav.h:1332](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332)


<a id="method-capi_d3ac8e0380cf3b81"></a>
## `drwav_bytes_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 4 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_int32`.

```c
DRWAV_API drwav_int32 drwav_bytes_to_s32 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_int32`.

**Форма вызова [`drwav_bytes_to_s32`](../audio.lm2#L4361):**

```lm2
audio\dr_wav\drwav_bytes_to_s32(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8605)

Источник: [dr_wav.h:1334](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334)


<a id="method-capi_282be5d5b487e620"></a>
## `drwav_bytes_to_s64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 8 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_int64`.

```c
DRWAV_API drwav_int64 drwav_bytes_to_s64 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_int64`.

**Форма вызова [`drwav_bytes_to_s64`](../audio.lm2#L4370):**

```lm2
audio\dr_wav\drwav_bytes_to_s64(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8617)

Источник: [dr_wav.h:1336](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_s64](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336)


<a id="method-capi_2a94760335a88863"></a>
## `drwav_bytes_to_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 2 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_uint16`.

```c
DRWAV_API drwav_uint16 drwav_bytes_to_u16 ( const drwav_uint8 * data )
```

Преобразует byte из stream WAV в размерный type с собственным порядком byte.

**Нативный результат:** `drwav_uint16`.

**Форма вызова [`drwav_bytes_to_u16`](../audio.lm2#L4380):**

```lm2
audio\dr_wav\drwav_bytes_to_u16(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8579)

Источник: [dr_wav.h:1330](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1330) · [dr_wav.h:1331](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_u16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)


<a id="method-capi_b21078314434359a"></a>
## `drwav_bytes_to_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 4 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_uint32`.

```c
DRWAV_API drwav_uint32 drwav_bytes_to_u32 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_uint32`.

**Форма вызова [`drwav_bytes_to_u32`](../audio.lm2#L4389):**

```lm2
audio\dr_wav\drwav_bytes_to_u32(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8589)

Источник: [dr_wav.h:1333](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_u32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333)


<a id="method-capi_a30e011ce2be5874"></a>
## `drwav_bytes_to_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_drwav_uint8` | Исходная последовательность из 8 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_bytes_to_u64 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_bytes_to_u64`](../audio.lm2#L4398):**

```lm2
audio\dr_wav\drwav_bytes_to_u64(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8610)

Источник: [dr_wav.h:1335](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_u64](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335)


<a id="method-capi_5cb3d4533bf79bda"></a>
## `drwav_f32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const_float_ptr` | Входной массив 32-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f32_to_s16 ( drwav_int16 * pOut , const float * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 16-bit PCM со знаком.

**Нативный результат:** `void`.

**Форма вызова [`drwav_f32_to_s16`](../audio.lm2#L3911):**

```lm2
audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7224)

Источник: [dr_wav.h:1152](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1152) · [dr_wav.h:1153](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)


<a id="method-capi_57774f7e9170ec67"></a>
## `drwav_f32_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const_float_ptr` | Входной массив 32-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f32_to_s32 ( drwav_int32 * pOut , const float * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 32-bit PCM со знаком.

**Нативный результат:** `void`.

**Форма вызова [`drwav_f32_to_s32`](../audio.lm2#L3992):**

```lm2
audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8103)

Источник: [dr_wav.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1222) · [dr_wav.h:1223](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f32_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)


<a id="method-capi_489b6061adc0fe7f"></a>
## `drwav_f64_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const_double_ptr` | Входной массив 64-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f64_to_f32 ( float * pOut , const double * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки с плавающей запятой IEEE 32-bit.

**Нативный результат:** `void`.

**Форма вызова [`drwav_f64_to_f32`](../audio.lm2#L4256):**

```lm2
audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7676)

Источник: [dr_wav.h:1190](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1190) · [dr_wav.h:1191](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f64_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)


<a id="method-capi_68c40252bc7395a7"></a>
## `drwav_f64_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const_double_ptr` | Входной массив 64-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f64_to_s16 ( drwav_int16 * pOut , const double * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 16-bit PCM со знаком.

**Нативный результат:** `void`.

**Форма вызова [`drwav_f64_to_s16`](../audio.lm2#L3897):**

```lm2
audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7241)

Источник: [dr_wav.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1155) · [dr_wav.h:1156](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f64_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)


<a id="method-capi_d1769036ef2fabe2"></a>
## `drwav_f64_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const_double_ptr` | Входной массив 64-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f64_to_s32 ( drwav_int32 * pOut , const double * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 32-bit PCM со знаком.

**Нативный результат:** `void`.

**Форма вызова [`drwav_f64_to_s32`](../audio.lm2#L3978):**

```lm2
audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8120)

Источник: [dr_wav.h:1225](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1225) · [dr_wav.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f64_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)


<a id="method-capi_889c7ea4839bccac"></a>
## `drwav_fmt_get_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFMT` | `@const_drwav_fmt` | Разобранный блок формата WAV: тег формата и расширенный подформат, по которым определяется кодирование звука. † |

**Тип результата LMX:** `drwav_uint16`.

```c
DRWAV_API drwav_uint16 drwav_fmt_get_format ( const drwav_fmt * pFMT )
```

**Нативный результат:** `drwav_uint16`.

**Форма вызова [`drwav_fmt_get_format`](../audio.lm2#L4342):**

```lm2
audio\dr_wav\drwav_fmt_get_format(input_pFMT)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-3157)

Источник: [dr_wav.h:381](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381) · [dr_wav.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L381)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_fmt_get_format](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381)


<a id="method-capi_001fdb51ec9c13d9"></a>
## `drwav_fourcc_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_drwav_uint8` | Один из двух сравниваемых четырёхбайтных идентификаторов блока RIFF. † |
| `b` | `const_char_ptr` | Один из двух сравниваемых четырёхбайтных идентификаторов блока RIFF. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_fourcc_equal ( const drwav_uint8 * a , const char * b )
```

Сравнивает четырехсимвольный код с целью проверки type фрагмента RIFF.

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_fourcc_equal`](../audio.lm2#L3395):**

```lm2
audio\dr_wav\drwav_fourcc_equal(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8635)

Источник: [dr_wav.h:1342](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1342) · [dr_wav.h:1343](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343) · [dr_wav.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1342)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_fourcc_equal](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)


<a id="method-capi_4a4b1f85831acf7e"></a>
## `drwav_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Освобождаемый блок памяти, выделенный dr_wav: например буфер декодированного звука или отделённые метаданные. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

```c
DRWAV_API void drwav_free ( void * p , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Освобождает данные, которые были выделены внутри dr_wav.

**Нативный результат:** `void`.

**Форма вызова [`drwav_free`](../audio.lm2#L3364):**

```lm2
audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8570)

Источник: [dr_wav.h:1327](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1327) · [dr_wav.h:1328](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328) · [dr_wav.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1327)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_free](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)


<a id="method-capi_68d4c98938a7aa04"></a>
## `drwav_get_cursor_in_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pCursor` | `@drwav_uint64` | Принимает текущую позицию чтения в PCM-кадрах от начала звука. † |

**Тип результата LMX:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_get_cursor_in_pcm_frames ( drwav * pWav , drwav_uint64 * pCursor )
```

Получает текущую позицию чтения в frame PCM.

**Нативный результат:** `drwav_result`.

**Форма вызова [`drwav_get_cursor_in_pcm_frames`](../audio.lm2#L4142):**

```lm2
audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6252)

Источник: [dr_wav.h:1097](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1097) · [dr_wav.h:1100](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_get_cursor_in_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)


<a id="method-capi_f215a85078f5a346"></a>
## `drwav_get_length_in_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pLength` | `@drwav_uint64` | Принимает полную длину звука, измеренную в PCM-кадрах. † |

**Тип результата LMX:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_get_length_in_pcm_frames ( drwav * pWav , drwav_uint64 * pLength )
```

Получает длину файла.

**Нативный результат:** `drwav_result`.

**Форма вызова [`drwav_get_length_in_pcm_frames`](../audio.lm2#L4154):**

```lm2
audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6269)

Источник: [dr_wav.h:1102](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1102) · [dr_wav.h:1105](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_get_length_in_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)


<a id="method-capi_38e735d69d31ee59"></a>
## `drwav_guid_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_drwav_uint8_array_16` | Один из двух сравниваемых 16-байтных идентификаторов блока Wave64. † |
| `b` | `const_drwav_uint8_array_16` | Один из двух сравниваемых 16-байтных идентификаторов блока Wave64. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_guid_equal ( const drwav_uint8 a [ 16 ] , const drwav_uint8 b [ 16 ] )
```

Сравнивает GUID с целью проверки type чанка Wave64.

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_guid_equal`](../audio.lm2#L2967):**

```lm2
audio\dr_wav\drwav_guid_equal(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8623)

Источник: [dr_wav.h:1339](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1339) · [dr_wav.h:1340](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340) · [dr_wav.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1339)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_guid_equal](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)


<a id="method-capi_bf92eed806b5b001"></a>
## `drwav_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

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

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init`](../audio.lm2#L3725):**

```lm2
audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4019)

Источник: [dr_wav.h:967](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L967) · [dr_wav.h:996](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)


<a id="method-capi_664a01799b441110"></a>
## `drwav_init_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pReadSeekTellUserData` | `@` | Контекст приложения, передаваемый обработчикам чтения, перемещения и получения позиции. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_ex ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , drwav_chunk_proc onChunk , void * pReadSeekTellUserData , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_ex`](../audio.lm2#L3682):**

```lm2
audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4024)

Источник: [dr_wav.h:997](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997)


<a id="method-capi_1d78958808f43284"></a>
## `drwav_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file ( drwav * pWav , const char * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации волнового файла для чтения с помощью stdio.

Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file`](../audio.lm2#L3446):**

```lm2
audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5459)

Источник: [dr_wav.h:1240](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1240) · [dr_wav.h:1247](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)


<a id="method-capi_bdb4ba251bae1f39"></a>
## `drwav_init_file_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_ex ( drwav * pWav , const char * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_ex`](../audio.lm2#L3415):**

```lm2
audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5484)

Источник: [dr_wav.h:1248](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248)


<a id="method-capi_0dbcb2b914e434eb"></a>
## `drwav_init_file_ex_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_ex_w ( drwav * pWav , const wchar_t * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_ex_w`](../audio.lm2#L3575):**

```lm2
audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5501)

Источник: [dr_wav.h:1250](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_ex_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250)


<a id="method-capi_ae6952e90e5b4c19"></a>
## `drwav_init_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_w ( drwav * pWav , const wchar_t * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_w`](../audio.lm2#L3605):**

```lm2
audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5496)

Источник: [dr_wav.h:1249](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)


<a id="method-capi_2f4312725931e61f"></a>
## `drwav_init_file_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata ( drwav * pWav , const char * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_with_metadata`](../audio.lm2#L3431):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5513)

Источник: [dr_wav.h:1251](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251)


<a id="method-capi_bc9efb2203fd2538"></a>
## `drwav_init_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata_w ( drwav * pWav , const wchar_t * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_with_metadata_w`](../audio.lm2#L3591):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5525)

Источник: [dr_wav.h:1252](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_with_metadata_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252)


<a id="method-capi_db60c6ab041f16ff"></a>
## `drwav_init_file_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации волнового файла для записи с помощью stdio.

Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write`](../audio.lm2#L3498):**

```lm2
audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5581)

Источник: [dr_wav.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1255) · [dr_wav.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_write](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)


<a id="method-capi_ac9ae8dcf2e64baf"></a>
## `drwav_init_file_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential`](../audio.lm2#L3481):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5586)

Источник: [dr_wav.h:1263](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_write_sequential](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)


<a id="method-capi_12e57dc248a5d080"></a>
## `drwav_init_file_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_pcm_frames`](../audio.lm2#L3464):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5591)

Источник: [dr_wav.h:1264](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_write_sequential_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)


<a id="method-capi_1d82ea451ad3ce6c"></a>
## `drwav_init_file_write_sequential_pcm_frames_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_pcm_frames_w`](../audio.lm2#L3623):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5611)

Источник: [dr_wav.h:1267](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_write_sequential_pcm_frames_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)


<a id="method-capi_25c77a1b7346429d"></a>
## `drwav_init_file_write_sequential_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_w`](../audio.lm2#L3640):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5606)

Источник: [dr_wav.h:1266](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_write_sequential_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)


<a id="method-capi_0b03cdc1bd25015b"></a>
## `drwav_init_file_write_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_w`](../audio.lm2#L3656):**

```lm2
audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5601)

Источник: [dr_wav.h:1265](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_write_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)


<a id="method-capi_6ed06742887fccb8"></a>
## `drwav_init_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `data` | `const_void_ptr` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory ( drwav * pWav , const void * data , size_t dataSize , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации loader из заранее выделенного buffer memory.

Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drwav.

buffer должен содержать содержимое всего волнового файла, а не только данные выборки.

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory`](../audio.lm2#L3555):**

```lm2
audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5759)

Источник: [dr_wav.h:1270](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1270) · [dr_wav.h:1278](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)


<a id="method-capi_9bb5d557a237e455"></a>
## `drwav_init_memory_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `data` | `const_void_ptr` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_ex ( drwav * pWav , const void * data , size_t dataSize , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_ex`](../audio.lm2#L3520):**

```lm2
audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5764)

Источник: [dr_wav.h:1279](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279)


<a id="method-capi_f3e6635e89d45395"></a>
## `drwav_init_memory_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `data` | `const_void_ptr` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_with_metadata ( drwav * pWav , const void * data , size_t dataSize , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_with_metadata`](../audio.lm2#L3538):**

```lm2
audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5781)

Источник: [dr_wav.h:1280](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280)


<a id="method-capi_f98514bfe0f9373f"></a>
## `drwav_init_memory_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `ppData` | `@@` | Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free. † |
| `pDataSize` | `@size_t` | Принимает текущий размер буфера закодированного выходного файла в байтах. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Помощник для инициализации модуля записи, который выводит данные в buffer memory.

dr_wav будет управлять выделением memory, однако освобождать данные с помощью drwav_free() должен вызывающий абонент.

buffer останется выделенным даже после вызова drwav_uninit(). buffer не следует считать действительным до тех пор, пока не будет вызван drwav_uninit().

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write`](../audio.lm2#L4212):**

```lm2
audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5821)

Источник: [dr_wav.h:1282](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1282) · [dr_wav.h:1290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290) · [dr_wav.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1287)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_write](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290)


<a id="method-capi_73d71d2acb2d9525"></a>
## `drwav_init_memory_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `ppData` | `@@` | Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free. † |
| `pDataSize` | `@size_t` | Принимает текущий размер буфера закодированного выходного файла в байтах. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write_sequential`](../audio.lm2#L4193):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5826)

Источник: [dr_wav.h:1291](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291) · [dr_wav.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1287)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_write_sequential](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291)


<a id="method-capi_7ab3db6729362b0e"></a>
## `drwav_init_memory_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `ppData` | `@@` | Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free. † |
| `pDataSize` | `@size_t` | Принимает текущий размер буфера закодированного выходного файла в байтах. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential_pcm_frames ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write_sequential_pcm_frames`](../audio.lm2#L4174):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5831)

Источник: [dr_wav.h:1292](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292) · [dr_wav.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1287)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_write_sequential_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292)


<a id="method-capi_a4d5473131f1a8f2"></a>
## `drwav_init_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_with_metadata ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_with_metadata`](../audio.lm2#L3704):**

```lm2
audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4033)

Источник: [dr_wav.h:998](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998)


<a id="method-capi_1f882198d69d8dd6"></a>
## `drwav_init_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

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

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write`](../audio.lm2#L4129):**

```lm2
audio\dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4778)

Источник: [dr_wav.h:1000](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1000) · [dr_wav.h:1020](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_write](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)


<a id="method-capi_4a9606290c578405"></a>
## `drwav_init_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_sequential`](../audio.lm2#L4084):**

```lm2
audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4787)

Источник: [dr_wav.h:1021](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_write_sequential](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)


<a id="method-capi_5d348bbd54e12a2c"></a>
## `drwav_init_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential_pcm_frames ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_sequential_pcm_frames`](../audio.lm2#L4065):**

```lm2
audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4796)

Источник: [dr_wav.h:1022](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_write_sequential_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)


<a id="method-capi_645be2f8bc53cf30"></a>
## `drwav_init_write_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |
| `pMetadata` | `@drwav_metadata` | Массив дополнительных метаданных контейнера для записи или учёта при оценке размера. † |
| `metadataCount` | `drwav_uint32` | Число записей метаданных в массиве pMetadata. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_with_metadata ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_with_metadata`](../audio.lm2#L4108):**

```lm2
audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4805)

Источник: [dr_wav.h:1023](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_write_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)


<a id="method-capi_d109876f7a7ed32f"></a>
## `drwav_mulaw_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Место для результата операции. † |
| `pIn` | `@const_drwav_uint8` | Входной массив отсчётов, закодированных по мю-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_mulaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок U-law в выборки IEEE 32-bit с плавающей запятой.

**Нативный результат:** `void`.

**Форма вызова [`drwav_mulaw_to_f32`](../audio.lm2#L4306):**

```lm2
audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7702)

Источник: [dr_wav.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1196) · [dr_wav.h:1197](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_mulaw_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)


<a id="method-capi_76893a747d24d299"></a>
## `drwav_mulaw_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив отсчётов, закодированных по мю-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_mulaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок U-law в подписанные 16-битные выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_mulaw_to_s16`](../audio.lm2#L3947):**

```lm2
audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7266)

Источник: [dr_wav.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1161) · [dr_wav.h:1162](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_mulaw_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)


<a id="method-capi_aa01665184b3d8e7"></a>
## `drwav_mulaw_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив отсчётов, закодированных по мю-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_mulaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования выборок U-law в подписанные 32-битные выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_mulaw_to_s32`](../audio.lm2#L4028):**

```lm2
audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8150)

Источник: [dr_wav.h:1231](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1231) · [dr_wav.h:1232](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_mulaw_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)


<a id="method-capi_f5fcd4760cf15ddf"></a>
## `drwav_open_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_and_read_pcm_frames_f32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_f32`](../audio.lm2#L3328):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8332)

Источник: [dr_wav.h:1302](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)


<a id="method-capi_77ff4621b798a080"></a>
## `drwav_open_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_and_read_pcm_frames_s16 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Открывает и читает весь WAV-файл за одну операцию.

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_s16`](../audio.lm2#L3352):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8311)

Источник: [dr_wav.h:1296](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1296) · [dr_wav.h:1301](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)


<a id="method-capi_167eb6d7fe93afa5"></a>
## `drwav_open_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_and_read_pcm_frames_s32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_s32`](../audio.lm2#L3305):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8353)

Источник: [dr_wav.h:1303](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)


<a id="method-capi_f35251402823d34b"></a>
## `drwav_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_f32`](../audio.lm2#L3170):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8396)

Источник: [dr_wav.h:1311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_file_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)


<a id="method-capi_ca17a62c788ce4c2"></a>
## `drwav_open_file_and_read_pcm_frames_f32_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_f32_w`](../audio.lm2#L3281):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8461)

Источник: [dr_wav.h:1314](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_file_and_read_pcm_frames_f32_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)


<a id="method-capi_74821280f041fba7"></a>
## `drwav_open_file_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Открывает и декодирует весь WAV-файл за одну операцию.

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s16`](../audio.lm2#L3153):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8375)

Источник: [dr_wav.h:1305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1305) · [dr_wav.h:1310](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_file_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)


<a id="method-capi_c1af2b5ae0c356ca"></a>
## `drwav_open_file_and_read_pcm_frames_s16_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s16_w`](../audio.lm2#L3264):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8440)

Источник: [dr_wav.h:1313](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_file_and_read_pcm_frames_s16_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)


<a id="method-capi_6052c3db8740cc7b"></a>
## `drwav_open_file_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s32`](../audio.lm2#L3135):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8417)

Источник: [dr_wav.h:1312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_file_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)


<a id="method-capi_eed503c64fe737a3"></a>
## `drwav_open_file_and_read_pcm_frames_s32_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_wchar_t_ptr` | Путь к звуковому файлу в виде строки из широких символов. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s32_w`](../audio.lm2#L3247):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8482)

Источник: [dr_wav.h:1315](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_file_and_read_pcm_frames_s32_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)


<a id="method-capi_0c84cea94cae767c"></a>
## `drwav_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L3210):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8526)

Источник: [dr_wav.h:1323](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_memory_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)


<a id="method-capi_117d7d0a27773e19"></a>
## `drwav_open_memory_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Открывает и декодирует весь WAV-файл из блока memory за одну операцию.

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L3191):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8505)

Источник: [dr_wav.h:1317](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1317) · [dr_wav.h:1322](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_memory_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)


<a id="method-capi_913fb1d9b85f4ca0"></a>
## `drwav_open_memory_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `@const_drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L3229):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8547)

Источник: [dr_wav.h:1324](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_open_memory_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)


<a id="method-capi_3a67d69966095e3f"></a>
## `drwav_read_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

Считывает указанное количество frame PCM из файла WAV.

Выходные данные будут иметь внутренний format файла, преобразованный в собственный byte order. Используйте drwav_read_pcm_frames_s16/f32/s32() для чтения данных в определенном format.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла или вы запросили больше frame PCM, чем может поместиться в output buffer.

Эта function будет работать только в том случае, если выборочные данные имеют фиксированный размер и несжаты. Если вы используете сжатый format, рассмотрите возможность использования drwav_read_raw() или drwav_read_pcm_frames_s16/s32/f32().

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames`](../audio.lm2#L3782):**

```lm2
audio\dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6067)

Источник: [dr_wav.h:1072](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1072) · [dr_wav.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)


<a id="method-capi_ddb265b12d242270"></a>
## `drwav_read_pcm_frames_be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_be`](../audio.lm2#L3789):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6051)

Источник: [dr_wav.h:1088](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)


<a id="method-capi_22fbebefbef5e9eb"></a>
## `drwav_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@float` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32 ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

Считывает фрагмент аудиоданных и преобразует его в образцы с плавающей запятой IEEE 32-bit.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32`](../audio.lm2#L3869):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7566)

Источник: [dr_wav.h:1165](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1165) · [dr_wav.h:1174](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)


<a id="method-capi_12f5ed0e72f48cf0"></a>
## `drwav_read_pcm_frames_f32be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@float` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32be ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32be`](../audio.lm2#L3876):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7614)

Источник: [dr_wav.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_f32be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)


<a id="method-capi_90046c70917c294d"></a>
## `drwav_read_pcm_frames_f32le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@float` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32le ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32le`](../audio.lm2#L3883):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7604)

Источник: [dr_wav.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_f32le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)


<a id="method-capi_85c25c75e85248bb"></a>
## `drwav_read_pcm_frames_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_le`](../audio.lm2#L3796):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6009)

Источник: [dr_wav.h:1087](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)


<a id="method-capi_320367d21209cd34"></a>
## `drwav_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@drwav_int16` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

Считывает фрагмент аудиоданных и преобразует его в подписанные 16-битные сэмплы PCM.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16`](../audio.lm2#L3811):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7121)

Источник: [dr_wav.h:1130](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1130) · [dr_wav.h:1139](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)


<a id="method-capi_eea3e89123a29b8f"></a>
## `drwav_read_pcm_frames_s16be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@drwav_int16` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16be`](../audio.lm2#L3818):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7173)

Источник: [dr_wav.h:1141](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_s16be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)


<a id="method-capi_6fd5eea3255302be"></a>
## `drwav_read_pcm_frames_s16le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@drwav_int16` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16le`](../audio.lm2#L3825):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7163)

Источник: [dr_wav.h:1140](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_s16le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)


<a id="method-capi_9752ad971985c899"></a>
## `drwav_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@drwav_int32` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

Считывает фрагмент аудиоданных и преобразует его в подписанные 32-битные семплы PCM.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32`](../audio.lm2#L3840):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8005)

Источник: [dr_wav.h:1200](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1200) · [dr_wav.h:1209](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)


<a id="method-capi_db39b5f2ce2827fb"></a>
## `drwav_read_pcm_frames_s32be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@drwav_int32` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32be`](../audio.lm2#L3847):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8053)

Источник: [dr_wav.h:1211](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_s32be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)


<a id="method-capi_6fe3860e12a2027f"></a>
## `drwav_read_pcm_frames_s32le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToRead` | `drwav_uint64` | Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала. † |
| `pBufferOut` | `@drwav_int32` | Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32le`](../audio.lm2#L3854):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8043)

Источник: [dr_wav.h:1210](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_pcm_frames_s32le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)


<a id="method-capi_9fc407beecafe0c6"></a>
## `drwav_read_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `bytesToRead` | `size_t` | Максимальное число читаемых байтов звуковых данных в их внутреннем кодировании. † |
| `pBufferOut` | `@` | Буфер для прочитанных байтов звуковых данных; нулевой адрес перемещает позицию без копирования байтов. † |

**Тип результата LMX:** `size_t`.

```c
DRWAV_API size_t drwav_read_raw ( drwav * pWav , size_t bytesToRead , void * pBufferOut )
```

Считывает необработанные аудиоданные.

Это function самого низкого уровня для чтения аудиоданных. Он просто считывает заданное количество byte необработанных данных внутренней выборки.

Рассмотрите возможность использования drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() или drwav_read_pcm_frames_f32() для чтения выборочных данных в согласованном format.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных byte.

**Нативный результат:** `size_t`.

**Форма вызова [`drwav_read_raw`](../audio.lm2#L4242):**

```lm2
audio\dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5943)

Источник: [dr_wav.h:1057](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1057) · [dr_wav.h:1070](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070) · [dr_wav.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1066)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_read_raw](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070)


<a id="method-capi_ce6ed1c6f5da1a71"></a>
## `drwav_s16_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `@const_drwav_int16` | Входной массив знаковых 16-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s16_to_f32 ( float * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 16-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s16_to_f32`](../audio.lm2#L4270):**

```lm2
audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7638)

Источник: [dr_wav.h:1181](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1181) · [dr_wav.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s16_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)


<a id="method-capi_ff26cbd7a1b69c77"></a>
## `drwav_s16_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_int16` | Входной массив знаковых 16-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s16_to_s32 ( drwav_int32 * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 16-битных выборок PCM в подписанные 32-битовые выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s16_to_s32`](../audio.lm2#L4006):**

```lm2
audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8077)

Источник: [dr_wav.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1216) · [dr_wav.h:1217](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s16_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)


<a id="method-capi_d58252c9ef3ae40e"></a>
## `drwav_s24_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `@const_drwav_uint8` | Входной массив упакованных знаковых 24-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s24_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы IEEE 32-bit с плавающей запятой.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s24_to_f32`](../audio.lm2#L4315):**

```lm2
audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7651)

Источник: [dr_wav.h:1184](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1184) · [dr_wav.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s24_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)


<a id="method-capi_9ad4e033e44ef42a"></a>
## `drwav_s24_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив упакованных знаковых 24-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s24_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 16-bit PCM со знаком.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s24_to_s16`](../audio.lm2#L3956):**

```lm2
audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7205)

Источник: [dr_wav.h:1146](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1146) · [dr_wav.h:1147](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s24_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)


<a id="method-capi_bd1512e94bf85461"></a>
## `drwav_s24_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив упакованных знаковых 24-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s24_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 32-bit PCM со знаком.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s24_to_s32`](../audio.lm2#L4037):**

```lm2
audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8090)

Источник: [dr_wav.h:1219](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1219) · [dr_wav.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s24_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)


<a id="method-capi_5455c8aeab8280ee"></a>
## `drwav_s32_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `@const_drwav_int32` | Входной массив знаковых 32-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s32_to_f32 ( float * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 32-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s32_to_f32`](../audio.lm2#L4284):**

```lm2
audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7664)

Источник: [dr_wav.h:1187](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1187) · [dr_wav.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s32_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)


<a id="method-capi_10f3c5c600bbb7b1"></a>
## `drwav_s32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_int32` | Входной массив знаковых 32-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s32_to_s16 ( drwav_int16 * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования signed 32-битных выборок PCM в подписанные 16-битовые выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_s32_to_s16`](../audio.lm2#L3925):**

```lm2
audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7213)

Источник: [dr_wav.h:1149](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1149) · [dr_wav.h:1150](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)


<a id="method-capi_820ca0f0465b43c5"></a>
## `drwav_seek_to_pcm_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `targetFrameIndex` | `drwav_uint64` | Индекс PCM-кадра, к которому нужно перейти, считая от начала аудиопотока. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_seek_to_pcm_frame ( drwav * pWav , drwav_uint64 targetFrameIndex )
```

Ищет заданный frame PCM.

Возвращает true в случае успеха; ложь в противном случае.

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_seek_to_pcm_frame`](../audio.lm2#L3738):**

```lm2
audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6144)

Источник: [dr_wav.h:1090](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1090) · [dr_wav.h:1095](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_seek_to_pcm_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)


<a id="method-capi_4871cdaee08a9380"></a>
## `drwav_take_ownership_of_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |

**Тип результата LMX:** `@drwav_metadata`.

```c
DRWAV_API drwav_metadata * drwav_take_ownership_of_metadata ( drwav * pWav )
```

Возьмите на себя ответственность за object метаданных, которые были выделены с помощью одного из вызовов function init_with_metadata(). function init_with_metdata выполняют выделение одной heap для этих метаданных.

Полезно, если вы хотите, чтобы данные сохранялись после срока существования object drwav.

Вы должны освободить данные, возвращаемые этой function, с помощью drwav_free().

**Нативный результат:** `drwav_metadata *`.

**Форма вызова [`drwav_take_ownership_of_metadata`](../audio.lm2#L4429):**

```lm2
audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4042)

Источник: [dr_wav.h:1040](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1040) · [dr_wav.h:1047](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_take_ownership_of_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)


<a id="method-capi_e05e581e04562fc8"></a>
## `drwav_target_write_size_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFormat` | `@const_drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalFrameCount` | `drwav_uint64` | Число PCM-кадров, для которых оценивается размер звуковых данных вместе с блоками контейнера. † |
| `pMetadata` | `@drwav_metadata` | Массив дополнительных метаданных контейнера для записи или учёта при оценке размера. † |
| `metadataCount` | `drwav_uint32` | Число записей метаданных в массиве pMetadata. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_target_write_size_bytes ( const drwav_data_format * pFormat , drwav_uint64 totalFrameCount , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

Служебная function для определения целевого размера всех записываемых данных (включая все заголовки и фрагменты).

Возвращает целевой размер в byte.

argument метаданных может быть NULL, что означает отсутствие метаданных.

Полезно, если приложению необходимо знать размер для выделения.

В настоящее время поддерживается запись только в фрагмент RIFF и один фрагмент данных.

См. также: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_target_write_size_bytes`](../audio.lm2#L3382):**

```lm2
audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:4818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4818)

Источник: [dr_wav.h:1025](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1025) · [dr_wav.h:1038](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_target_write_size_bytes](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)


<a id="method-capi_f698380d4dca2a05"></a>
## `drwav_u8_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `@const_drwav_uint8` | Входной массив беззнаковых 8-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_u8_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования unsigned выборок 8-bit PCM в выборки с плавающей запятой IEEE 32-bit.

**Нативный результат:** `void`.

**Форма вызова [`drwav_u8_to_f32`](../audio.lm2#L4323):**

```lm2
audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7625)

Источник: [dr_wav.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1178) · [dr_wav.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_u8_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)


<a id="method-capi_409274b761970e24"></a>
## `drwav_u8_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив беззнаковых 8-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_u8_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 16-битовые выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_u8_to_s16`](../audio.lm2#L3964):**

```lm2
audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:7184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7184)

Источник: [dr_wav.h:1143](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1143) · [dr_wav.h:1144](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_u8_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)


<a id="method-capi_678a7efe1fc214b3"></a>
## `drwav_u8_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `@const_drwav_uint8` | Входной массив беззнаковых 8-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_u8_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 32-битовые выборки PCM.

**Нативный результат:** `void`.

**Форма вызова [`drwav_u8_to_s32`](../audio.lm2#L4045):**

```lm2
audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:8064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8064)

Источник: [dr_wav.h:1213](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1213) · [dr_wav.h:1214](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_u8_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)


<a id="method-capi_ca3865903a08d756"></a>
## `drwav_uninit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |

**Тип результата LMX:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_uninit ( drwav * pWav )
```

Деинициализирует данный object drwav.

Используйте это только для object, инициализированных с помощью function drwav_init*() (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

**Нативный результат:** `drwav_result`.

**Форма вызова [`drwav_uninit`](../audio.lm2#L4418):**

```lm2
audio\dr_wav\drwav_uninit(input_pWav)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:5903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5903)

Источник: [dr_wav.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1049) · [dr_wav.h:1054](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_uninit](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)


<a id="method-capi_4fc665aa28ce59d9"></a>
## `drwav_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@drwav_uint32` | Принимает основной номер в версии библиотеки dr_wav. † |
| `pMinor` | `@drwav_uint32` | Принимает дополнительный номер в версии библиотеки dr_wav. † |
| `pRevision` | `@drwav_uint32` | Принимает исправляющий номер в версии библиотеки dr_wav. † |

```c
DRWAV_API void drwav_version ( drwav_uint32 * pMajor , drwav_uint32 * pMinor , drwav_uint32 * pRevision )
```

flag для передачи в drwav_init_ex() и т. д.

**Нативный результат:** `void`.

**Форма вызова [`drwav_version`](../audio.lm2#L4443):**

```lm2
audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1492)

Источник: [dr_wav.h:290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L290) · [dr_wav.h:294](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_version](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)


<a id="method-capi_79e3a0ca719132df"></a>
## `drwav_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
DRWAV_API const char * drwav_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drwav_version_string`](../audio.lm2#L4332):**

```lm2
audio\dr_wav\drwav_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [dr_wav.h:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1507)

Источник: [dr_wav.h:295](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_version_string](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)


<a id="method-capi_0e5eff81e939f0e6"></a>
## `drwav_write_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToWrite` | `drwav_uint64` | Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала. † |
| `pData` | `const_void_ptr` | Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

Записывает frame PCM.

Возвращает количество записанных frame PCM.

Входные образцы должны быть в byte order с прямым byte order. В архитектурах с прямым byte order входные данные будут преобразованы в формат с прямым byte order. Используйте drwav_write_raw() для записи необработанных аудиоданных без выполнения какого-либо преобразования.

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames`](../audio.lm2#L3753):**

```lm2
audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6413)

Источник: [dr_wav.h:1115](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1115) · [dr_wav.h:1123](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_write_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)


<a id="method-capi_938b48c63c9d3c39"></a>
## `drwav_write_pcm_frames_be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToWrite` | `drwav_uint64` | Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала. † |
| `pData` | `const_void_ptr` | Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames_be`](../audio.lm2#L3760):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6354)

Источник: [dr_wav.h:1125](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_write_pcm_frames_be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)


<a id="method-capi_1ca2b78155888432"></a>
## `drwav_write_pcm_frames_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToWrite` | `drwav_uint64` | Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала. † |
| `pData` | `const_void_ptr` | Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames_le`](../audio.lm2#L3767):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6316)

Источник: [dr_wav.h:1124](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_write_pcm_frames_le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)


<a id="method-capi_235f8ad2d7519af8"></a>
## `drwav_write_raw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `bytesToWrite` | `size_t` | Число байтов звуковых данных, переданных для записи без преобразования. † |
| `pData` | `const_void_ptr` | Байты звуковых данных, добавляемые в выходной блок звука без преобразования. † |

**Тип результата LMX:** `size_t`.

```c
DRWAV_API size_t drwav_write_raw ( drwav * pWav , size_t bytesToWrite , const void * pData )
```

Записывает необработанные аудиоданные.

Возвращает количество фактически записанных byte. Если оно отличается от bytesToWrite, это указывает на ошибку.

**Нативный результат:** `size_t`.

**Форма вызова [`drwav_write_raw`](../audio.lm2#L4227):**

```lm2
audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_wav.h:6287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6287)

Источник: [dr_wav.h:1108](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1108) · [dr_wav.h:1113](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_write_raw](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)
