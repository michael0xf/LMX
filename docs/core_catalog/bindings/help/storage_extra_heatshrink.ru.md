# storage_extra:heatshrink — справка по методам

Закреплённая версия исходников: `0.4.1`. Лицензия: ISC.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_480f41f89effe56e"></a>
## `heatshrink_decoder_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_buffer_size` | `uint16_t` | Параметр исходного C-объявления. |
| `expansion_buffer_sz2` | `uint8_t` | Параметр исходного C-объявления. |
| `lookahead_sz2` | `uint8_t` | Параметр исходного C-объявления. |

```c
heatshrink_decoder * heatshrink_decoder_alloc ( uint16_t input_buffer_size , uint8_t expansion_buffer_sz2 , uint8_t lookahead_sz2 )
```

Выделите декодер с input buffer размером INPUT_BUFFER_SIZE byte, размером buffer расширения 2^WINDOW_SZ2 и размером упреждающего просмотра 2^lookahead_sz2. (Размеры оконного buffer и опережающего просмотра должны соответствовать настройкам, использованным при сжатии данных.) В случае ошибки возвращает NULL.

**Native result:** `heatshrink_decoder *`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_decoder_alloc(input_buffer_size := input_input_buffer_size; expansion_buffer_sz2 := input_expansion_buffer_sz2; lookahead_sz2 := input_lookahead_sz2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_decoder.h:70](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L70) · [heatshrink_decoder.h:75](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)


<a id="method-capi_0789c79a656d9661"></a>
## `heatshrink_decoder_finish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Параметр исходного C-объявления. |

```c
HSD_finish_res heatshrink_decoder_finish ( heatshrink_decoder * hsd )
```

Сообщите декодеру, что input stream завершен. Если return value — HSDR_FINISH_MORE, выходных данных все равно больше, поэтому вызовите heatshrink_decoder_poll и повторите.

**Native result:** `HSD_finish_res`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_decoder_finish(hsd := input_hsd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_decoder.h:95](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L95) · [heatshrink_decoder.h:98](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)


<a id="method-capi_2da6e039ce6421d0"></a>
## `heatshrink_decoder_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Параметр исходного C-объявления. |

```c
void heatshrink_decoder_free ( heatshrink_decoder * hsd )
```

Бесплатный декодер.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_decoder_free(hsd := input_hsd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_decoder.h:78](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L78) · [heatshrink_decoder.h:79](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)


<a id="method-capi_e0f2a470998dfc9c"></a>
## `heatshrink_decoder_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Параметр исходного C-объявления. |
| `out_buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `out_buf_size` | `size_t` | Параметр исходного C-объявления. |
| `output_size` | `size_t *` | Параметр исходного C-объявления. |

```c
HSD_poll_res heatshrink_decoder_poll ( heatshrink_decoder * hsd , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

Опрос выходных данных декодера, копирование не более byte OUT_BUF_SIZE в OUT_BUF (установка *OUTPUT_SIZE для фактического скопированного объема).

**Native result:** `HSD_poll_res`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_decoder_poll(hsd := input_hsd; out_buf := input_out_buf; out_buf_size := input_out_buf_size; output_size := input_output_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_decoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L90) · [heatshrink_decoder.h:92](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)


<a id="method-capi_b285215ebad18dbd"></a>
## `heatshrink_decoder_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Параметр исходного C-объявления. |

```c
void heatshrink_decoder_reset ( heatshrink_decoder * hsd )
```

Сбросьте декодер.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_decoder_reset(hsd := input_hsd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_decoder.h:82](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L82) · [heatshrink_decoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)


<a id="method-capi_91ccb88d82ec9ee1"></a>
## `heatshrink_decoder_sink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Параметр исходного C-объявления. |
| `in_buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `input_size` | `size_t *` | Параметр исходного C-объявления. |

```c
HSD_sink_res heatshrink_decoder_sink ( heatshrink_decoder * hsd , uint8_t * in_buf , size_t size , size_t * input_size )
```

Погрузить не более SIZE byte из IN_BUF в декодер. *INPUT_SIZE указывает, сколько byte было фактически упущено (в случае, если buffer был заполнен).

Скопируйте byte SIZE во input buffer декодера, если он поместится.

**Native result:** `HSD_sink_res`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_decoder_sink(hsd := input_hsd; in_buf := input_in_buf; size := input_size; input_size := input_input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_decoder.c:94](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L85) · [heatshrink_decoder.h:87](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L87)


<a id="method-capi_fd628a7f774b29bc"></a>
## `heatshrink_encoder_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `window_sz2` | `uint8_t` | Параметр исходного C-объявления. |
| `lookahead_sz2` | `uint8_t` | Параметр исходного C-объявления. |

```c
heatshrink_encoder * heatshrink_encoder_alloc ( uint8_t window_sz2 , uint8_t lookahead_sz2 )
```

Выделите новую структуру кодировщика и ее buffer. Возвращает NULL в случае ошибки.

**Native result:** `heatshrink_encoder *`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_encoder_alloc(window_sz2 := input_window_sz2; lookahead_sz2 := input_lookahead_sz2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_encoder.h:81](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L81) · [heatshrink_encoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L83)


<a id="method-capi_b8588be1a24e967b"></a>
## `heatshrink_encoder_finish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Параметр исходного C-объявления. |

```c
HSE_finish_res heatshrink_encoder_finish ( heatshrink_encoder * hse )
```

Сообщите кодировщику, что input stream завершен. Если return value — HSER_FINISH_MORE, выходных данных все равно больше, поэтому вызовите heatshrink_encoder_poll и повторите.

**Native result:** `HSE_finish_res`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_encoder_finish(hse := input_hse)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_encoder.h:104](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L104) · [heatshrink_encoder.h:107](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L107)


<a id="method-capi_8d6e64b00066c6c1"></a>
## `heatshrink_encoder_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Параметр исходного C-объявления. |

```c
void heatshrink_encoder_free ( heatshrink_encoder * hse )
```

Освободите кодировщик.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_encoder_free(hse := input_hse)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_encoder.h:86](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L86) · [heatshrink_encoder.h:87](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L87)


<a id="method-capi_856c4373ec4ffde1"></a>
## `heatshrink_encoder_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Параметр исходного C-объявления. |
| `out_buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `out_buf_size` | `size_t` | Параметр исходного C-объявления. |
| `output_size` | `size_t *` | Параметр исходного C-объявления. |

```c
HSE_poll_res heatshrink_encoder_poll ( heatshrink_encoder * hse , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

Опрос выходных данных кодировщика, копирование не более byte OUT_BUF_SIZE в OUT_BUF (установка *OUTPUT_SIZE для фактического скопированного объема).

**Native result:** `HSE_poll_res`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_encoder_poll(hse := input_hse; out_buf := input_out_buf; out_buf_size := input_out_buf_size; output_size := input_output_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_encoder.h:99](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L99) · [heatshrink_encoder.h:101](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L101)


<a id="method-capi_4f059dbaf5fcefb3"></a>
## `heatshrink_encoder_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Параметр исходного C-объявления. |

```c
void heatshrink_encoder_reset ( heatshrink_encoder * hse )
```

Сбросьте кодировщик.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_encoder_reset(hse := input_hse)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_encoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L90) · [heatshrink_encoder.h:91](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L91)


<a id="method-capi_658a875594e807c2"></a>
## `heatshrink_encoder_sink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Параметр исходного C-объявления. |
| `in_buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `input_size` | `size_t *` | Параметр исходного C-объявления. |

```c
HSE_sink_res heatshrink_encoder_sink ( heatshrink_encoder * hse , uint8_t * in_buf , size_t size , size_t * input_size )
```

Погрузить до SIZE byte из IN_BUF в кодер. INPUT_SIZE устанавливается на количество фактически потерянных byte (в случае, если buffer был заполнен).

**Native result:** `HSE_sink_res`.

**Форма вызова:**

```lm2
archive\heatshrink\heatshrink_encoder_sink(hse := input_hse; in_buf := input_in_buf; size := input_size; input_size := input_input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [heatshrink_encoder.h:93](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L93) · [heatshrink_encoder.h:96](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L96)
