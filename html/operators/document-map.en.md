# Map data

Map data — the cute_tiled library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\map`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_tiled | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L67350) | Read Tiled map/tileset documents and inspect layers, objects and tile identifiers. |

<a id="purpose-parsing"></a>
## Map data reading

A Tiled map contains layers, objects and tilesets. Loading creates a map object; tile GIDs contain separate flip flags, so extract those flags from the tile identifier.

| Arguments | Meaning and use |
| --- | --- |
| `mem_ctx`, `path`, `memory`, `size_in_bytes`, `map`, `tileset` | A file or in-memory JSON with its byte length; map/tileset selects a loaded object, and mem_ctx is passed to allocators. |
| `tile_data_gid`, `flip_horizontal`, `flip_vertical`, `flip_diagonal` | A tile GID containing flip bits. Output flip_* receives individual flags; unset_flags returns the tile number with those bits removed. |

- [`document\map\cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L67484)

  Free all dynamic memory associated with this external tileset.

  **Call shape [`cute_tiled_free_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L67484):**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_external_tileset(input_tileset)
  ```

  **Implementation in header:** [cute_tiled.h:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3173) · [LMX adapter: document.lm2:67478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67478)

  Source: [cute_tiled.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-186) · [LMX adapter: document.lm2:67478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67478) · [cute_tiled.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-189) · [LMX adapter: document.lm2:67478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67478)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_e09e1a54bf4a5f1f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L67466)

  Free all dynamic memory associated with this map.

  **Call shape [`cute_tiled_free_map`](../../docs/core_catalog/bindings/document.lm2#L67466):**

  ```lm2
  document\map\cute_tiled\cute_tiled_free_map(input_map)
  ```

  <a id="worked-capi_b46b2bb3d9a209b6"></a>
  **LMX example · `cute_tiled_free_map`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      document\map\cute_tiled\cute_tiled_free_map(map)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `cute_tiled_free_map`.

  **Implementation in header:** [cute_tiled.h:3140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3140) · [LMX adapter: document.lm2:67460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67460)

  Source: [cute_tiled.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-162) · [LMX adapter: document.lm2:67460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67460) · [cute_tiled.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-165) · [LMX adapter: document.lm2:67460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67460)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_b46b2bb3d9a209b6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L67455)

  Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Flags are stored in the GID array `data` for flipping the image. Retrieves all three flag types.

  **Call shape [`cute_tiled_get_flags`](../../docs/core_catalog/bindings/document.lm2#L67455):**

  ```lm2
  document\map\cute_tiled\cute_tiled_get_flags(input_tile_data_gid input_flip_horizontal input_flip_vertical input_flip_diagonal)
  ```

  **Implementation in header:** [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-328) · [LMX adapter: document.lm2:67445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67445)

  Source: [cute_tiled.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-324) · [LMX adapter: document.lm2:67445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67445) · [cute_tiled.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-328) · [LMX adapter: document.lm2:67445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67445)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_0a9c35c8175b407f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L67411)

  Load an external tileset from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_external_tileset`](../../docs/core_catalog/bindings/document.lm2#L67411):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset(input_path input_mem_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note this function is *entirely optional*, and only useful if you want to intentionally
  load tilesets externally from your map. If so, please also consider defining
  `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING` to disable warnings about missing embedded tilesets.

  </details>

  **Implementation in header:** [cute_tiled.h:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3146) · [LMX adapter: document.lm2:67402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67402)

  Source: [cute_tiled.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-167) · [LMX adapter: document.lm2:67402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67402) · [cute_tiled.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-175) · [LMX adapter: document.lm2:67402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67402)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_bacd8d415d2c5c6e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L67440)

  Load an external tileset from memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_external_tileset_from_memory`](../../docs/core_catalog/bindings/document.lm2#L67440):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note this function is *entirely optional*, and only useful if you want to intentionally
  load tilesets externally from your map. If so, please also consider defining
  `CUTE_TILED_NO_EXTERNAL_TILESET_WARNING` to disable warnings about missing embedded tilesets.

  </details>

  **Implementation in header:** [cute_tiled.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3163) · [LMX adapter: document.lm2:67430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67430)

  Source: [cute_tiled.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-177) · [LMX adapter: document.lm2:67430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67430) · [cute_tiled.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-184) · [LMX adapter: document.lm2:67430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67430)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_f7d52b32b7b8e664).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L67398)

  Load a map from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_map_from_file`](../../docs/core_catalog/bindings/document.lm2#L67398):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_file(input_path input_mem_ctx)
  ```

  **Implementation in header:** [cute_tiled.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-1445) · [LMX adapter: document.lm2:67389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67389)

  Source: [cute_tiled.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-146) · [LMX adapter: document.lm2:67389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67389) · [cute_tiled.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-150) · [LMX adapter: document.lm2:67389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67389)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_30a34d217c53af01).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L67426)

  Load a map from memory. `mem_ctx` can be NULL. It is used for custom allocations.

  **Call shape [`cute_tiled_load_map_from_memory`](../../docs/core_catalog/bindings/document.lm2#L67426):**

  ```lm2
  document\map\cute_tiled\cute_tiled_load_map_from_memory(input_memory input_size_in_bytes input_mem_ctx)
  ```

  **Implementation in header:** [cute_tiled.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3091) · [LMX adapter: document.lm2:67416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67416)

  Source: [cute_tiled.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-152) · [LMX adapter: document.lm2:67416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67416) · [cute_tiled.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-155) · [LMX adapter: document.lm2:67416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67416)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_597aeaa91faaf2d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_tiled_map"></a>
  **Read a tile layer from a Tiled map**

  Parse a Tiled JSON map two cells wide and one cell high. Its layer stores tile identifiers: images placed in map cells.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTiledMap:
      return: int
      run:
          []char: json := "{\"height\":1,\"width\":2,\"infinite\":false,\"orientation\":\"orthogonal\",\"tileheight\":16,\"tilewidth\":16,\"type\":\"map\",\"layers\":[{\"data\":[1,2],\"height\":1,\"width\":2,\"name\":\"ground\",\"opacity\":1,\"type\":\"tilelayer\",\"visible\":true,\"x\":0,\"y\":0}],\"tilesets\":[]}"
          @document\map\cute_tiled\cute_tiled_map_t: map := document\map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
          Standard\assert(map != 0 && map\width = 2 && map\height = 1)
          Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
          Standard\assert(map\layers != 0 && map\layers\data_count = 2)
          Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
          document\map\cute_tiled\cute_tiled_free_map(map)
          Standard\puts("Tiled: 2x1 cells, tile IDs 1 and 2")
          return: 0
  ```

  The result has dimensions 2 × 1, 16 × 16 tiles and identifiers 1 and 2. One call releases the parsed map.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=en&ref=main#line-1)

- [`document\map\cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L67473)

  Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.

  **Call shape [`cute_tiled_reverse_layers`](../../docs/core_catalog/bindings/document.lm2#L67473):**

  ```lm2
  document\map\cute_tiled\cute_tiled_reverse_layers(input_map)
  ```

  **Implementation in header:** [cute_tiled.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3067) · [LMX adapter: document.lm2:67460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67460)

  Source: [cute_tiled.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-157) · [LMX adapter: document.lm2:67460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67460) · [cute_tiled.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-160) · [LMX adapter: document.lm2:67460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67460)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_62d9235ce830da8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

- [`document\map\cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L67384)

  Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Unsets all of the image flipping flags in the higher bit of /p `tile_data_gid`.

  **LMX example:**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
  ```

  Expected result — `7`.

  **Call shape [`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/document.lm2#L67384):**

  ```lm2
  document\map\cute_tiled\cute_tiled_unset_flags(input_tile_data_gid)
  ```

  **Implementation in header:** [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-318) · [LMX adapter: document.lm2:67377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67377)

  Source: [cute_tiled.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-314) · [LMX adapter: document.lm2:67377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67377) · [cute_tiled.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-318) · [LMX adapter: document.lm2:67377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67377)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_1ff8f679298e1845).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_1ff8f679298e1845"></a>
### LMX example · `cute_tiled_unset_flags`

Tile code `0x40000007` combines index 7 with a vertical flip flag. Looking up the image requires only the index bits.

```lm2
TileNumber:
    return: int
    run:
        int: encodedTile := 0x40000007
        return: document\map\cute_tiled\cute_tiled_unset_flags(encodedTile)
```

Clearing the flags gives 7. Keep the original code to recover the flip when drawing.

[`cute_tiled_unset_flags`](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#method-capi_1ff8f679298e1845) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_tiled.help.lm2#L59)

**Practical examples**

- [Read a tile layer from a Tiled map](../../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#scenario-more_systems_tiled_map)
