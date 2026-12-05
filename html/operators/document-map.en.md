# Map data

Map data — the cute_tiled library.

[All operator groups](../operators.en.md)

Group: `document\map`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_tiled | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3) | Read Tiled map/tileset documents and inspect layers, objects and tile identifiers. |

<a id="purpose-parsing"></a>
## Map data reading

A Tiled map contains layers, objects and tilesets. Loading creates a map object; tile GIDs contain separate flip flags, so extract those flags from the tile identifier.

- `document\map\cute_tiled_free_external_tileset` — Free all dynamic memory associated with this external tileset.
- `document\map\cute_tiled_free_map` — Free all dynamic memory associated with this map.
- `document\map\cute_tiled_get_flags` — Helper for processing tile data in /ref `cute_tiled_layer_t` `data`.
- `document\map\cute_tiled_load_external_tileset` — Load an external tileset from disk, placed into heap allocated memory. mem_ctx can be NULL.
- `document\map\cute_tiled_load_external_tileset_from_memory` — Load an external tileset from memory. mem_ctx can be NULL.
- `document\map\cute_tiled_load_map_from_file` — Load a map from disk, placed into heap allocated memory. mem_ctx can be NULL.
- `document\map\cute_tiled_load_map_from_memory` — Load a map from memory. mem_ctx can be NULL.
- `document\map\cute_tiled_reverse_layers` — Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.
- `document\map\cute_tiled_unset_flags` — Helper for processing tile data in /ref `cute_tiled_layer_t` `data`.

<a id="example-capi_1ff8f679298e1845"></a>
### Example: `document\map\cute_tiled_unset_flags`

Remove the vertical-flip bit from tile GID 0x40000007.

```lmx
Examples:
    usage:
        int: tile_data_gid 1073741831
        return: int
        run:
            return: C99Direct_capi_1ff8f679298e1845\invoke(tile_data_gid := tile_data_gid)
```

The example check expects: `7`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx#L55)

The help tests cover these input values:

| Arguments | Result |
| --- | --- |
| `tile_data_gid := 1073741831` | `7` |
| `tile_data_gid := 7` | `7` |

[All operator groups](../operators.en.md)
