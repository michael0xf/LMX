# QR-коды

[Все группы операторов](../operators.ru.md)

Группа: `image\code`.

## Библиотеки

- [qrcodegen](#library-extras-qrcodegen)
- [quirc](#library-extras-quirc)

<a id="library-extras-qrcodegen"></a>
## qrcodegen

Генерация QR-кодов с рабочими буферами вызывающего и выбором компактного режима сегментов.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_qrcodegen.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_qrcodegen.lmx)

### Пример

Проверка применимости числового режима QR к тексту 123456.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_qrcodegen\capi_4768e115539dce6b(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `text` | NUL-terminated ASCII string "123456" held live for the call. |

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\code\qrcodegen_calcSegmentBufferSize`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L332) | `size_t qrcodegen_calcSegmentBufferSize ( enum qrcodegen_Mode mode , size_t numChars )` |
| [`image\code\qrcodegen_encodeBinary`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L226) | `bool qrcodegen_encodeBinary ( uint8_t dataAndTemp [ ] , size_t dataLen , uint8_t qrcode [ ] , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl )` |
| [`image\code\qrcodegen_encodeSegments`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L263) | `bool qrcodegen_encodeSegments ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )` |
| [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L302) | `bool qrcodegen_encodeSegmentsAdvanced ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )` |
| [`image\code\qrcodegen_encodeText`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L187) | `bool qrcodegen_encodeText ( const char * text , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl )` |
| [`image\code\qrcodegen_getModule`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L380) | `bool qrcodegen_getModule ( const uint8_t qrcode [ ] , int x , int y )` |
| [`image\code\qrcodegen_getSize`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L372) | `int qrcodegen_getSize ( const uint8_t qrcode [ ] )` |
| [`image\code\qrcodegen_isAlphanumeric`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L318) | `bool qrcodegen_isAlphanumeric ( const char * text )` |
| [`image\code\qrcodegen_isNumeric`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L310) | `bool qrcodegen_isNumeric ( const char * text )` |
| [`image\code\qrcodegen_makeAlphanumeric`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L354) | `struct qrcodegen_Segment qrcodegen_makeAlphanumeric ( const char * text , uint8_t buf [ ] )` |
| [`image\code\qrcodegen_makeBytes`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L340) | `struct qrcodegen_Segment qrcodegen_makeBytes ( const uint8_t data [ ] , size_t len , uint8_t buf [ ] )` |
| [`image\code\qrcodegen_makeEci`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L361) | `struct qrcodegen_Segment qrcodegen_makeEci ( long assignVal , uint8_t buf [ ] )` |
| [`image\code\qrcodegen_makeNumeric`](../../third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L346) | `struct qrcodegen_Segment qrcodegen_makeNumeric ( const char * digits , uint8_t buf [ ] )` |

<a id="library-extras-quirc"></a>
## quirc

Обнаружение и декодирование QR-кодов в полутоновых изображениях из буферов декодера quirc.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_quirc.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_quirc.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_quirc.lmx)

### Пример

Проверка отсутствия QR-сеток на однородном белом изображении 32 × 32.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_quirc\capi_ec93b02db9ed6c17(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `q` | Live quirc instance after quirc\_resize(q,32,32), quirc\_begin, filling its 1024 grayscale bytes with 255, and quirc\_end. |

Условия примера:

- Keep the decoder alive; do not call quirc\_begin again until extracting any desired results. Destroy the decoder after the fixture.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/extras_quirc.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\code\quirc_begin`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L56) | `uint8_t * quirc_begin ( struct quirc * q , int * w , int * h )` |
| [`image\code\quirc_count`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L161) | `int quirc_count ( const struct quirc * q )` |
| [`image\code\quirc_decode`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L168) | `quirc_decode_error_t quirc_decode ( const struct quirc_code * code , struct quirc_data * data )` |
| [`image\code\quirc_destroy`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L37) | `void quirc_destroy ( struct quirc * q )` |
| [`image\code\quirc_end`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L57) | `void quirc_end ( struct quirc * q )` |
| [`image\code\quirc_extract`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L164) | `void quirc_extract ( const struct quirc * q , int index , struct quirc_code * code )` |
| [`image\code\quirc_flip`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L172) | `void quirc_flip ( struct quirc_code * code )` |
| [`image\code\quirc_new`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L34) | `struct quirc * quirc_new ( void )` |
| [`image\code\quirc_resize`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L45) | `int quirc_resize ( struct quirc * q , int w , int h )` |
| [`image\code\quirc_strerror`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L78) | `const char * quirc_strerror ( quirc_decode_error_t err )` |
| [`image\code\quirc_version`](../../third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L29) | `const char * quirc_version ( void )` |

[Все группы операторов](../operators.ru.md)
