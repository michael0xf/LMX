# Разбиение геометрических фигур

Разбиение геометрических фигур — библиотека libtess2.

[Все группы операторов](../operators.ru.md)

Группа: `geo\tessellation`.

Тесселяция превращает контуры в вершины и индексы элементов. Создайте тесселятор, добавьте контуры, выберите правило обхода и тип результата, затем прочитайте массивы вершин и элементов перед освобождением объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libtess2 | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libtess2.lm3) | Тесселяция многоугольников формирует вершины и индексы элементов по выбранному правилу заполнения контуров (winding rule). |

<a id="purpose-projection"></a>
## Контуры и результат тесселяции

`tessAddContour` принимает один контур, `tessTesselate` строит результат, а `tessGetVertices` и `tessGetElements` предоставляют его массивы. Формат элементов зависит от выбранного типа тесселяции.

- `geo\tessellation\tessAddContour` — Добавить контур для тесселяции.
- `geo\tessellation\tessDeleteTess` — Удалить тесселятор.
- `geo\tessellation\tessGetElementCount` — Получить число элементов результата тесселяции.
- `geo\tessellation\tessGetElements` — Получить указатель на первый элемент.
- `geo\tessellation\tessGetStatus`
- `geo\tessellation\tessGetVertexCount` — Получить число вершин результата тесселяции.
- `geo\tessellation\tessGetVertexIndices` — Получить указатель на первый индекс вершины.
- `geo\tessellation\tessGetVertices` — Получить указатель на первую координату первой вершины.
- `geo\tessellation\tessNewTess` — Создать тесселятор.
- `geo\tessellation\tessSetOption` — Включить или отключить дополнительные параметры тесселяции.
- `geo\tessellation\tessTesselate` — Выполнить тесселяцию контуров.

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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx#L62)


[Все группы операторов](../operators.ru.md)
