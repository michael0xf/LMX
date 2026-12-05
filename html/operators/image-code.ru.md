# QR-коды

QR-коды — библиотеки QR Code Generator и quirc.

[Все группы операторов](../operators.ru.md)

Группа: `image\code`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| QR Code Generator | [Справка](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_qrcodegen.lm3) | Генерация QR-кодов с рабочими буферами вызывающего и выбором компактного режима сегментов. |
| quirc | [Справка](../../docs/core_catalog/bindings/extras_quirc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_quirc.lm3) | Обнаружение и декодирование QR-кодов в полутоновых изображениях из буферов декодера quirc. |

## Содержание

- [Создание графического кода](#purpose-encoding)
- [Модули и геометрия кода](#purpose-modules)
- [Данные и параметры](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание графического кода

QR можно построить из текста, бинарных данных или заранее подготовленных сегментов. Выбор сегментов управляет способом кодирования; уровень коррекции и допустимые версии ограничивают размер результата.

- `image\code\qrcodegen_encodeBinary`
- `image\code\qrcodegen_encodeSegments`
- `image\code\qrcodegen_encodeSegmentsAdvanced`
- `image\code\qrcodegen_encodeText`
- `image\code\qrcodegen_makeAlphanumeric`
- `image\code\qrcodegen_makeBytes`
- `image\code\qrcodegen_makeEci`
- `image\code\qrcodegen_makeNumeric`

<a id="purpose-modules"></a>
## Модули и геометрия кода

Модуль — одна квадратная клетка QR. После кодирования получите размер сетки и считайте её модули, чтобы нарисовать изображение; декодер, наоборот, извлекает сетку из входных пикселей.

- `image\code\qrcodegen_calcSegmentBufferSize`
- `image\code\qrcodegen_getModule`
- `image\code\qrcodegen_getSize`
- `image\code\quirc_resize`

<a id="purpose-configuration"></a>
## Данные и параметры

Числовой и буквенно-цифровой режимы подходят разным наборам символов. Проверка режима помогает выбрать компактный сегмент; функции размера позволяют подготовить рабочие буферы до кодирования.

- `image\code\qrcodegen_isAlphanumeric`
- `image\code\qrcodegen_isNumeric`
- `image\code\quirc_begin`
- `image\code\quirc_count`
- `image\code\quirc_decode`
- `image\code\quirc_destroy`
- `image\code\quirc_end`
- `image\code\quirc_extract`
- `image\code\quirc_flip`
- `image\code\quirc_new`
- `image\code\quirc_strerror`
- `image\code\quirc_version`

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

[Пример на LMX](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx#L60)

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

[Пример на LMX](../../docs/core_catalog/bindings/extras_quirc.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/extras_quirc.help.lmx#L61)

[Все группы операторов](../operators.ru.md)
