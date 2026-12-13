# media:dr_wav — справка по методам

Закреплённая версия исходников: `0.14.7`. Лицензия: Unlicense OR MIT-0.

<a id="example"></a>
## Пример на LMX · `drwav_bytes_to_s16`

В записи WAV два байта отсчёта идут от младшего к старшему. Прочитаем байты `34 12` в шестнадцатеричной записи.

```lm2
WaveSample:
    const: @audio\dr_wav\drwav_uint8: bytes
    return: audio\dr_wav\drwav_int16
    run:
        return: audio\dr_wav\drwav_bytes_to_s16(bytes)
```

Получаем `0x1234`, то есть 4660. Тип результата сохраняет знак 16-разрядного отсчёта.

[`drwav_bytes_to_s16`](#method-capi_019ad58396e9b129)

## Практические примеры

- [Записать и прочитать четыре отсчёта WAV](#scenario-more_systems_wav_memory)

## Примеры вызовов

[`drwav_bytes_to_u16`](#worked-capi_2a94760335a88863) · [`drwav_target_write_size_bytes`](#worked-capi_e05e581e04562fc8)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_50ba181697b2e286"></a>
## `drwav_alaw_to_f32`

function низкого уровня для преобразования выборок по закону A в выборки с плавающей запятой IEEE 32-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const: @drwav_uint8` | Входной массив отсчётов, закодированных по A-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_alaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_alaw_to_f32`](../audio.lm2#L4449):**

```lm2
audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7689) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

Источник: [dr_wav.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1194) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1194 (dr_wav: drwav_alaw_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1194) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)


<a id="method-capi_ab16f5d45c205097"></a>
## `drwav_alaw_to_s16`

function низкого уровня для преобразования выборок A-law в подписанные 16-битные выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив отсчётов, закодированных по A-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_alaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_alaw_to_s16`](../audio.lm2#L4060):**

```lm2
audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7258) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

Источник: [dr_wav.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1158) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1159) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1159 (dr_wav: drwav_alaw_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1159) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)


<a id="method-capi_f88f3b8907790d75"></a>
## `drwav_alaw_to_s32`

function низкого уровня для преобразования выборок A-law в подписанные 32-битные выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив отсчётов, закодированных по A-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_alaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_alaw_to_s32`](../audio.lm2#L4141):**

```lm2
audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8137) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

Источник: [dr_wav.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1228) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1229) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1229 (dr_wav: drwav_alaw_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1229) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)


<a id="method-capi_a879fc2356f232b2"></a>
## `drwav_bytes_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 4 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `float`.

```c
DRWAV_API float drwav_bytes_to_f32 ( const drwav_uint8 * data )
```

**Нативный результат:** `float`.

**Форма вызова [`drwav_bytes_to_f32`](../audio.lm2#L4559):**

```lm2
audio\dr_wav\drwav_bytes_to_f32(input_data)
```

**Реализация в заголовке:** [dr_wav.h:8594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8594) · [Адаптер LMX: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554)

Источник: [dr_wav.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1337) · [Адаптер LMX: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1337 (dr_wav: drwav_bytes_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1337) · [Адаптер LMX: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554)


<a id="method-capi_019ad58396e9b129"></a>
## `drwav_bytes_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 2 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_int16`.

```c
DRWAV_API drwav_int16 drwav_bytes_to_s16 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_int16`.

**Форма вызова [`drwav_bytes_to_s16`](../audio.lm2#L4504):**

```lm2
audio\dr_wav\drwav_bytes_to_s16(input_data)
```

**Реализация в заголовке:** [dr_wav.h:8584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8584) · [Адаптер LMX: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499)

Источник: [dr_wav.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1332) · [Адаптер LMX: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1332 (dr_wav: drwav_bytes_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1332) · [Адаптер LMX: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499)


<a id="method-capi_d3ac8e0380cf3b81"></a>
## `drwav_bytes_to_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 4 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_int32`.

```c
DRWAV_API drwav_int32 drwav_bytes_to_s32 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_int32`.

**Форма вызова [`drwav_bytes_to_s32`](../audio.lm2#L4513):**

```lm2
audio\dr_wav\drwav_bytes_to_s32(input_data)
```

**Реализация в заголовке:** [dr_wav.h:8605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8605) · [Адаптер LMX: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508)

Источник: [dr_wav.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1334) · [Адаптер LMX: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1334 (dr_wav: drwav_bytes_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1334) · [Адаптер LMX: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508)


<a id="method-capi_282be5d5b487e620"></a>
## `drwav_bytes_to_s64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 8 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_int64`.

```c
DRWAV_API drwav_int64 drwav_bytes_to_s64 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_int64`.

**Форма вызова [`drwav_bytes_to_s64`](../audio.lm2#L4522):**

```lm2
audio\dr_wav\drwav_bytes_to_s64(input_data)
```

**Реализация в заголовке:** [dr_wav.h:8617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8617) · [Адаптер LMX: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517)

Источник: [dr_wav.h:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1336) · [Адаптер LMX: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1336 (dr_wav: drwav_bytes_to_s64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1336) · [Адаптер LMX: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517)


<a id="method-capi_2a94760335a88863"></a>
## `drwav_bytes_to_u16`

Преобразует byte из stream WAV в размерный type с собственным порядком byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 2 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_uint16`.

```c
DRWAV_API drwav_uint16 drwav_bytes_to_u16 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_uint16`.

**Форма вызова [`drwav_bytes_to_u16`](../audio.lm2#L4532):**

```lm2
audio\dr_wav\drwav_bytes_to_u16(input_data)
```

<a id="worked-capi_2a94760335a88863"></a>
**Пример на LMX · `drwav_bytes_to_u16`**

Соберём входные данные для `drwav_bytes_to_u16` в одном описании метода.

```lm2
ReadDrwavBytesToU16:
    const: @audio\dr_wav\drwav_uint8: data
    return: audio\dr_wav\drwav_uint16
    run:
        return: audio\dr_wav\drwav_bytes_to_u16(data)
```

При вызове `run` получим значение типа `drwav_uint16`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [dr_wav.h:8579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8579) · [Адаптер LMX: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526)

Источник: [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526) · [dr_wav.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1331) · [Адаптер LMX: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1331 (dr_wav: drwav_bytes_to_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1331) · [Адаптер LMX: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526)


<a id="method-capi_b21078314434359a"></a>
## `drwav_bytes_to_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 4 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_uint32`.

```c
DRWAV_API drwav_uint32 drwav_bytes_to_u32 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_uint32`.

**Форма вызова [`drwav_bytes_to_u32`](../audio.lm2#L4541):**

```lm2
audio\dr_wav\drwav_bytes_to_u32(input_data)
```

**Реализация в заголовке:** [dr_wav.h:8589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8589) · [Адаптер LMX: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536)

Источник: [dr_wav.h:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1333 (dr_wav: drwav_bytes_to_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536)


<a id="method-capi_a30e011ce2be5874"></a>
## `drwav_bytes_to_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @drwav_uint8` | Исходная последовательность из 8 байт WAV-потока, представляющая декодируемое значение. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_bytes_to_u64 ( const drwav_uint8 * data )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_bytes_to_u64`](../audio.lm2#L4550):**

```lm2
audio\dr_wav\drwav_bytes_to_u64(input_data)
```

**Реализация в заголовке:** [dr_wav.h:8610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8610) · [Адаптер LMX: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545)

Источник: [dr_wav.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1335) · [Адаптер LMX: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1335 (dr_wav: drwav_bytes_to_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1335) · [Адаптер LMX: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545)


<a id="method-capi_5cb3d4533bf79bda"></a>
## `drwav_f32_to_s16`

function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 16-bit PCM со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @float` | Входной массив 32-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f32_to_s16 ( drwav_int16 * pOut , const float * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_f32_to_s16`](../audio.lm2#L4032):**

```lm2
audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7224) · [Адаптер LMX: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023)

Источник: [dr_wav.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1152) · [Адаптер LMX: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023) · [dr_wav.h:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1153) · [Адаптер LMX: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1153 (dr_wav: drwav_f32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1153) · [Адаптер LMX: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023)


<a id="method-capi_57774f7e9170ec67"></a>
## `drwav_f32_to_s32`

function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 32-bit PCM со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @float` | Входной массив 32-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f32_to_s32 ( drwav_int32 * pOut , const float * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_f32_to_s32`](../audio.lm2#L4113):**

```lm2
audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8103) · [Адаптер LMX: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104)

Источник: [dr_wav.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1222) · [Адаптер LMX: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104) · [dr_wav.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1223) · [Адаптер LMX: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1223 (dr_wav: drwav_f32_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1223) · [Адаптер LMX: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104)


<a id="method-capi_489b6061adc0fe7f"></a>
## `drwav_f64_to_f32`

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки с плавающей запятой IEEE 32-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const: @double` | Входной массив 64-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f64_to_f32 ( float * pOut , const double * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_f64_to_f32`](../audio.lm2#L4407):**

```lm2
audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7676) · [Адаптер LMX: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398)

Источник: [dr_wav.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1190) · [Адаптер LMX: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398) · [dr_wav.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1191) · [Адаптер LMX: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1191 (dr_wav: drwav_f64_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1191) · [Адаптер LMX: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398)


<a id="method-capi_68c40252bc7395a7"></a>
## `drwav_f64_to_s16`

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 16-bit PCM со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @double` | Входной массив 64-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f64_to_s16 ( drwav_int16 * pOut , const double * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_f64_to_s16`](../audio.lm2#L4018):**

```lm2
audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7241) · [Адаптер LMX: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009)

Источник: [dr_wav.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009) · [dr_wav.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1156) · [Адаптер LMX: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1156 (dr_wav: drwav_f64_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1156) · [Адаптер LMX: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009)


<a id="method-capi_d1769036ef2fabe2"></a>
## `drwav_f64_to_s32`

function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 32-bit PCM со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @double` | Входной массив 64-битных отсчётов с плавающей точкой для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_f64_to_s32 ( drwav_int32 * pOut , const double * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_f64_to_s32`](../audio.lm2#L4099):**

```lm2
audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8120) · [Адаптер LMX: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090)

Источник: [dr_wav.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1225) · [Адаптер LMX: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090) · [dr_wav.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1226 (dr_wav: drwav_f64_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090)


<a id="method-capi_889c7ea4839bccac"></a>
## `drwav_fmt_get_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFMT` | `const: @drwav_fmt` | Разобранный блок формата WAV: тег формата и расширенный подформат, по которым определяется кодирование звука. † |

**Тип результата LMX:** `drwav_uint16`.

```c
DRWAV_API drwav_uint16 drwav_fmt_get_format ( const drwav_fmt * pFMT )
```

**Нативный результат:** `drwav_uint16`.

**Форма вызова [`drwav_fmt_get_format`](../audio.lm2#L4494):**

```lm2
audio\dr_wav\drwav_fmt_get_format(input_pFMT)
```

**Реализация в заголовке:** [dr_wav.h:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-3157) · [Адаптер LMX: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488)

Источник: [dr_wav.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488) · [dr_wav.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:381 (dr_wav: drwav_fmt_get_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488)


<a id="method-capi_001fdb51ec9c13d9"></a>
## `drwav_fourcc_equal`

Сравнивает четырехсимвольный код с целью проверки type фрагмента RIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @drwav_uint8` | Один из двух сравниваемых четырёхбайтных идентификаторов блока RIFF. † |
| `b` | `const: @char` | Один из двух сравниваемых четырёхбайтных идентификаторов блока RIFF. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_fourcc_equal ( const drwav_uint8 * a , const char * b )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_fourcc_equal`](../audio.lm2#L3439):**

```lm2
audio\dr_wav\drwav_fourcc_equal(input_a input_b)
```

**Реализация в заголовке:** [dr_wav.h:8635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8635) · [Адаптер LMX: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431)

Источник: [dr_wav.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1342) · [Адаптер LMX: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431) · [dr_wav.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1343) · [Адаптер LMX: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431) · [dr_wav.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1342) · [Адаптер LMX: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1343 (dr_wav: drwav_fourcc_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1343) · [Адаптер LMX: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431)


<a id="method-capi_4a4b1f85831acf7e"></a>
## `drwav_free`

Освобождает данные, которые были выделены внутри dr_wav.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Освобождаемый блок памяти, выделенный dr_wav: например буфер декодированного звука или отделённые метаданные. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

```c
DRWAV_API void drwav_free ( void * p , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_free`](../audio.lm2#L3405):**

```lm2
audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8570) · [Адаптер LMX: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397)

Источник: [dr_wav.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1327) · [Адаптер LMX: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397) · [dr_wav.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1328) · [Адаптер LMX: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397) · [dr_wav.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1327) · [Адаптер LMX: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1328 (dr_wav: drwav_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1328) · [Адаптер LMX: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397)


<a id="method-capi_68d4c98938a7aa04"></a>
## `drwav_get_cursor_in_pcm_frames`

Получает текущую позицию чтения в frame PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pCursor` | `@drwav_uint64` | Принимает текущую позицию чтения в PCM-кадрах от начала звука. † |

**Тип результата LMX:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_get_cursor_in_pcm_frames ( drwav * pWav , drwav_uint64 * pCursor )
```

**Нативный результат:** `drwav_result`.

**Форма вызова [`drwav_get_cursor_in_pcm_frames`](../audio.lm2#L4281):**

```lm2
audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
```

**Реализация в заголовке:** [dr_wav.h:6252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6252) · [Адаптер LMX: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

Источник: [dr_wav.h:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1097) · [Адаптер LMX: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272) · [dr_wav.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1100 (dr_wav: drwav_get_cursor_in_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)


<a id="method-capi_f215a85078f5a346"></a>
## `drwav_get_length_in_pcm_frames`

Получает длину файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pLength` | `@drwav_uint64` | Принимает полную длину звука, измеренную в PCM-кадрах. † |

**Тип результата LMX:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_get_length_in_pcm_frames ( drwav * pWav , drwav_uint64 * pLength )
```

**Нативный результат:** `drwav_result`.

**Форма вызова [`drwav_get_length_in_pcm_frames`](../audio.lm2#L4293):**

```lm2
audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
```

**Реализация в заголовке:** [dr_wav.h:6269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6269) · [Адаптер LMX: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285)

Источник: [dr_wav.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1102) · [Адаптер LMX: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285) · [dr_wav.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1105) · [Адаптер LMX: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1105 (dr_wav: drwav_get_length_in_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1105) · [Адаптер LMX: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285)


<a id="method-capi_38e735d69d31ee59"></a>
## `drwav_guid_equal`

Сравнивает GUID с целью проверки type чанка Wave64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @[]drwav_uint8` | Один из двух сравниваемых 16-байтных идентификаторов блока Wave64. † |
| `b` | `const: @[]drwav_uint8` | Один из двух сравниваемых 16-байтных идентификаторов блока Wave64. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_guid_equal ( const drwav_uint8 a [ 16 ] , const drwav_uint8 b [ 16 ] )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_guid_equal`](../audio.lm2#L2949):**

```lm2
audio\dr_wav\drwav_guid_equal(input_a input_b)
```

**Реализация в заголовке:** [dr_wav.h:8623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8623) · [Адаптер LMX: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941)

Источник: [dr_wav.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1339) · [Адаптер LMX: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941) · [dr_wav.h:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1340) · [Адаптер LMX: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941) · [dr_wav.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1339) · [Адаптер LMX: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1340 (dr_wav: drwav_guid_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1340) · [Адаптер LMX: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941)


<a id="method-capi_bf92eed806b5b001"></a>
## `drwav_init`

Инициализирует предварительно выделенный object drwav для чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `onRead` | `drwav_read_proc` | Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `onTell` | `drwav_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init`](../audio.lm2#L3815):**

```lm2
audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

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

</details>

**Реализация в заголовке:** [dr_wav.h:4019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4019) · [Адаптер LMX: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796)

Источник: [dr_wav.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-967) · [Адаптер LMX: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796) · [dr_wav.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:996 (dr_wav: drwav_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796)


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
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_ex ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , drwav_chunk_proc onChunk , void * pReadSeekTellUserData , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_ex`](../audio.lm2#L3765):**

```lm2
audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:4024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4024) · [Адаптер LMX: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739)

Источник: [dr_wav.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:997 (dr_wav: drwav_init_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739)


<a id="method-capi_1d78958808f43284"></a>
## `drwav_init_file`

Помощник для инициализации волнового файла для чтения с помощью stdio.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file ( drwav * pWav , const char * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file`](../audio.lm2#L3496):**

```lm2
audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

</details>

**Реализация в заголовке:** [dr_wav.h:5459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5459) · [Адаптер LMX: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

Источник: [dr_wav.h:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1240) · [Адаптер LMX: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485) · [dr_wav.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1247) · [Адаптер LMX: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1247 (dr_wav: drwav_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1247) · [Адаптер LMX: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)


<a id="method-capi_bdb4ba251bae1f39"></a>
## `drwav_init_file_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_ex ( drwav * pWav , const char * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_ex`](../audio.lm2#L3462):**

```lm2
audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5484) · [Адаптер LMX: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

Источник: [dr_wav.h:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1248) · [Адаптер LMX: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1248 (dr_wav: drwav_init_file_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1248) · [Адаптер LMX: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)


<a id="method-capi_0dbcb2b914e434eb"></a>
## `drwav_init_file_ex_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_ex_w ( drwav * pWav , const wchar_t * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_ex_w`](../audio.lm2#L3642):**

```lm2
audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5501) · [Адаптер LMX: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624)

Источник: [dr_wav.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1250) · [Адаптер LMX: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1250 (dr_wav: drwav_init_file_ex_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1250) · [Адаптер LMX: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624)


<a id="method-capi_ae6952e90e5b4c19"></a>
## `drwav_init_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_w ( drwav * pWav , const wchar_t * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_w`](../audio.lm2#L3675):**

```lm2
audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5496) · [Адаптер LMX: audio.lm2:3665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3665)

Источник: [dr_wav.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1249) · [Адаптер LMX: audio.lm2:3665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3665)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1249 (dr_wav: drwav_init_file_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1249) · [Адаптер LMX: audio.lm2:3665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3665)


<a id="method-capi_2f4312725931e61f"></a>
## `drwav_init_file_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata ( drwav * pWav , const char * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_with_metadata`](../audio.lm2#L3480):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5513) · [Адаптер LMX: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467)

Источник: [dr_wav.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1251) · [Адаптер LMX: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1251 (dr_wav: drwav_init_file_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1251) · [Адаптер LMX: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467)


<a id="method-capi_bc9efb2203fd2538"></a>
## `drwav_init_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata_w ( drwav * pWav , const wchar_t * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_with_metadata_w`](../audio.lm2#L3660):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5525) · [Адаптер LMX: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647)

Источник: [dr_wav.h:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1252) · [Адаптер LMX: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1252 (dr_wav: drwav_init_file_with_metadata_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1252) · [Адаптер LMX: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647)


<a id="method-capi_db60c6ab041f16ff"></a>
## `drwav_init_file_write`

Помощник для инициализации волнового файла для записи с помощью stdio.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write`](../audio.lm2#L3556):**

```lm2
audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

</details>

**Реализация в заголовке:** [dr_wav.h:5581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5581) · [Адаптер LMX: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3542)

Источник: [dr_wav.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1255) · [Адаптер LMX: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3542) · [dr_wav.h:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1262) · [Адаптер LMX: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3542)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1262 (dr_wav: drwav_init_file_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1262) · [Адаптер LMX: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3542)


<a id="method-capi_ac9ae8dcf2e64baf"></a>
## `drwav_init_file_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential`](../audio.lm2#L3537):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5586) · [Адаптер LMX: audio.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3521)

Источник: [dr_wav.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1263) · [Адаптер LMX: audio.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3521)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1263 (dr_wav: drwav_init_file_write_sequential)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1263) · [Адаптер LMX: audio.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3521)


<a id="method-capi_12e57dc248a5d080"></a>
## `drwav_init_file_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_pcm_frames`](../audio.lm2#L3517):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5591) · [Адаптер LMX: audio.lm2:3501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3501)

Источник: [dr_wav.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1264) · [Адаптер LMX: audio.lm2:3501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3501)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1264 (dr_wav: drwav_init_file_write_sequential_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1264) · [Адаптер LMX: audio.lm2:3501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3501)


<a id="method-capi_1d82ea451ad3ce6c"></a>
## `drwav_init_file_write_sequential_pcm_frames_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_pcm_frames_w`](../audio.lm2#L3696):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5611) · [Адаптер LMX: audio.lm2:3680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3680)

Источник: [dr_wav.h:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1267) · [Адаптер LMX: audio.lm2:3680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3680)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1267 (dr_wav: drwav_init_file_write_sequential_pcm_frames_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1267) · [Адаптер LMX: audio.lm2:3680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3680)


<a id="method-capi_25c77a1b7346429d"></a>
## `drwav_init_file_write_sequential_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_sequential_w`](../audio.lm2#L3716):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5606) · [Адаптер LMX: audio.lm2:3700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3700)

Источник: [dr_wav.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1266) · [Адаптер LMX: audio.lm2:3700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3700)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1266 (dr_wav: drwav_init_file_write_sequential_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1266) · [Адаптер LMX: audio.lm2:3700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3700)


<a id="method-capi_0b03cdc1bd25015b"></a>
## `drwav_init_file_write_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_file_write_w`](../audio.lm2#L3734):**

```lm2
audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5601) · [Адаптер LMX: audio.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3721)

Источник: [dr_wav.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1265) · [Адаптер LMX: audio.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3721)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1265 (dr_wav: drwav_init_file_write_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1265) · [Адаптер LMX: audio.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3721)


<a id="method-capi_6ed06742887fccb8"></a>
## `drwav_init_memory`

Помощник для инициализации loader из заранее выделенного buffer memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `data` | `const: @` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory ( drwav * pWav , const void * data , size_t dataSize , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory`](../audio.lm2#L3619):**

```lm2
audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drwav.

buffer должен содержать содержимое всего волнового файла, а не только данные выборки.

</details>

**Реализация в заголовке:** [dr_wav.h:5759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5759) · [Адаптер LMX: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606)

Источник: [dr_wav.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1270) · [Адаптер LMX: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606) · [dr_wav.h:1278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1278) · [Адаптер LMX: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1278 (dr_wav: drwav_init_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1278) · [Адаптер LMX: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606)


<a id="method-capi_9bb5d557a237e455"></a>
## `drwav_init_memory_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `data` | `const: @` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `onChunk` | `drwav_chunk_proc` | Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера. † |
| `pChunkUserData` | `@` | Контекст приложения, передаваемый обработчику перечисления блоков. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_ex ( drwav * pWav , const void * data , size_t dataSize , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_ex`](../audio.lm2#L3581):**

```lm2
audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5764) · [Адаптер LMX: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561)

Источник: [dr_wav.h:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1279) · [Адаптер LMX: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1279 (dr_wav: drwav_init_memory_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1279) · [Адаптер LMX: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561)


<a id="method-capi_f3e6635e89d45395"></a>
## `drwav_init_memory_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `data` | `const: @` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `flags` | `drwav_uint32` | Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_with_metadata ( drwav * pWav , const void * data , size_t dataSize , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_with_metadata`](../audio.lm2#L3601):**

```lm2
audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5781) · [Адаптер LMX: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586)

Источник: [dr_wav.h:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1280) · [Адаптер LMX: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1280 (dr_wav: drwav_init_memory_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1280) · [Адаптер LMX: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586)


<a id="method-capi_f98514bfe0f9373f"></a>
## `drwav_init_memory_write`

Помощник для инициализации модуля записи, который выводит данные в buffer memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `ppData` | `@@` | Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free. † |
| `pDataSize` | `@size_t` | Принимает текущий размер буфера закодированного выходного файла в байтах. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write`](../audio.lm2#L4362):**

```lm2
audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dr_wav будет управлять выделением memory, однако освобождать данные с помощью drwav_free() должен вызывающий абонент.

buffer останется выделенным даже после вызова drwav_uninit(). buffer не следует считать действительным до тех пор, пока не будет вызван drwav_uninit().

</details>

**Реализация в заголовке:** [dr_wav.h:5821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5821) · [Адаптер LMX: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4345)

Источник: [dr_wav.h:1282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1282) · [Адаптер LMX: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4345) · [dr_wav.h:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1290) · [Адаптер LMX: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4345) · [dr_wav.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1287) · [Адаптер LMX: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4345)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1290 (dr_wav: drwav_init_memory_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1290) · [Адаптер LMX: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4345)

<a id="scenario-more_systems_wav_memory"></a>
**Записать и прочитать четыре отсчёта WAV**

Создадим монофонический WAV в памяти: 8000 отсчётов в секунду, по 16 бит на отсчёт. Закрытие записи завершает заголовок контейнера.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_dr_wav.lm2"

MoreSystemsWavMemory:
    return: int
    run:
        audio\dr_wav\drwav: writer
        audio\dr_wav\drwav: reader
        DrWavNative\Format: format
        format\container := DrWavNative\drwav_container_riff()
        format\format := DrWavNative\DR_WAVE_FORMAT_PCM()
        format\channels := 1
        format\sampleRate := 8000
        format\bitsPerSample := 16
        []short: samples := [-1000 0 1000 2000]
        [4]short: restored
        @: bytes := 0
        size_t: size := 0
        Standard\assert(audio\dr_wav\drwav_init_memory_write(@writer @bytes @size @format 0))
        Standard\assert(audio\dr_wav\drwav_write_pcm_frames(@writer 4 @samples[0]) = 4)
        Standard\assert(audio\dr_wav\drwav_uninit(@writer) = DrWavNative\DRWAV_SUCCESS())
        Standard\assert(audio\dr_wav\drwav_init_memory(@reader bytes size 0))
        Standard\assert(reader\channels = 1 && reader\sampleRate = 8000 && reader\totalPCMFrameCount = 4)
        Standard\assert(audio\dr_wav\drwav_read_pcm_frames_s16(@reader 4 @restored[0]) = 4)
        Standard\assert(Standard\memcmp(@samples[0] @restored[0] 8) = 0)
        Standard\assert(audio\dr_wav\drwav_uninit(@reader) = DrWavNative\DRWAV_SUCCESS())
        audio\dr_wav\drwav_free(bytes 0)
        Standard\puts("WAV: 8000 Hz mono, 4 samples preserved")
        return: 0
```

Читатель видит один канал и четыре отсчёта; значения −1000, 0, 1000 и 2000 сохраняются точно. Контекст и буфер освобождаются отдельно.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_73d71d2acb2d9525"></a>
## `drwav_init_memory_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `ppData` | `@@` | Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free. † |
| `pDataSize` | `@size_t` | Принимает текущий размер буфера закодированного выходного файла в байтах. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write_sequential`](../audio.lm2#L4340):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5826) · [Адаптер LMX: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4321)

Источник: [dr_wav.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1291) · [Адаптер LMX: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4321) · [dr_wav.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1287) · [Адаптер LMX: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4321)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1291 (dr_wav: drwav_init_memory_write_sequential)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1291) · [Адаптер LMX: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4321)


<a id="method-capi_7ab3db6729362b0e"></a>
## `drwav_init_memory_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `ppData` | `@@` | Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free. † |
| `pDataSize` | `@size_t` | Принимает текущий размер буфера закодированного выходного файла в байтах. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential_pcm_frames ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_memory_write_sequential_pcm_frames`](../audio.lm2#L4317):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:5831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5831) · [Адаптер LMX: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4298)

Источник: [dr_wav.h:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1292) · [Адаптер LMX: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4298) · [dr_wav.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1287) · [Адаптер LMX: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4298)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1292 (dr_wav: drwav_init_memory_write_sequential_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1292) · [Адаптер LMX: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4298)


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
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_with_metadata ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_with_metadata`](../audio.lm2#L3791):**

```lm2
audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4033) · [Адаптер LMX: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770)

Источник: [dr_wav.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:998 (dr_wav: drwav_init_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770)


<a id="method-capi_1f882198d69d8dd6"></a>
## `drwav_init_write`

Инициализирует предварительно выделенный object drwav для записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write`](../audio.lm2#L4267):**

```lm2
audio\dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

onWrite               [in]           function, вызываемая при необходимости записи данных.
onSeek                [in]           function, вызываемая при необходимости перемещения позиции записи.
pUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onWrite и onSeek.
метаданные, numMetadata [in, необязательно] array object метаданных, которые следует записать в файл. array не редактируется. Вы несете ответственность за эту memory метаданных, и она должна оставаться актуальной до тех пор, пока не будет вызван drwav_uninit().

Возвращает true в случае успеха; ложь в противном случае.

Закройте средство записи с помощью drwav_uninit().

Это function самого низкого уровня для инициализации файла WAV. Вы также можете использовать drwav_init_file_write() и drwav_init_memory_write(), чтобы открыть stream из файла или из блока memory соответственно.

Если общее количество выборок известно, вы можете использовать drwav_init_write_sequential(). Это позволяет избежать необходимости для dr_wav выполнять этап постобработки для сохранения общего количества выборок и размера фрагмента данных, который требует обратного поиска.

См. также: drwav_init_file_write(), drwav_init_memory_write(), drwav_uninit()

</details>

**Реализация в заголовке:** [dr_wav.h:4778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4778) · [Адаптер LMX: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4247)

Источник: [dr_wav.h:1000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1000) · [Адаптер LMX: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4247) · [dr_wav.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1020) · [Адаптер LMX: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4247)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1020 (dr_wav: drwav_init_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1020) · [Адаптер LMX: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4247)


<a id="method-capi_4a9606290c578405"></a>
## `drwav_init_write_sequential`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalSampleCount` | `drwav_uint64` | Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_sequential`](../audio.lm2#L4213):**

```lm2
audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:4787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4787) · [Адаптер LMX: audio.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4194)

Источник: [dr_wav.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1021) · [Адаптер LMX: audio.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4194)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1021 (dr_wav: drwav_init_write_sequential)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1021) · [Адаптер LMX: audio.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4194)


<a id="method-capi_5d348bbd54e12a2c"></a>
## `drwav_init_write_sequential_pcm_frames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalPCMFrameCount` | `drwav_uint64` | Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential_pcm_frames ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_sequential_pcm_frames`](../audio.lm2#L4190):**

```lm2
audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:4796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4796) · [Адаптер LMX: audio.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4171)

Источник: [dr_wav.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1022) · [Адаптер LMX: audio.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4171)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1022 (dr_wav: drwav_init_write_sequential_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1022) · [Адаптер LMX: audio.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4171)


<a id="method-capi_645be2f8bc53cf30"></a>
## `drwav_init_write_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `onWrite` | `drwav_write_proc` | Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов. † |
| `onSeek` | `drwav_seek_proc` | Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |
| `pMetadata` | `@drwav_metadata` | Массив дополнительных метаданных контейнера для записи или учёта при оценке размера. † |
| `metadataCount` | `drwav_uint32` | Число записей метаданных в массиве pMetadata. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_with_metadata ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_init_write_with_metadata`](../audio.lm2#L4242):**

```lm2
audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
```

**Реализация в заголовке:** [dr_wav.h:4805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4805) · [Адаптер LMX: audio.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4218)

Источник: [dr_wav.h:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1023) · [Адаптер LMX: audio.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4218)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1023 (dr_wav: drwav_init_write_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1023) · [Адаптер LMX: audio.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4218)


<a id="method-capi_d109876f7a7ed32f"></a>
## `drwav_mulaw_to_f32`

function низкого уровня для преобразования выборок U-law в выборки IEEE 32-bit с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Место для результата операции. † |
| `pIn` | `const: @drwav_uint8` | Входной массив отсчётов, закодированных по мю-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_mulaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_mulaw_to_f32`](../audio.lm2#L4457):**

```lm2
audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7702) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

Источник: [dr_wav.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1197) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1197 (dr_wav: drwav_mulaw_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1197) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)


<a id="method-capi_76893a747d24d299"></a>
## `drwav_mulaw_to_s16`

function низкого уровня для преобразования выборок U-law в подписанные 16-битные выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив отсчётов, закодированных по мю-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_mulaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_mulaw_to_s16`](../audio.lm2#L4068):**

```lm2
audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7266) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

Источник: [dr_wav.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1161) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1162) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1162 (dr_wav: drwav_mulaw_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1162) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)


<a id="method-capi_aa01665184b3d8e7"></a>
## `drwav_mulaw_to_s32`

function низкого уровня для преобразования выборок U-law в подписанные 32-битные выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив отсчётов, закодированных по мю-закону для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_mulaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_mulaw_to_s32`](../audio.lm2#L4149):**

```lm2
audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8150) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

Источник: [dr_wav.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1231) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1232) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1232 (dr_wav: drwav_mulaw_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1232) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)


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
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_and_read_pcm_frames_f32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_f32`](../audio.lm2#L3365):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8332) · [Адаптер LMX: audio.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3343)

Источник: [dr_wav.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1302) · [Адаптер LMX: audio.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3343)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1302 (dr_wav: drwav_open_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1302) · [Адаптер LMX: audio.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3343)


<a id="method-capi_77ff4621b798a080"></a>
## `drwav_open_and_read_pcm_frames_s16`

Открывает и читает весь WAV-файл за одну операцию.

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
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_and_read_pcm_frames_s16 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_s16`](../audio.lm2#L3392):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

</details>

**Реализация в заголовке:** [dr_wav.h:8311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8311) · [Адаптер LMX: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3369)

Источник: [dr_wav.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1296) · [Адаптер LMX: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3369) · [dr_wav.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1301) · [Адаптер LMX: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3369)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1301 (dr_wav: drwav_open_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1301) · [Адаптер LMX: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3369)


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
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_and_read_pcm_frames_s32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_and_read_pcm_frames_s32`](../audio.lm2#L3339):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8353) · [Адаптер LMX: audio.lm2:3317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3317)

Источник: [dr_wav.h:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1303) · [Адаптер LMX: audio.lm2:3317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3317)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1303 (dr_wav: drwav_open_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1303) · [Адаптер LMX: audio.lm2:3317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3317)


<a id="method-capi_f35251402823d34b"></a>
## `drwav_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_f32`](../audio.lm2#L3195):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8396) · [Адаптер LMX: audio.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3181)

Источник: [dr_wav.h:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1311) · [Адаптер LMX: audio.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3181)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1311 (dr_wav: drwav_open_file_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1311) · [Адаптер LMX: audio.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3181)


<a id="method-capi_ca17a62c788ce4c2"></a>
## `drwav_open_file_and_read_pcm_frames_f32_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_f32_w`](../audio.lm2#L3312):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8461) · [Адаптер LMX: audio.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3298)

Источник: [dr_wav.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1314) · [Адаптер LMX: audio.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3298)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1314 (dr_wav: drwav_open_file_and_read_pcm_frames_f32_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1314) · [Адаптер LMX: audio.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3298)


<a id="method-capi_74821280f041fba7"></a>
## `drwav_open_file_and_read_pcm_frames_s16`

Открывает и декодирует весь WAV-файл за одну операцию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s16`](../audio.lm2#L3177):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

</details>

**Реализация в заголовке:** [dr_wav.h:8375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8375) · [Адаптер LMX: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162)

Источник: [dr_wav.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1305) · [Адаптер LMX: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162) · [dr_wav.h:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1310) · [Адаптер LMX: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1310 (dr_wav: drwav_open_file_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1310) · [Адаптер LMX: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162)


<a id="method-capi_c1af2b5ae0c356ca"></a>
## `drwav_open_file_and_read_pcm_frames_s16_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s16_w`](../audio.lm2#L3294):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8440) · [Адаптер LMX: audio.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3280)

Источник: [dr_wav.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1313) · [Адаптер LMX: audio.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3280)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1313 (dr_wav: drwav_open_file_and_read_pcm_frames_s16_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1313) · [Адаптер LMX: audio.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3280)


<a id="method-capi_6052c3db8740cc7b"></a>
## `drwav_open_file_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s32`](../audio.lm2#L3158):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8417) · [Адаптер LMX: audio.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3144)

Источник: [dr_wav.h:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1312) · [Адаптер LMX: audio.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3144)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1312 (dr_wav: drwav_open_file_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1312) · [Адаптер LMX: audio.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3144)


<a id="method-capi_eed503c64fe737a3"></a>
## `drwav_open_file_and_read_pcm_frames_s32_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @wchar_t` | Путь к звуковому файлу в виде строки из широких символов. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_file_and_read_pcm_frames_s32_w`](../audio.lm2#L3276):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8482) · [Адаптер LMX: audio.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3262)

Источник: [dr_wav.h:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1315) · [Адаптер LMX: audio.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3262)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1315 (dr_wav: drwav_open_file_and_read_pcm_frames_s32_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1315) · [Адаптер LMX: audio.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3262)


<a id="method-capi_0c84cea94cae767c"></a>
## `drwav_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@float`.

```c
DRWAV_API float * drwav_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L3237):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8526) · [Адаптер LMX: audio.lm2:3221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3221)

Источник: [dr_wav.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1323) · [Адаптер LMX: audio.lm2:3221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3221)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1323 (dr_wav: drwav_open_memory_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1323) · [Адаптер LMX: audio.lm2:3221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3221)


<a id="method-capi_117d7d0a27773e19"></a>
## `drwav_open_memory_and_read_pcm_frames_s16`

Открывает и декодирует весь WAV-файл из блока memory за одну операцию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int16 *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L3217):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

</details>

**Реализация в заголовке:** [dr_wav.h:8505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8505) · [Адаптер LMX: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3200)

Источник: [dr_wav.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1317) · [Адаптер LMX: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3200) · [dr_wav.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1322) · [Адаптер LMX: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3200)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1322 (dr_wav: drwav_open_memory_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1322) · [Адаптер LMX: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3200)


<a id="method-capi_913fb1d9b85f4ca0"></a>
## `drwav_open_memory_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channelsOut` | `@uint` | Принимает число каналов декодированного звука. † |
| `sampleRateOut` | `@uint` | Принимает частоту дискретизации звука в герцах. † |
| `totalFrameCountOut` | `@drwav_uint64` | Принимает число PCM-кадров в возвращённом буфере декодированного звука. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Подготовленные настройки обработчиков выделения памяти кодека WAV, передаваемые операции. † |

**Тип результата LMX:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drwav_int32 *`.

**Форма вызова [`drwav_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L3257):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_wav.h:8547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8547) · [Адаптер LMX: audio.lm2:3241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3241)

Источник: [dr_wav.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1324) · [Адаптер LMX: audio.lm2:3241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3241)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1324 (dr_wav: drwav_open_memory_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1324) · [Адаптер LMX: audio.lm2:3241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3241)


<a id="method-capi_3a67d69966095e3f"></a>
## `drwav_read_pcm_frames`

Считывает указанное количество frame PCM из файла WAV.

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

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames`](../audio.lm2#L3881):**

```lm2
audio\dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выходные данные будут иметь внутренний format файла, преобразованный в собственный byte order. Используйте drwav_read_pcm_frames_s16/f32/s32() для чтения данных в определенном format.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла или вы запросили больше frame PCM, чем может поместиться в output buffer.

Эта function будет работать только в том случае, если выборочные данные имеют фиксированный размер и несжаты. Если вы используете сжатый format, рассмотрите возможность использования drwav_read_raw() или drwav_read_pcm_frames_s16/s32/f32().

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

</details>

**Реализация в заголовке:** [dr_wav.h:6067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6067) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)

Источник: [dr_wav.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1072) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869) · [dr_wav.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1086 (dr_wav: drwav_read_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)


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

**Форма вызова [`drwav_read_pcm_frames_be`](../audio.lm2#L3890):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6051) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)

Источник: [dr_wav.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1088) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1088 (dr_wav: drwav_read_pcm_frames_be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1088) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)


<a id="method-capi_22fbebefbef5e9eb"></a>
## `drwav_read_pcm_frames_f32`

Считывает фрагмент аудиоданных и преобразует его в образцы с плавающей запятой IEEE 32-bit.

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

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_f32`](../audio.lm2#L3986):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

</details>

**Реализация в заголовке:** [dr_wav.h:7566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7566) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)

Источник: [dr_wav.h:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1165) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974) · [dr_wav.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1174) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1174 (dr_wav: drwav_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1174) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)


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

**Форма вызова [`drwav_read_pcm_frames_f32be`](../audio.lm2#L3995):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7614) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)

Источник: [dr_wav.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1176 (dr_wav: drwav_read_pcm_frames_f32be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)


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

**Форма вызова [`drwav_read_pcm_frames_f32le`](../audio.lm2#L4004):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:7604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7604) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)

Источник: [dr_wav.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1175) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1175 (dr_wav: drwav_read_pcm_frames_f32le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1175) · [Адаптер LMX: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3974)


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

**Форма вызова [`drwav_read_pcm_frames_le`](../audio.lm2#L3899):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6009) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)

Источник: [dr_wav.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1087) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1087 (dr_wav: drwav_read_pcm_frames_le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1087) · [Адаптер LMX: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3869)


<a id="method-capi_320367d21209cd34"></a>
## `drwav_read_pcm_frames_s16`

Считывает фрагмент аудиоданных и преобразует его в подписанные 16-битные сэмплы PCM.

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

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s16`](../audio.lm2#L3916):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

</details>

**Реализация в заголовке:** [dr_wav.h:7121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7121) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)

Источник: [dr_wav.h:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1130) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904) · [dr_wav.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1139) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1139 (dr_wav: drwav_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1139) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)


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

**Форма вызова [`drwav_read_pcm_frames_s16be`](../audio.lm2#L3925):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:7173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7173) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)

Источник: [dr_wav.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1141) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1141 (dr_wav: drwav_read_pcm_frames_s16be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1141) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)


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

**Форма вызова [`drwav_read_pcm_frames_s16le`](../audio.lm2#L3934):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:7163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7163) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)

Источник: [dr_wav.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1140) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1140 (dr_wav: drwav_read_pcm_frames_s16le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1140) · [Адаптер LMX: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3904)


<a id="method-capi_9752ad971985c899"></a>
## `drwav_read_pcm_frames_s32`

Считывает фрагмент аудиоданных и преобразует его в подписанные 32-битные семплы PCM.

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

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_read_pcm_frames_s32`](../audio.lm2#L3951):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных frame PCM.

Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

</details>

**Реализация в заголовке:** [dr_wav.h:8005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8005) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)

Источник: [dr_wav.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1200) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939) · [dr_wav.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1209) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1209 (dr_wav: drwav_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1209) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)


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

**Форма вызова [`drwav_read_pcm_frames_s32be`](../audio.lm2#L3960):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:8053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8053) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)

Источник: [dr_wav.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1211) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1211 (dr_wav: drwav_read_pcm_frames_s32be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1211) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)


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

**Форма вызова [`drwav_read_pcm_frames_s32le`](../audio.lm2#L3969):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
```

**Реализация в заголовке:** [dr_wav.h:8043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8043) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)

Источник: [dr_wav.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1210) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1210 (dr_wav: drwav_read_pcm_frames_s32le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1210) · [Адаптер LMX: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3939)


<a id="method-capi_9fc407beecafe0c6"></a>
## `drwav_read_raw`

Считывает необработанные аудиоданные.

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

**Нативный результат:** `size_t`.

**Форма вызова [`drwav_read_raw`](../audio.lm2#L4393):**

```lm2
audio\dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это function самого низкого уровня для чтения аудиоданных. Он просто считывает заданное количество byte необработанных данных внутренней выборки.

Рассмотрите возможность использования drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() или drwav_read_pcm_frames_f32() для чтения выборочных данных в согласованном format.

pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

Возвращает количество фактически прочитанных byte.

</details>

**Реализация в заголовке:** [dr_wav.h:5943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5943) · [Адаптер LMX: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4382)

Источник: [dr_wav.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1057) · [Адаптер LMX: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4382) · [dr_wav.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1070) · [Адаптер LMX: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4382) · [dr_wav.h:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1066) · [Адаптер LMX: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4382)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1070 (dr_wav: drwav_read_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1070) · [Адаптер LMX: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4382)


<a id="method-capi_ce6ed1c6f5da1a71"></a>
## `drwav_s16_to_f32`

function низкого уровня для преобразования signed 16-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const: @drwav_int16` | Входной массив знаковых 16-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s16_to_f32 ( float * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s16_to_f32`](../audio.lm2#L4421):**

```lm2
audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7638) · [Адаптер LMX: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412)

Источник: [dr_wav.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1181) · [Адаптер LMX: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412) · [dr_wav.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1182 (dr_wav: drwav_s16_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412)


<a id="method-capi_ff26cbd7a1b69c77"></a>
## `drwav_s16_to_s32`

function низкого уровня для преобразования signed 16-битных выборок PCM в подписанные 32-битовые выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_int16` | Входной массив знаковых 16-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s16_to_s32 ( drwav_int32 * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s16_to_s32`](../audio.lm2#L4127):**

```lm2
audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8077) · [Адаптер LMX: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118)

Источник: [dr_wav.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1216) · [Адаптер LMX: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118) · [dr_wav.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1217) · [Адаптер LMX: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1217 (dr_wav: drwav_s16_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1217) · [Адаптер LMX: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118)


<a id="method-capi_d58252c9ef3ae40e"></a>
## `drwav_s24_to_f32`

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы IEEE 32-bit с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const: @drwav_uint8` | Входной массив упакованных знаковых 24-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s24_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s24_to_f32`](../audio.lm2#L4466):**

```lm2
audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7651) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

Источник: [dr_wav.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1184) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1185 (dr_wav: drwav_s24_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)


<a id="method-capi_9ad4e033e44ef42a"></a>
## `drwav_s24_to_s16`

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 16-bit PCM со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив упакованных знаковых 24-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s24_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s24_to_s16`](../audio.lm2#L4077):**

```lm2
audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7205) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

Источник: [dr_wav.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1146) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1147) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1147 (dr_wav: drwav_s24_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1147) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)


<a id="method-capi_bd1512e94bf85461"></a>
## `drwav_s24_to_s32`

function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 32-bit PCM со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив упакованных знаковых 24-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s24_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s24_to_s32`](../audio.lm2#L4158):**

```lm2
audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8090) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

Источник: [dr_wav.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1219) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1220 (dr_wav: drwav_s24_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)


<a id="method-capi_5455c8aeab8280ee"></a>
## `drwav_s32_to_f32`

function низкого уровня для преобразования signed 32-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const: @drwav_int32` | Входной массив знаковых 32-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s32_to_f32 ( float * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s32_to_f32`](../audio.lm2#L4435):**

```lm2
audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7664) · [Адаптер LMX: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426)

Источник: [dr_wav.h:1187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1187) · [Адаптер LMX: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426) · [dr_wav.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1188 (dr_wav: drwav_s32_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426)


<a id="method-capi_10f3c5c600bbb7b1"></a>
## `drwav_s32_to_s16`

function низкого уровня для преобразования signed 32-битных выборок PCM в подписанные 16-битовые выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_int32` | Входной массив знаковых 32-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_s32_to_s16 ( drwav_int16 * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_s32_to_s16`](../audio.lm2#L4046):**

```lm2
audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7213) · [Адаптер LMX: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037)

Источник: [dr_wav.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1149) · [Адаптер LMX: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037) · [dr_wav.h:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1150) · [Адаптер LMX: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1150 (dr_wav: drwav_s32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1150) · [Адаптер LMX: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037)


<a id="method-capi_820ca0f0465b43c5"></a>
## `drwav_seek_to_pcm_frame`

Ищет заданный frame PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `targetFrameIndex` | `drwav_uint64` | Индекс PCM-кадра, к которому нужно перейти, считая от начала аудиопотока. † |

**Тип результата LMX:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_seek_to_pcm_frame ( drwav * pWav , drwav_uint64 targetFrameIndex )
```

**Нативный результат:** `drwav_bool32`.

**Форма вызова [`drwav_seek_to_pcm_frame`](../audio.lm2#L3829):**

```lm2
audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает true в случае успеха; ложь в противном случае.

</details>

**Реализация в заголовке:** [dr_wav.h:6144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6144) · [Адаптер LMX: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820)

Источник: [dr_wav.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1090) · [Адаптер LMX: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820) · [dr_wav.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1095 (dr_wav: drwav_seek_to_pcm_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820)


<a id="method-capi_4871cdaee08a9380"></a>
## `drwav_take_ownership_of_metadata`

Возьмите на себя ответственность за object метаданных, которые были выделены с помощью одного из вызовов function init_with_metadata(). function init_with_metdata выполняют выделение одной heap для этих метаданных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |

**Тип результата LMX:** `@drwav_metadata`.

```c
DRWAV_API drwav_metadata * drwav_take_ownership_of_metadata ( drwav * pWav )
```

**Нативный результат:** `drwav_metadata *`.

**Форма вызова [`drwav_take_ownership_of_metadata`](../audio.lm2#L4581):**

```lm2
audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Полезно, если вы хотите, чтобы данные сохранялись после срока существования object drwav.

Вы должны освободить данные, возвращаемые этой function, с помощью drwav_free().

</details>

**Реализация в заголовке:** [dr_wav.h:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4042) · [Адаптер LMX: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574)

Источник: [dr_wav.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1040) · [Адаптер LMX: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574) · [dr_wav.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1047 (dr_wav: drwav_take_ownership_of_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574)


<a id="method-capi_e05e581e04562fc8"></a>
## `drwav_target_write_size_bytes`

Служебная function для определения целевого размера всех записываемых данных (включая все заголовки и фрагменты).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFormat` | `const: @drwav_data_format` | Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта. † |
| `totalFrameCount` | `drwav_uint64` | Число PCM-кадров, для которых оценивается размер звуковых данных вместе с блоками контейнера. † |
| `pMetadata` | `@drwav_metadata` | Массив дополнительных метаданных контейнера для записи или учёта при оценке размера. † |
| `metadataCount` | `drwav_uint32` | Число записей метаданных в массиве pMetadata. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_target_write_size_bytes ( const drwav_data_format * pFormat , drwav_uint64 totalFrameCount , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_target_write_size_bytes`](../audio.lm2#L3426):**

```lm2
audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
```

<a id="worked-capi_e05e581e04562fc8"></a>
**Пример на LMX · `drwav_target_write_size_bytes`**

Соберём входные данные для `drwav_target_write_size_bytes` в одном описании метода.

```lm2
ReadDrwavTargetWriteSizeBytes:
    const: @audio\dr_wav\drwav_data_format: pFormat
    audio\dr_wav\drwav_uint64: totalFrameCount
    @audio\dr_wav\drwav_metadata: pMetadata
    audio\dr_wav\drwav_uint32: metadataCount
    return: audio\dr_wav\drwav_uint64
    run:
        return: audio\dr_wav\drwav_target_write_size_bytes(pFormat totalFrameCount pMetadata metadataCount)
```

При вызове `run` получим значение типа `drwav_uint64`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает целевой размер в byte.

argument метаданных может быть NULL, что означает отсутствие метаданных.

Полезно, если приложению необходимо знать размер для выделения.

В настоящее время поддерживается запись только в фрагмент RIFF и один фрагмент данных.

См. также: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

</details>

**Реализация в заголовке:** [dr_wav.h:4818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4818) · [Адаптер LMX: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3410)

Источник: [dr_wav.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3410) · [dr_wav.h:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1038) · [Адаптер LMX: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3410)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1038 (dr_wav: drwav_target_write_size_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1038) · [Адаптер LMX: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3410)


<a id="method-capi_f698380d4dca2a05"></a>
## `drwav_u8_to_f32`

function низкого уровня для преобразования unsigned выборок 8-bit PCM в выборки с плавающей запятой IEEE 32-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@float` | Целевой массив для записи преобразованных 32-битных отсчётов с плавающей точкой. † |
| `pIn` | `const: @drwav_uint8` | Входной массив беззнаковых 8-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_u8_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_u8_to_f32`](../audio.lm2#L4474):**

```lm2
audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7625) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

Источник: [dr_wav.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1178) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1179 (dr_wav: drwav_u8_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)


<a id="method-capi_409274b761970e24"></a>
## `drwav_u8_to_s16`

function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 16-битовые выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int16` | Целевой массив для записи преобразованных знаковых 16-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив беззнаковых 8-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_u8_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_u8_to_s16`](../audio.lm2#L4085):**

```lm2
audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:7184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7184) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

Источник: [dr_wav.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1143) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1144) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1144 (dr_wav: drwav_u8_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1144) · [Адаптер LMX: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)


<a id="method-capi_678a7efe1fc214b3"></a>
## `drwav_u8_to_s32`

function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 32-битовые выборки PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut` | `@drwav_int32` | Целевой массив для записи преобразованных знаковых 32-битных PCM-отсчётов. † |
| `pIn` | `const: @drwav_uint8` | Входной массив беззнаковых 8-битных PCM-отсчётов для преобразования. † |
| `sampleCount` | `size_t` | Число преобразуемых отдельных отсчётов; это не число многоканальных кадров. † |

```c
DRWAV_API void drwav_u8_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_u8_to_s32`](../audio.lm2#L4166):**

```lm2
audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
```

**Реализация в заголовке:** [dr_wav.h:8064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8064) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

Источник: [dr_wav.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1213) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1214) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1214 (dr_wav: drwav_u8_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1214) · [Адаптер LMX: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)


<a id="method-capi_ca3865903a08d756"></a>
## `drwav_uninit`

Деинициализирует данный object drwav.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |

**Тип результата LMX:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_uninit ( drwav * pWav )
```

**Нативный результат:** `drwav_result`.

**Форма вызова [`drwav_uninit`](../audio.lm2#L4570):**

```lm2
audio\dr_wav\drwav_uninit(input_pWav)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используйте это только для object, инициализированных с помощью function drwav_init*() (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

</details>

**Реализация в заголовке:** [dr_wav.h:5903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5903) · [Адаптер LMX: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564)

Источник: [dr_wav.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564) · [dr_wav.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1054) · [Адаптер LMX: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1054 (dr_wav: drwav_uninit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1054) · [Адаптер LMX: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564)


<a id="method-capi_4fc665aa28ce59d9"></a>
## `drwav_version`

flag для передачи в drwav_init_ex() и т. д.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@drwav_uint32` | Принимает основной номер в версии библиотеки dr_wav. † |
| `pMinor` | `@drwav_uint32` | Принимает дополнительный номер в версии библиотеки dr_wav. † |
| `pRevision` | `@drwav_uint32` | Принимает исправляющий номер в версии библиотеки dr_wav. † |

```c
DRWAV_API void drwav_version ( drwav_uint32 * pMajor , drwav_uint32 * pMinor , drwav_uint32 * pRevision )
```

**Нативный результат:** `void`.

**Форма вызова [`drwav_version`](../audio.lm2#L4595):**

```lm2
audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
```

**Реализация в заголовке:** [dr_wav.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1492) · [Адаптер LMX: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586)

Источник: [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586) · [dr_wav.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:294 (dr_wav: drwav_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586)


<a id="method-capi_79e3a0ca719132df"></a>
## `drwav_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
DRWAV_API const char * drwav_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drwav_version_string`](../audio.lm2#L4483):**

```lm2
audio\dr_wav\drwav_version_string()
```

**Реализация в заголовке:** [dr_wav.h:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1507) · [Адаптер LMX: audio.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4478)

Источник: [dr_wav.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-295) · [Адаптер LMX: audio.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4478)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:295 (dr_wav: drwav_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-295) · [Адаптер LMX: audio.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4478)


<a id="method-capi_0e5eff81e939f0e6"></a>
## `drwav_write_pcm_frames`

Записывает frame PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToWrite` | `drwav_uint64` | Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала. † |
| `pData` | `const: @` | Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames`](../audio.lm2#L3846):**

```lm2
audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает количество записанных frame PCM.

Входные образцы должны быть в byte order с прямым byte order. В архитектурах с прямым byte order входные данные будут преобразованы в формат с прямым byte order. Используйте drwav_write_raw() для записи необработанных аудиоданных без выполнения какого-либо преобразования.

</details>

**Реализация в заголовке:** [dr_wav.h:6413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6413) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)

Источник: [dr_wav.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1115) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834) · [dr_wav.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1123) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1123 (dr_wav: drwav_write_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1123) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)


<a id="method-capi_938b48c63c9d3c39"></a>
## `drwav_write_pcm_frames_be`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToWrite` | `drwav_uint64` | Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала. † |
| `pData` | `const: @` | Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames_be`](../audio.lm2#L3855):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
```

**Реализация в заголовке:** [dr_wav.h:6354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6354) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)

Источник: [dr_wav.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1125) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1125 (dr_wav: drwav_write_pcm_frames_be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1125) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)


<a id="method-capi_1ca2b78155888432"></a>
## `drwav_write_pcm_frames_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `framesToWrite` | `drwav_uint64` | Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала. † |
| `pData` | `const: @` | Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи. † |

**Тип результата LMX:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Нативный результат:** `drwav_uint64`.

**Форма вызова [`drwav_write_pcm_frames_le`](../audio.lm2#L3864):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
```

**Реализация в заголовке:** [dr_wav.h:6316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6316) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)

Источник: [dr_wav.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1124) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1124 (dr_wav: drwav_write_pcm_frames_le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1124) · [Адаптер LMX: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3834)


<a id="method-capi_235f8ad2d7519af8"></a>
## `drwav_write_raw`

Записывает необработанные аудиоданные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWav` | `@drwav` | Состояние декодера или записи аудиофайла WAV. † |
| `bytesToWrite` | `size_t` | Число байтов звуковых данных, переданных для записи без преобразования. † |
| `pData` | `const: @` | Байты звуковых данных, добавляемые в выходной блок звука без преобразования. † |

**Тип результата LMX:** `size_t`.

```c
DRWAV_API size_t drwav_write_raw ( drwav * pWav , size_t bytesToWrite , const void * pData )
```

**Нативный результат:** `size_t`.

**Форма вызова [`drwav_write_raw`](../audio.lm2#L4377):**

```lm2
audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает количество фактически записанных byte. Если оно отличается от bytesToWrite, это указывает на ошибку.

</details>

**Реализация в заголовке:** [dr_wav.h:6287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6287) · [Адаптер LMX: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4367)

Источник: [dr_wav.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1108) · [Адаптер LMX: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4367) · [dr_wav.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1113) · [Адаптер LMX: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4367)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1113 (dr_wav: drwav_write_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1113) · [Адаптер LMX: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4367)
