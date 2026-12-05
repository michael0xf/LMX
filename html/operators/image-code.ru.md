# QR-коды

QR-коды — библиотеки QR Code Generator и quirc.

[Все группы операторов](../operators.ru.md)

Группа: `image\code`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| QR Code Generator | [Справка](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_qrcodegen.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_qrcodegen.lmx) |
| quirc | [Справка](../../docs/core_catalog/bindings/extras_quirc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_quirc.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_quirc.lmx) |

## Содержание

- [Создание графического кода](#purpose-encoding)
- [Модули и геометрия кода](#purpose-modules)
- [Данные и параметры](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание графического кода

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L43)
- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L44)
- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L45)
- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L46)
- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L51)
- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L52)
- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L53)
- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L54)

<a id="purpose-modules"></a>
## Модули и геометрия кода

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L42)
- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L47)
- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L48)
- [`image\code\quirc_resize`](../../docs/core_catalog/catalog/extras_quirc.lmx#L49)

<a id="purpose-configuration"></a>
## Данные и параметры

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L49)
- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L50)
- [`image\code\quirc_begin`](../../docs/core_catalog/catalog/extras_quirc.lmx#L41)
- [`image\code\quirc_count`](../../docs/core_catalog/catalog/extras_quirc.lmx#L42)
- [`image\code\quirc_decode`](../../docs/core_catalog/catalog/extras_quirc.lmx#L43)
- [`image\code\quirc_destroy`](../../docs/core_catalog/catalog/extras_quirc.lmx#L44)
- [`image\code\quirc_end`](../../docs/core_catalog/catalog/extras_quirc.lmx#L45)
- [`image\code\quirc_extract`](../../docs/core_catalog/catalog/extras_quirc.lmx#L46)
- [`image\code\quirc_flip`](../../docs/core_catalog/catalog/extras_quirc.lmx#L47)
- [`image\code\quirc_new`](../../docs/core_catalog/catalog/extras_quirc.lmx#L48)
- [`image\code\quirc_strerror`](../../docs/core_catalog/catalog/extras_quirc.lmx#L50)
- [`image\code\quirc_version`](../../docs/core_catalog/catalog/extras_quirc.lmx#L51)

<a id="example-capi_4768e115539dce6b"></a>
### Пример: `image\code\qrcodegen_isNumeric`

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
| `text` | ASCII-строка `"123456"` с завершающим NUL, сохраняемая до завершения вызова. |

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx)

<a id="example-capi_ec93b02db9ed6c17"></a>
### Пример: `image\code\quirc_count`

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
| `q` | Живой экземпляр `quirc` после `quirc_resize(q,32,32)`, `quirc_begin`, заполнения 1024 байтов полутонового изображения значением 255 и `quirc_end`. |

Условия примера:

- Декодер должен оставаться живым. Не вызывайте `quirc_begin` повторно, пока не извлечены нужные результаты. После примера уничтожьте декодер.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/extras_quirc.help.lmx)

[Все группы операторов](../operators.ru.md)
