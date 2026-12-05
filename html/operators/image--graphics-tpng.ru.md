# tpng

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-tpng"></a>
## tpng

Декодирование PNG из буфера байтов в выделенную память RGBA с отдельными выходами ширины и высоты.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_tpng.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_tpng.lmx)

### Пример

Отклонение восьмибайтовой нулевой сигнатуры со сбросом обеих выходных размерностей в ноль.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tpng\capi_fccffc9fb2add23b(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rawData` | Exactly eight readable bytes, all zero. |
| `rawSize` | `8` — Actual input byte length. |
| `w` | Writable uint32\_t initialized to 99. |
| `h` | Writable uint32\_t initialized to 99. |

Ожидаемое значение в проверке примера: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_tpng.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\tpng_get_rgba`](../../third_party/lmx_c99_compact/vendor/tpng/tpng.h#L45) | `uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
