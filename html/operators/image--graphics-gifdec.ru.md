# gifdec

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-gifdec"></a>
## gifdec

Декодирование кадров GIF и композиция RGB-изображения с использованием живого декодера и его текущей палитры.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_gifdec.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_gifdec.lmx)

### Пример

Распознавание фонового цвета палитры [10, 20, 30].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_gifdec\capi_f3edcc8f2606fd75(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `gif` | Live gd\_GIF whose active palette entry at bgindex contains RGB bytes \[10,20,30\]. |
| `color` | Three readable uint8\_t bytes \[10,20,30\]. |

Условия примера:

- Keep the decoder and active palette alive; do not substitute a color from a different palette.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gd_close_gif`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L50) | `void gd_close_gif ( gd_GIF * gif )` |
| [`image\gd_get_frame`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L46) | `int gd_get_frame ( gd_GIF * gif )` |
| [`image\gd_is_bgcolor`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L48) | `int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )` |
| [`image\gd_open_gif`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L45) | `gd_GIF * gd_open_gif ( const char * fname )` |
| [`image\gd_render_frame`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L47) | `void gd_render_frame ( gd_GIF * gif , uint8_t * buffer )` |
| [`image\gd_rewind`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L49) | `void gd_rewind ( gd_GIF * gif )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
