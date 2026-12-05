# Map data

Map data — the cute_tiled library.

[All operator groups](../operators.en.md)

Group: `document\map`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cute_tiled | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx) |

<a id="purpose-parsing"></a>
## Map data reading

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L77) — Free all dynamic memory associated with this external tileset.
- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L79) — Free all dynamic memory associated with this map.
- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L82) — Helper for processing tile data in /ref `cute_tiled_layer_t` `data`.
- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L87) — Load an external tileset from disk, placed into heap allocated memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L88) — Load an external tileset from memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L89) — Load a map from disk, placed into heap allocated memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L90) — Load a map from memory. mem_ctx can be NULL.
- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L120) — Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.
- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/catalog/bundles_extra_cute_tiled.lmx#L131) — Helper for processing tile data in /ref `cute_tiled_layer_t` `data`.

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

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lmx)

[All operator groups](../operators.en.md)
