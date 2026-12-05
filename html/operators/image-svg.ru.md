# Векторные изображения SVG

Векторные изображения SVG — библиотека LibSVGTiny.

[Все группы операторов](../operators.ru.md)

Группа: `image\svg`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LibSVGTiny | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx) |

<a id="purpose-operations"></a>
## Разбор и растеризация векторного изображения

- [`image\svg\svgtiny_create`](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx#L46)
- [`image\svg\svgtiny_free`](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx#L47)
- [`image\svg\svgtiny_parse`](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx#L48)

<a id="example-capi_58bd4a7e8160fa7a"></a>
### Пример: `image\svg\svgtiny_parse`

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
| `diagram` | Новая диаграмма из `svgtiny_create`; до разбора убедитесь, что указатель ненулевой. |
| `buffer` | Ровно 108 ASCII-байтов: `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg>`. |
| `size` | `108` — Фактическое число байтов SVG без NUL. |
| `url` | Идентификатор примера `"lmx-test.svg"` с завершающим NUL; используемая реализация не загружает этот URL. |
| `width` | `16` — Резервная ширина области просмотра. |
| `height` | `8` — Резервная высота области просмотра. |

Условия примера:

- Требуется типизированное извлечение перечисления `svgtiny_code`. После просмотра фигур освободите диаграмму через `svgtiny_free`.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx)

[Все группы операторов](../operators.ru.md)
