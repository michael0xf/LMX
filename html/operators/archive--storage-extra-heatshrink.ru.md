# heatshrink

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

<a id="library-storage-extra-heatshrink"></a>
## heatshrink

Потоковое сжатие для ограниченных систем с состояниями sink, poll и finish. Приём входа и получение результата выполняются отдельными операциями.

[Справка библиотеки](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3) · [Каталог операций](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx)

### Пример

Проверка результата MORE у finish после sink сжатого потока с литералом A, но до poll.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_heatshrink\capi_0789c79a656d9661(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_hsd` | A reset decoder with window\_sz2=8 and lookahead\_sz2=4, successfully sunk with both bytes 0xA0,0x80 and not yet polled. |

Условия примера:

- Use matching encoder/decoder window parameters. The bytes contain a literal marker and ASCII A, followed by zero padding.
- The fixture checks the sink result and consumed-byte count. After the assertion, drain output and finish before releasing the decoder.
- The fixture owns the decoder and its input/output storage; finish does not consume the pending bytes.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `heatshrink/heatshrink_decoder.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\heatshrink_decoder_alloc`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L75) | `heatshrink_decoder * heatshrink_decoder_alloc ( uint16_t input_buffer_size , uint8_t expansion_buffer_sz2 , uint8_t lookahead_sz2 )` |
| [`archive\heatshrink_decoder_finish`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L98) | `HSD_finish_res heatshrink_decoder_finish ( heatshrink_decoder * hsd )` |
| [`archive\heatshrink_decoder_free`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L79) | `void heatshrink_decoder_free ( heatshrink_decoder * hsd )` |
| [`archive\heatshrink_decoder_poll`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L92) | `HSD_poll_res heatshrink_decoder_poll ( heatshrink_decoder * hsd , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )` |
| [`archive\heatshrink_decoder_reset`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L83) | `void heatshrink_decoder_reset ( heatshrink_decoder * hsd )` |
| [`archive\heatshrink_decoder_sink`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L87) | `HSD_sink_res heatshrink_decoder_sink ( heatshrink_decoder * hsd , uint8_t * in_buf , size_t size , size_t * input_size )` |

#### `heatshrink/heatshrink_encoder.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\heatshrink_encoder_alloc`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L83) | `heatshrink_encoder * heatshrink_encoder_alloc ( uint8_t window_sz2 , uint8_t lookahead_sz2 )` |
| [`archive\heatshrink_encoder_finish`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L107) | `HSE_finish_res heatshrink_encoder_finish ( heatshrink_encoder * hse )` |
| [`archive\heatshrink_encoder_free`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L87) | `void heatshrink_encoder_free ( heatshrink_encoder * hse )` |
| [`archive\heatshrink_encoder_poll`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L101) | `HSE_poll_res heatshrink_encoder_poll ( heatshrink_encoder * hse , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )` |
| [`archive\heatshrink_encoder_reset`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L91) | `void heatshrink_encoder_reset ( heatshrink_encoder * hse )` |
| [`archive\heatshrink_encoder_sink`](../../third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L96) | `HSE_sink_res heatshrink_encoder_sink ( heatshrink_encoder * hse , uint8_t * in_buf , size_t size , size_t * input_size )` |

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
