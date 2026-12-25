# storage_extra:heatshrink — справка по методам

Закреплённая версия исходников: `0.4.1`. Лицензия: ISC.

<a id="example"></a>
## Пример на LMX · `heatshrink_decoder_finish`

Декодер Heatshrink с параметрами окна 8 и просмотра 4 получил байты `A0 80`, кодирующие букву A. Проверим окончание потока до извлечения результата.

```lm2
PendingOutput:
    decoder :@archive.heatshrink\heatshrink_decoder
    return: archive.heatshrink\HSD_finish_res
    run:
        return: archive.heatshrink\heatshrink_decoder_finish(decoder)
```

Код `MORE` (1) означает, что ещё есть выходные данные. Заберите их через `heatshrink_decoder_poll` до повторной проверки.

[`heatshrink_decoder_finish`](#method-capi_0789c79a656d9661)

## Практические примеры

- [Сжать повторяющиеся данные потоком heatshrink](#scenario-more_data_heatshrink_roundtrip)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_480f41f89effe56e"></a>
## `heatshrink_decoder_alloc`

Выделите декодер с input buffer размером INPUT_BUFFER_SIZE byte, размером buffer расширения 2^WINDOW_SZ2 и размером упреждающего просмотра 2^lookahead_sz2. (Размеры оконного buffer и опережающего просмотра должны соответствовать настройкам, использованным при сжатии данных.) В случае ошибки возвращает NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_buffer_size` | `uint16_t` | Вместимость буфера сжатого ввода в байтах. † |
| `expansion_buffer_sz2` | `uint8_t` | Двоичный логарифм размера буфера скользящего окна в байтах. † |
| `lookahead_sz2` | `uint8_t` | Двоичный логарифм длины упреждающего поиска совпадений в формате сжатия. † |

**Тип результата LMX:** `@heatshrink_decoder`.

```c
heatshrink_decoder * heatshrink_decoder_alloc ( uint16_t input_buffer_size , uint8_t expansion_buffer_sz2 , uint8_t lookahead_sz2 )
```

**Нативный результат:** `heatshrink_decoder *`.

**Форма вызова [`heatshrink_decoder_alloc`](../archive.lm2#L160):**

```lm2
archive.heatshrink\heatshrink_decoder_alloc(input_input_buffer_size input_expansion_buffer_sz2 input_lookahead_sz2)
```

**Реализация C:** [heatshrink_decoder.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-49)

Источник: [heatshrink_decoder.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-70) · [LMX adapter: archive.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-149) · [heatshrink_decoder.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-75) · [LMX adapter: archive.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-149) · [heatshrink_decoder.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-70) · [LMX adapter: archive.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-149)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0789c79a656d9661"></a>
## `heatshrink_decoder_finish`

Сообщите декодеру, что input stream завершен. Если return value — HSDR_FINISH_MORE, выходных данных все равно больше, поэтому вызовите heatshrink_decoder_poll и повторите.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Состояние распаковки: история скользящего окна, буфер сжатого ввода и текущая позиция декодирования. † |

**Тип результата LMX:** `HSD_finish_res`.

```c
HSD_finish_res heatshrink_decoder_finish ( heatshrink_decoder * hsd )
```

**Нативный результат:** `HSD_finish_res`.

**Форма вызова [`heatshrink_decoder_finish`](../archive.lm2#L173):**

```lm2
archive.heatshrink\heatshrink_decoder_finish(input_hsd)
```

**Реализация C:** [heatshrink_decoder.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-337)

Источник: [heatshrink_decoder.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-95) · [LMX adapter: archive.lm2:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-165) · [heatshrink_decoder.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-98) · [LMX adapter: archive.lm2:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-165) · [heatshrink_decoder.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-95) · [LMX adapter: archive.lm2:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-165)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_2da6e039ce6421d0"></a>
## `heatshrink_decoder_free`

Бесплатный декодер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Состояние распаковки: история скользящего окна, буфер сжатого ввода и текущая позиция декодирования. † |

```c
void heatshrink_decoder_free ( heatshrink_decoder * hsd )
```

**Нативный результат:** `void`.

**Форма вызова [`heatshrink_decoder_free`](../archive.lm2#L183):**

```lm2
archive.heatshrink\heatshrink_decoder_free(input_hsd)
```

**Реализация C:** [heatshrink_decoder.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-72)

Источник: [heatshrink_decoder.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-78) · [LMX adapter: archive.lm2:177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-177) · [heatshrink_decoder.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-79) · [LMX adapter: archive.lm2:177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-177) · [heatshrink_decoder.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-78) · [LMX adapter: archive.lm2:177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-177)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_e0f2a470998dfc9c"></a>
## `heatshrink_decoder_poll`

Опрос выходных данных декодера, копирование не более byte OUT_BUF_SIZE в OUT_BUF (установка *OUTPUT_SIZE для фактического скопированного объема).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Состояние распаковки: история скользящего окна, буфер сжатого ввода и текущая позиция декодирования. † |
| `out_buf` | `@uint8_t` | Целевой буфер для очередных произведённых сжатых или распакованных байтов. † |
| `out_buf_size` | `size_t` | Длина или размер данных, на которые ссылается `out_buf`. † |
| `output_size` | `@size_t` | Принимает число байтов, фактически записанных в целевой буфер. † |

**Тип результата LMX:** `HSD_poll_res`.

```c
HSD_poll_res heatshrink_decoder_poll ( heatshrink_decoder * hsd , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

**Нативный результат:** `HSD_poll_res`.

**Форма вызова [`heatshrink_decoder_poll`](../archive.lm2#L107):**

```lm2
archive.heatshrink\heatshrink_decoder_poll(input_hsd input_out_buf input_out_buf_size input_output_size)
```

**Реализация C:** [heatshrink_decoder.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-135)

Источник: [heatshrink_decoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-90) · [LMX adapter: archive.lm2:93](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-93) · [heatshrink_decoder.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-92) · [LMX adapter: archive.lm2:93](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-93) · [heatshrink_decoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-90) · [LMX adapter: archive.lm2:93](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-93)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_b285215ebad18dbd"></a>
## `heatshrink_decoder_reset`

Сбросьте декодер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Состояние распаковки: история скользящего окна, буфер сжатого ввода и текущая позиция декодирования. † |

```c
void heatshrink_decoder_reset ( heatshrink_decoder * hsd )
```

**Нативный результат:** `void`.

**Форма вызова [`heatshrink_decoder_reset`](../archive.lm2#L190):**

```lm2
archive.heatshrink\heatshrink_decoder_reset(input_hsd)
```

**Реализация C:** [heatshrink_decoder.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-80)

Источник: [heatshrink_decoder.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-82) · [LMX adapter: archive.lm2:177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-177) · [heatshrink_decoder.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-83) · [LMX adapter: archive.lm2:177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-177) · [heatshrink_decoder.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-82) · [LMX adapter: archive.lm2:177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-177)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_91ccb88d82ec9ee1"></a>
## `heatshrink_decoder_sink`

Погрузить не более SIZE byte из IN_BUF в декодер. *INPUT_SIZE указывает, сколько byte было фактически упущено (в случае, если buffer был заполнен).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Состояние распаковки: история скользящего окна, буфер сжатого ввода и текущая позиция декодирования. † |
| `in_buf` | `@uint8_t` | Байты очередной входной части для компрессора или декомпрессора. † |
| `size` | `size_t` | Число входных байтов, предложенных этим вызовом sink. † |
| `input_size` | `@size_t` | Принимает число фактически принятых входных байтов. † |

**Тип результата LMX:** `HSD_sink_res`.

```c
HSD_sink_res heatshrink_decoder_sink ( heatshrink_decoder * hsd , uint8_t * in_buf , size_t size , size_t * input_size )
```

**Нативный результат:** `HSD_sink_res`.

**Форма вызова [`heatshrink_decoder_sink`](../archive.lm2#L89):**

```lm2
archive.heatshrink\heatshrink_decoder_sink(input_hsd input_in_buf input_size input_input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Скопируйте byte SIZE во input buffer декодера, если он поместится.

</details>

**Реализация C:** [heatshrink_decoder.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-95)

Источник: [heatshrink_decoder.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-94) · [heatshrink_decoder.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-85) · [LMX adapter: archive.lm2:75](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-75) · [heatshrink_decoder.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-87) · [LMX adapter: archive.lm2:75](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-75) · [heatshrink_decoder.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-94) · [heatshrink_decoder.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=ru#line-85) · [LMX adapter: archive.lm2:75](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-75)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_fd628a7f774b29bc"></a>
## `heatshrink_encoder_alloc`

Выделите новую структуру кодировщика и ее buffer. Возвращает NULL в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `window_sz2` | `uint8_t` | Двоичный логарифм размера буфера скользящего окна в байтах. † |
| `lookahead_sz2` | `uint8_t` | Двоичный логарифм длины упреждающего поиска совпадений в формате сжатия. † |

**Тип результата LMX:** `@heatshrink_encoder`.

```c
heatshrink_encoder * heatshrink_encoder_alloc ( uint8_t window_sz2 , uint8_t lookahead_sz2 )
```

**Нативный результат:** `heatshrink_encoder *`.

**Форма вызова [`heatshrink_encoder_alloc`](../archive.lm2#L232):**

```lm2
archive.heatshrink\heatshrink_encoder_alloc(input_window_sz2 input_lookahead_sz2)
```

**Реализация C:** [heatshrink_encoder.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-70)

Источник: [heatshrink_encoder.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-81) · [LMX adapter: archive.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-225) · [heatshrink_encoder.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-83) · [LMX adapter: archive.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-225) · [heatshrink_encoder.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-81) · [LMX adapter: archive.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-225)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_b8588be1a24e967b"></a>
## `heatshrink_encoder_finish`

Сообщите кодировщику, что input stream завершен. Если return value — HSER_FINISH_MORE, выходных данных все равно больше, поэтому вызовите heatshrink_encoder_poll и повторите.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Состояние сжатия: история скользящего окна, ожидающий ввод и состояние поиска совпадений и выдачи битов. † |

**Тип результата LMX:** `HSE_finish_res`.

```c
HSE_finish_res heatshrink_encoder_finish ( heatshrink_encoder * hse )
```

**Нативный результат:** `HSE_finish_res`.

**Форма вызова [`heatshrink_encoder_finish`](../archive.lm2#L203):**

```lm2
archive.heatshrink\heatshrink_encoder_finish(input_hse)
```

**Реализация C:** [heatshrink_encoder.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-252)

Источник: [heatshrink_encoder.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-104) · [LMX adapter: archive.lm2:195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-195) · [heatshrink_encoder.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-107) · [LMX adapter: archive.lm2:195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-195) · [heatshrink_encoder.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-104) · [LMX adapter: archive.lm2:195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-195)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_8d6e64b00066c6c1"></a>
## `heatshrink_encoder_free`

Освободите кодировщик.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Состояние сжатия: история скользящего окна, ожидающий ввод и состояние поиска совпадений и выдачи битов. † |

```c
void heatshrink_encoder_free ( heatshrink_encoder * hse )
```

**Нативный результат:** `void`.

**Форма вызова [`heatshrink_encoder_free`](../archive.lm2#L213):**

```lm2
archive.heatshrink\heatshrink_encoder_free(input_hse)
```

**Реализация C:** [heatshrink_encoder.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-106)

Источник: [heatshrink_encoder.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-86) · [LMX adapter: archive.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-207) · [heatshrink_encoder.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-87) · [LMX adapter: archive.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-207) · [heatshrink_encoder.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-86) · [LMX adapter: archive.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-207)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_856c4373ec4ffde1"></a>
## `heatshrink_encoder_poll`

Опрос выходных данных кодировщика, копирование не более byte OUT_BUF_SIZE в OUT_BUF (установка *OUTPUT_SIZE для фактического скопированного объема).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Состояние сжатия: история скользящего окна, ожидающий ввод и состояние поиска совпадений и выдачи битов. † |
| `out_buf` | `@uint8_t` | Целевой буфер для очередных произведённых сжатых или распакованных байтов. † |
| `out_buf_size` | `size_t` | Длина или размер данных, на которые ссылается `out_buf`. † |
| `output_size` | `@size_t` | Принимает число байтов, фактически записанных в целевой буфер. † |

**Тип результата LMX:** `HSE_poll_res`.

```c
HSE_poll_res heatshrink_encoder_poll ( heatshrink_encoder * hse , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

**Нативный результат:** `HSE_poll_res`.

**Форма вызова [`heatshrink_encoder_poll`](../archive.lm2#L144):**

```lm2
archive.heatshrink\heatshrink_encoder_poll(input_hse input_out_buf input_out_buf_size input_output_size)
```

**Реализация C:** [heatshrink_encoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-190)

Источник: [heatshrink_encoder.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-99) · [LMX adapter: archive.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-130) · [heatshrink_encoder.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-101) · [LMX adapter: archive.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-130) · [heatshrink_encoder.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-99) · [LMX adapter: archive.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-130)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_4f059dbaf5fcefb3"></a>
## `heatshrink_encoder_reset`

Сбросьте кодировщик.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Состояние сжатия: история скользящего окна, ожидающий ввод и состояние поиска совпадений и выдачи битов. † |

```c
void heatshrink_encoder_reset ( heatshrink_encoder * hse )
```

**Нативный результат:** `void`.

**Форма вызова [`heatshrink_encoder_reset`](../archive.lm2#L220):**

```lm2
archive.heatshrink\heatshrink_encoder_reset(input_hse)
```

**Реализация C:** [heatshrink_encoder.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-118)

Источник: [heatshrink_encoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-90) · [LMX adapter: archive.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-207) · [heatshrink_encoder.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-91) · [LMX adapter: archive.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-207) · [heatshrink_encoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-90) · [LMX adapter: archive.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-207)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_658a875594e807c2"></a>
## `heatshrink_encoder_sink`

Погрузить до SIZE byte из IN_BUF в кодер. INPUT_SIZE устанавливается на количество фактически потерянных byte (в случае, если buffer был заполнен).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Состояние сжатия: история скользящего окна, ожидающий ввод и состояние поиска совпадений и выдачи битов. † |
| `in_buf` | `@uint8_t` | Байты очередной входной части для компрессора или декомпрессора. † |
| `size` | `size_t` | Число входных байтов, предложенных этим вызовом sink. † |
| `input_size` | `@size_t` | Принимает число фактически принятых входных байтов. † |

**Тип результата LMX:** `HSE_sink_res`.

```c
HSE_sink_res heatshrink_encoder_sink ( heatshrink_encoder * hse , uint8_t * in_buf , size_t size , size_t * input_size )
```

**Нативный результат:** `HSE_sink_res`.

**Форма вызова [`heatshrink_encoder_sink`](../archive.lm2#L126):**

```lm2
archive.heatshrink\heatshrink_encoder_sink(input_hse input_in_buf input_size input_input_size)
```

**Реализация C:** [heatshrink_encoder.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-137)

Источник: [heatshrink_encoder.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-93) · [LMX adapter: archive.lm2:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-112) · [heatshrink_encoder.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-96) · [LMX adapter: archive.lm2:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-112) · [heatshrink_encoder.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-93) · [LMX adapter: archive.lm2:112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-112)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)

<a id="scenario-more_data_heatshrink_roundtrip"></a>
**Сжать повторяющиеся данные потоком heatshrink**

Передадим 32 байта повторяющегося текста кодировщику с окном 256 байтов. Завершение ввода и выборка выхода — отдельные операции: опрашиваем кодировщик, пока не забраны все данные.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_heatshrink.lm2"

HeatshrinkRoundtrip:
    return: int
    run:
        input :[]char "abababababababababababababababab\0"
        [64]uint8_t: compressed restored
        encoder :@archive.heatshrink\heatshrink_encoder archive.heatshrink_encoder_alloc(8, 4)
        decoder :@archive.heatshrink\heatshrink_decoder archive.heatshrink_decoder_alloc(64, 8, 4)
        size_t:
            accepted
            produced
            encoded := 0
            decoded := 0
        finished :int 0
        standard.assert(encoder != 0 && decoder != 0)
        standard.assert(archive.heatshrink_encoder_sink(encoder, (cast: (@uint8_t) @input[0]), 32, @accepted) = storage_extra_heatshrink.HSER_SINK_OK() && accepted = 32)
        while: !finished
            finish :archive.heatshrink\HSE_finish_res archive.heatshrink_encoder_finish(encoder)
            standard.assert(finish >= 0)
            poll :archive.heatshrink\HSE_poll_res storage_extra_heatshrink.HSER_POLL_MORE()
            while: poll = storage_extra_heatshrink.HSER_POLL_MORE()
                standard.assert(encoded < 64)
                poll := archive.heatshrink_encoder_poll(encoder, @compressed[encoded], 64 - encoded, @produced)
                standard.assert(poll >= 0)
                encoded := encoded + produced
            finished := finish = storage_extra_heatshrink.HSER_FINISH_DONE()
        standard.assert(encoded < 32)
        standard.assert(archive.heatshrink_decoder_sink(decoder, @compressed[0], encoded, @accepted) = storage_extra_heatshrink.HSDR_SINK_OK() && accepted = encoded)
        decodePoll :archive.heatshrink\HSD_poll_res storage_extra_heatshrink.HSDR_POLL_MORE()
        while: decodePoll = storage_extra_heatshrink.HSDR_POLL_MORE()
            standard.assert(decoded < 64)
            decodePoll := archive.heatshrink_decoder_poll(decoder, @restored[decoded], 64 - decoded, @produced)
            standard.assert(decodePoll >= 0)
            decoded := decoded + produced
        standard.assert(archive.heatshrink_decoder_finish(decoder) = storage_extra_heatshrink.HSDR_FINISH_DONE())
        standard.assert(decoded = 32 && standard.memcmp(@input[0], @restored[0], 32) = 0)
        archive.heatshrink_decoder_free(decoder)
        archive.heatshrink_encoder_free(encoder)
        standard.puts("heatshrink: compressed and restored 32 bytes")
        return: 0
```

Сжатое представление короче исходного; декодер с теми же параметрами восстанавливает все 32 байта. Каждый вызов проверяет фактическое число принятых или выданных байтов и свободное место буфера.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.lm3&lang=ru&ref=main#line-1)
