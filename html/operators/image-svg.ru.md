# SVG

[Все группы операторов](../operators.ru.md)

Группа: `image\svg`.

<a id="library-netsurf-extra-libsvgtiny"></a>
## libsvgtiny

Разбор поддерживаемого подмножества SVG в диаграмму путей, текста и цветов с явным владением диаграммой.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx)

### Пример

Разбор одного прямоугольника SVG 16 × 8 с получением одной фигуры.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libsvgtiny\capi_58bd4a7e8160fa7a(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `diagram` | Fresh diagram from svgtiny\_create; require non-null before parsing. |
| `buffer` | Exactly the 108 ASCII bytes: <svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg> |
| `size` | `108` — Actual SVG byte count, excluding any NUL. |
| `url` | NUL-terminated fixture identifier "lmx-test.svg"; the retained implementation does not fetch this URL. |
| `width` | `16` — Viewport fallback width. |
| `height` | `8` — Viewport fallback height. |

Условия примера:

- Admit the svgtiny\_code enum projection and release the diagram with svgtiny\_free after observing its shapes.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\svg\svgtiny_create`](../../third_party/lmx_c99_compact/vendor/libsvgtiny/include/svgtiny.h#L66) | `struct svgtiny_diagram * svgtiny_create ( void )` |
| [`image\svg\svgtiny_free`](../../third_party/lmx_c99_compact/vendor/libsvgtiny/include/svgtiny.h#L70) | `void svgtiny_free ( struct svgtiny_diagram * svg )` |
| [`image\svg\svgtiny_parse`](../../third_party/lmx_c99_compact/vendor/libsvgtiny/include/svgtiny.h#L67) | `svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )` |

[Все группы операторов](../operators.ru.md)
