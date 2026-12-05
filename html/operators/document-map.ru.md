# Картографические данные

[Все группы операторов](../operators.ru.md)

Группа: `document\map`.

<a id="library-bundles-extra-cute-tiled"></a>
## cute_tiled

Чтение карт и наборов тайлов Tiled, просмотр слоёв, объектов и идентификаторов тайлов. Загруженная карта владеет разобранными данными и освобождается своей операцией free.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx)

### Пример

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

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\map\cute_tiled_free_external_tileset`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L189) | Free all dynamic memory associated with this external tileset. `void cute_tiled_free_external_tileset ( cute_tiled_tileset_t * tileset )` |
| [`document\map\cute_tiled_free_map`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L165) | Free all dynamic memory associated with this map. `void cute_tiled_free_map ( cute_tiled_map_t * map )` |
| [`document\map\cute_tiled_get_flags`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L328) | Helper for processing tile data in /ref \`cute\_tiled\_layer\_t\` \`data\`. `static CUTE_TILED_INLINE void cute_tiled_get_flags ( int tile_data_gid , int * flip_horizontal , int * flip_vertical , int * flip_diagonal )` |
| [`document\map\cute_tiled_load_external_tileset`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L175) | Load an external tileset from disk, placed into heap allocated memory. mem\_ctx can be NULL. `cute_tiled_tileset_t * cute_tiled_load_external_tileset ( const char * path , void * mem_ctx )` |
| [`document\map\cute_tiled_load_external_tileset_from_memory`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L184) | Load an external tileset from memory. mem\_ctx can be NULL. `cute_tiled_tileset_t * cute_tiled_load_external_tileset_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )` |
| [`document\map\cute_tiled_load_map_from_file`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L150) | Load a map from disk, placed into heap allocated memory. mem\_ctx can be NULL. `cute_tiled_map_t * cute_tiled_load_map_from_file ( const char * path , void * mem_ctx )` |
| [`document\map\cute_tiled_load_map_from_memory`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L155) | Load a map from memory. mem\_ctx can be NULL. `cute_tiled_map_t * cute_tiled_load_map_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )` |
| [`document\map\cute_tiled_reverse_layers`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L160) | Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor. `void cute_tiled_reverse_layers ( cute_tiled_map_t * map )` |
| [`document\map\cute_tiled_unset_flags`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L318) | Helper for processing tile data in /ref \`cute\_tiled\_layer\_t\` \`data\`. `static CUTE_TILED_INLINE int cute_tiled_unset_flags ( int tile_data_gid )` |

[Все группы операторов](../operators.ru.md)
