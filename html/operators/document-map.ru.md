# Картографические данные

Картографические данные — библиотека cute_tiled.

[Все группы операторов](../operators.ru.md)

Группа: `document\map`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_tiled | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3) | Чтение карт и наборов тайлов Tiled, просмотр слоёв, объектов и идентификаторов тайлов. |

<a id="purpose-parsing"></a>
## Чтение картографических данных

Tiled-карта содержит слои, объекты и наборы тайлов. Загрузка создаёт объект карты; в GID тайла отдельные биты задают отражение, поэтому флаги отделяют от собственно номера тайла.

- `document\map\cute_tiled_free_external_tileset` — Освободить всю динамическую память внешнего набора тайлов.
- `document\map\cute_tiled_free_map` — Освободить всю динамическую память карты.
- `document\map\cute_tiled_get_flags` — Обработать данные тайлов в поле data структуры cute_tiled_layer_t.
- `document\map\cute_tiled_load_external_tileset` — Загрузить внешний набор тайлов с диска в динамически выделенную память; mem_ctx может быть NULL.
- `document\map\cute_tiled_load_external_tileset_from_memory` — Загрузить внешний набор тайлов из памяти; mem_ctx может быть NULL.
- `document\map\cute_tiled_load_map_from_file` — Загрузить карту с диска в динамически выделенную память; mem_ctx может быть NULL.
- `document\map\cute_tiled_load_map_from_memory` — Загрузить карту из памяти; mem_ctx может быть NULL.
- `document\map\cute_tiled_reverse_layers` — Развернуть порядок слоёв относительно порядка в редакторе Tiled.
- `document\map\cute_tiled_unset_flags` — Обработать данные тайлов в поле data структуры cute_tiled_layer_t.

<a id="example-capi_1ff8f679298e1845"></a>
### Пример: `document\map\cute_tiled_unset_flags`

Удаление бита вертикального отражения из GID тайла 0x40000007.

```lmx
Examples:
    usage:
        int: tile_data_gid 1073741831
        return: int
        run:
            return: C99Direct_capi_1ff8f679298e1845\invoke(tile_data_gid := tile_data_gid)
```

В проверке примера ожидается: `7`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx#L55)

Проверки в справке охватывают следующие входные значения:

| Аргументы | Результат |
| --- | --- |
| `tile_data_gid := 1073741831` | `7` |
| `tile_data_gid := 7` | `7` |

[Все группы операторов](../operators.ru.md)
