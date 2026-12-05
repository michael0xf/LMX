# Картографические данные

Картографические данные — библиотека cute_tiled.

[Все группы операторов](../operators.ru.md)

Группа: `document\map`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_tiled | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx) |

<a id="purpose-parsing"></a>
## Чтение картографических данных

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L77) — Освободить всю динамическую память внешнего набора тайлов.
- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L79) — Освободить всю динамическую память карты.
- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L82) — Обработать данные тайлов в поле data структуры cute_tiled_layer_t.
- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L87) — Загрузить внешний набор тайлов с диска в динамически выделенную память; mem_ctx может быть NULL.
- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L88) — Загрузить внешний набор тайлов из памяти; mem_ctx может быть NULL.
- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L89) — Загрузить карту с диска в динамически выделенную память; mem_ctx может быть NULL.
- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L90) — Загрузить карту из памяти; mem_ctx может быть NULL.
- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L120) — Развернуть порядок слоёв относительно порядка в редакторе Tiled.
- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L131) — Обработать данные тайлов в поле data структуры cute_tiled_layer_t.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx)

[Все группы операторов](../operators.ru.md)
