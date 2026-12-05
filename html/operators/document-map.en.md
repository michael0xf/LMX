# Map data

Map data — the cute_tiled library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\map`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_tiled | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3) | Read Tiled map/tileset documents and inspect layers, objects and tile identifiers. |

<a id="purpose-parsing"></a>
## Map data reading

A Tiled map contains layers, objects and tilesets. Loading creates a map object; tile GIDs contain separate flip flags, so extract those flags from the tile identifier.

| Arguments | Meaning and use |
| --- | --- |
| `mem_ctx`, `path`, `memory`, `size_in_bytes`, `map`, `tileset` | A file or in-memory JSON with its byte length; map/tileset selects a loaded object, and mem_ctx is passed to allocators. |
| `tile_data_gid`, `flip_horizontal`, `flip_vertical`, `flip_diagonal` | A tile GID containing flip bits. Output flip_* receives individual flags; unset_flags returns the tile number with those bits removed. |

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L92) — Free all dynamic memory associated with this external tileset.
- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L104) — Free all dynamic memory associated with this map.
- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L116) — Helper for processing tile data in /ref `cute_tiled_layer_t` `data`.
- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L131) — Load an external tileset from disk, placed into heap allocated memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L144) — Load an external tileset from memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L158) — Load a map from disk, placed into heap allocated memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L171) — Load a map from memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L185) — Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.
- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3#L82) — Helper for processing tile data in /ref `cute_tiled_layer_t` `data`.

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
