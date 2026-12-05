# QR-коды

QR-коды — библиотеки QR Code Generator и quirc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf` | Буфер отдельного QR-сегмента. calcSegmentBufferSize(mode, numChars) рассчитывает требуемую ёмкость в байтах. |
| `segs`, `len` | В encodeSegments segs — массив подготовленных сегментов, len — их число. В makeBytes len задаёт число входных байтов. |
| `assignVal` | Номер ECI, задающий способ интерпретации следующих данных QR. |
| `text`, `digits`, `data`, `dataLen` | Текст, цифры или байты полезной нагрузки и их длина. |
| `qrcode`, `tempBuffer`, `dataAndTemp` | Массив результата и рабочая память кодера. Для qrcodegen размеры выбираются по максимальной разрешённой версии QR. |
| `ecl`, `boostEcl`, `minVersion`, `maxVersion`, `mask` | Уровень исправления ошибок, разрешение его повышения, диапазон версий QR и маска модулей. |

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L139)
- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L158)
- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L174)
- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L194)
- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L263)
- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L276)
- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L290)
- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L303)

<a id="purpose-modules"></a>
## Модули и геометрия кода

Модуль — одна квадратная клетка QR. После кодирования получите размер сетки и считайте её модули, чтобы нарисовать изображение; декодер, наоборот, извлекает сетку из входных пикселей.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `q` | Объект распознавателя quirc, размер рабочего изображения которого меняется. |
| `qrcode` | Построенный QR-код для чтения размера или отдельного модуля. |
| `x`, `y` | Координаты проверяемого модуля QR. |
| `w`, `h` | Размеры изображения распознавателя. |
| `mode`, `numChars` | Режим сегмента и число символов для расчёта размера. |

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L126)
- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L213)
- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L227)
- [`image\code\quirc_resize`](../../docs/core_catalog/bindings/extras_quirc.lm3#L208)

<a id="purpose-configuration"></a>
## Данные и параметры

Числовой и буквенно-цифровой режимы подходят разным наборам символов. Проверка режима помогает выбрать компактный сегмент; функции размера позволяют подготовить рабочие буферы до кодирования.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `q`, `w`, `h` | Распознаватель QR и размеры его рабочего изображения. |
| `index`, `code`, `data` | Номер найденного кода, его описание и результат декодирования. |
| `text` | Проверяемый текст для выбора режима QR. |
| `err` | Код ошибки, преобразуемый в сообщение. |

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L239)
- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L251)
- [`image\code\quirc_begin`](../../docs/core_catalog/bindings/extras_quirc.lm3#L108)
- [`image\code\quirc_count`](../../docs/core_catalog/bindings/extras_quirc.lm3#L122)
- [`image\code\quirc_decode`](../../docs/core_catalog/bindings/extras_quirc.lm3#L134)
- [`image\code\quirc_destroy`](../../docs/core_catalog/bindings/extras_quirc.lm3#L147)
- [`image\code\quirc_end`](../../docs/core_catalog/bindings/extras_quirc.lm3#L159)
- [`image\code\quirc_extract`](../../docs/core_catalog/bindings/extras_quirc.lm3#L171)
- [`image\code\quirc_flip`](../../docs/core_catalog/bindings/extras_quirc.lm3#L185)
- [`image\code\quirc_new`](../../docs/core_catalog/bindings/extras_quirc.lm3#L197)
- [`image\code\quirc_strerror`](../../docs/core_catalog/bindings/extras_quirc.lm3#L222)
- [`image\code\quirc_version`](../../docs/core_catalog/bindings/extras_quirc.lm3#L234)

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
