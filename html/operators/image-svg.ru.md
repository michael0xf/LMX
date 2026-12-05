# Векторные изображения SVG

Векторные изображения SVG — библиотека LibSVGTiny.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\svg`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibSVGTiny | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3) | Разбор поддерживаемого подмножества SVG в диаграмму путей, текста и цветов с явным владением диаграммой. |

<a id="purpose-operations"></a>
## Разбор SVG в векторные фигуры

Парсер SVG создаёт набор векторных фигур и путей. Сначала выделите diagram, разберите текст и используйте полученную геометрию; после обработки освободите diagram вместе с его фигурами.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `width`, `height` | Размер viewport в пикселях, используемый при разборе SVG. |
| `diagram`, `svg` | Описание диаграммы для заполнения или освобождения. |
| `buffer`, `size` | Исходные байты SVG и их длина. |
| `url` | Базовый адрес документа. |

- [`image\svg\svgtiny_create`](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3#L36)
- [`image\svg\svgtiny_free`](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3#L47)
- [`image\svg\svgtiny_parse`](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3#L59)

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

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx#L70) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx#L107)

[Все группы операторов](../operators.ru.md)
