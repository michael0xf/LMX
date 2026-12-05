# tjpgdec

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-tjpgdec"></a>
## tjpgdec

Декодирование baseline JPEG через синхронный callback потока и рабочий пул вызывающего.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx)

### Пример

Поток из 16 нулевых байтов заканчивается до маркера SOI и возвращает JDR_INP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tjpgdec\capi_2d369764c2d816c7(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `jd` | Writable blank JDEC owned by this fixture. |
| `infunc` | Admitted synchronous C input callback that reads from dev, returns actual bytes consumed, and returns 0 at EOF; it never sends Message to obtain its return value. |
| `pool` | Properly aligned writable 4096-byte work pool. |
| `sz_pool` | `4096` — Actual pool byte capacity. |
| `dev` | Live fixture stream state for exactly 16 zero bytes, initially positioned at offset zero. |

Условия примера:

- Keep the callback, stream state and pool alive until the call returns; the expected error depends on reaching stream EOF, not on insufficient pool storage.
- Admit an explicit JRESULT ordinal observer; the saved return model is NativeValue.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\jd_decomp`](../../third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95) | `JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )` |
| [`image\jd_prepare`](../../third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94) | `JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
