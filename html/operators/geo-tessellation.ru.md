# Разбиение геометрических фигур

Разбиение геометрических фигур — библиотека libtess2.

[Все группы операторов](../operators.ru.md)

Группа: `geo\tessellation`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libtess2 | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libtess2.lm3) | [Каталог](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx) |

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

- [`geo\tessellation\tessAddContour`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L45) — Добавить контур для тесселяции.
- [`geo\tessellation\tessDeleteTess`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L46) — Удалить тесселятор.
- [`geo\tessellation\tessGetElementCount`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L47) — Получить число элементов результата тесселяции.
- [`geo\tessellation\tessGetElements`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L48) — Получить указатель на первый элемент.
- [`geo\tessellation\tessGetStatus`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L49)
- [`geo\tessellation\tessGetVertexCount`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L50) — Получить число вершин результата тесселяции.
- [`geo\tessellation\tessGetVertexIndices`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L51) — Получить указатель на первый индекс вершины.
- [`geo\tessellation\tessGetVertices`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L52) — Получить указатель на первую координату первой вершины.
- [`geo\tessellation\tessNewTess`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L53) — Создать тесселятор.
- [`geo\tessellation\tessSetOption`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L54) — Включить или отключить дополнительные параметры тесселяции.
- [`geo\tessellation\tessTesselate`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L55) — Выполнить тесселяцию контуров.

<a id="example-capi_91d3e09bf582cb8b"></a>
### Пример: `geo\tessellation\tessGetElementCount`

Тесселяция треугольника (0,0), (1,0), (0,1) с получением одного треугольного элемента.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libtess2\capi_91d3e09bf582cb8b(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_tess` | Живой `TESStesselator` после `tessAddContour` с тремя двумерными вершинами и успешного `tessTesselate` с `TESS_WINDING_ODD`, `TESS_POLYGONS`, `polySize = 3` и `vertexSize = 2`. |

Условия примера:

- Успешно создайте тесселятор и перед чтением количества выходных элементов проверьте, что `tessTesselate` вернул 1. Используйте выбранное представление `TESSreal` и правильный шаг вершин.
- Тесселятор владеет созданными массивами вершин и индексов. Сохраняйте его при чтении результатов и уничтожьте через `tessDeleteTess`.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx)

[Все группы операторов](../operators.ru.md)
