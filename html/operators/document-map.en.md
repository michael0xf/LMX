# Map data

Map data — the cute_tiled library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\map`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_tiled | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66612) | Read Tiled map/tileset documents and inspect layers, objects and tile identifiers. |

<a id="purpose-parsing"></a>
## Map data reading

A Tiled map contains layers, objects and tilesets. Loading creates a map object; tile GIDs contain separate flip flags, so extract those flags from the tile identifier.

| Arguments | Meaning and use |
| --- | --- |
| `mem_ctx`, `path`, `memory`, `size_in_bytes`, `map`, `tileset` | A file or in-memory JSON with its byte length; map/tileset selects a loaded object, and mem_ctx is passed to allocators. |
| `tile_data_gid`, `flip_horizontal`, `flip_vertical`, `flip_diagonal` | A tile GID containing flip bits. Output flip_* receives individual flags; unset_flags returns the tile number with those bits removed. |

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66741)

  Free all dynamic memory associated with this external tileset.

  **Call shape [`cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66741):**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_external_tileset(input_tileset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3173)

  Source: [cute_tiled.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L186) · [cute_tiled.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_e09e1a54bf4a5f1f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L66725)

  Free all dynamic memory associated with this map.

  **Call shape [`cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L66725):**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_map(input_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:3140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3140)

  Source: [cute_tiled.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L162) · [cute_tiled.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_b46b2bb3d9a209b6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L66715)

  Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Flags are stored in the GID array `data` for flipping the image. Retrieves all three flag types.

  **Call shape [`cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L66715):**

  ```lm2
  document\map\cute_tiled\cute_tiled_get_flags(input_tile_data_gid input_flip_horizontal input_flip_vertical input_flip_diagonal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-328)

  Source: [cute_tiled.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L324) · [cute_tiled.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_0a9c35c8175b407f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66669)

  Load an external tileset from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L66669):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset(input_path input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3146)

  Source: [cute_tiled.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L167) · [cute_tiled.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_bacd8d415d2c5c6e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66698)

  Load an external tileset from memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66698):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3163)

  Source: [cute_tiled.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L177) · [cute_tiled.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_f7d52b32b7b8e664).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L66656)

  Load a map from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L66656):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_file(input_path input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-1445)

  Source: [cute_tiled.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L146) · [cute_tiled.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_30a34d217c53af01).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66684)

  Load a map from memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L66684):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3091)

  Source: [cute_tiled.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L152) · [cute_tiled.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_597aeaa91faaf2d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L66731)

  Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.

  **Call shape [`cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L66731):**

  ```lm2
  document\map\cute_tiled\cute_tiled_reverse_layers(input_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3067)

  Source: [cute_tiled.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L157) · [cute_tiled.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_62d9235ce830da8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L66642)

  Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Unsets all of the image flipping flags in the higher bit of /p `tile_data_gid`.

  **LMX example:**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
  ```

  Source-grounded example from the component help. Expected result: 7. Execution: NOT_RUN.

  **Call shape [`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L66642):**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(input_tile_data_gid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-318)

  Source: [cute_tiled.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L314) · [cute_tiled.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_1ff8f679298e1845).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_1ff8f679298e1845"></a>
### Example: `document\map\cute_tiled_unset_flags`

Remove the vertical-flip bit from tile GID 0x40000007.

```lm2
Examples:
    usage:
        int: tile_data_gid 1073741831
        return: int
        run:
            return: document\map\cute_tiled_unset_flags(tile_data_gid)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_bundles_extra_cute_tiled\Examples\usage\run()
```

The check expects the native result: `7`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L54)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `1073741831` | `7` |
| `7` | `7` |
