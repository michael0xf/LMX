# bundles_extra:cute_tiled — method reference

Pinned source version: `1.06`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `cute_tiled_unset_flags`

Tile code `0x40000007` combines index 7 with a vertical flip flag. Looking up the image requires only the index bits.

```lm2
TileNumber:
    return: int
    run:
        int: encodedTile := 0x40000007
        return: document\map\cute_tiled\cute_tiled_unset_flags(encodedTile)
```

Clearing the flags gives 7. Keep the original code to recover the flip when drawing.

[`cute_tiled_unset_flags`](#method-capi_1ff8f679298e1845)

## Practical examples

- [Read a tile layer from a Tiled map](#scenario-more_systems_tiled_map)

## Function examples

[`cute_tiled_free_map`](#worked-capi_b46b2bb3d9a209b6)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e09e1a54bf4a5f1f"></a>
## `cute_tiled_free_external_tileset`

Free all dynamic memory associated with this external tileset.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tileset` | `@cute_tiled_tileset_t` | Parsed external tileset with tile definitions, image information and properties to release. † |

```c
void cute_tiled_free_external_tileset ( cute_tiled_tileset_t * tileset )
```

**Native result:** `void`.

**Call shape [`cute_tiled_free_external_tileset`](../document.lm2#L66796):**

```lm2
document\map\cute_tiled\cute_tiled_free_external_tileset(input_tileset)
```

**Implementation in header:** [cute_tiled.h:3173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3173) · [LMX adapter: document.lm2:66790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66790)

Source: [cute_tiled.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-186) · [LMX adapter: document.lm2:66790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66790) · [cute_tiled.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-189) · [LMX adapter: document.lm2:66790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66790)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b46b2bb3d9a209b6"></a>
## `cute_tiled_free_map`

Free all dynamic memory associated with this map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `map` | `@cute_tiled_map_t` | Parsed tile map containing map dimensions, tile sets, layers and object/property data. † |

```c
void cute_tiled_free_map ( cute_tiled_map_t * map )
```

**Native result:** `void`.

**Call shape [`cute_tiled_free_map`](../document.lm2#L66778):**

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

**Implementation in header:** [cute_tiled.h:3140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3140) · [LMX adapter: document.lm2:66772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66772)

Source: [cute_tiled.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-162) · [LMX adapter: document.lm2:66772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66772) · [cute_tiled.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-165) · [LMX adapter: document.lm2:66772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66772)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0a9c35c8175b407f"></a>
## `cute_tiled_get_flags`

Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Flags are stored in the GID array `data` for flipping the image. Retrieves all three flag types.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tile_data_gid` | `int` | Packed global tile identifier containing the tile number and flip bits. † |
| `flip_horizontal` | `@int` | Receives whether the tile is reflected horizontally. † |
| `flip_vertical` | `@int` | Receives whether the tile is reflected vertically. † |
| `flip_diagonal` | `@int` | Receives whether the tile has the diagonal-flip flag. † |

```c
static CUTE_TILED_INLINE void cute_tiled_get_flags ( int tile_data_gid , int * flip_horizontal , int * flip_vertical , int * flip_diagonal )
```

**Native result:** `CUTE_TILED_INLINE void`.

**Call shape [`cute_tiled_get_flags`](../document.lm2#L66767):**

```lm2
document\map\cute_tiled\cute_tiled_get_flags(input_tile_data_gid input_flip_horizontal input_flip_vertical input_flip_diagonal)
```

**Implementation in header:** [cute_tiled.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-328) · [LMX adapter: document.lm2:66755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66755)

Source: [cute_tiled.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-324) · [LMX adapter: document.lm2:66755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66755) · [cute_tiled.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-328) · [LMX adapter: document.lm2:66755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66755)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bacd8d415d2c5c6e"></a>
## `cute_tiled_load_external_tileset`

Load an external tileset from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mem_ctx` | `@` | Application context forwarded to the tile loader's allocation callbacks. † |

**LMX result type:** `@cute_tiled_tileset_t`.

```c
cute_tiled_tileset_t * cute_tiled_load_external_tileset ( const char * path , void * mem_ctx )
```

**Native result:** `cute_tiled_tileset_t *`.

**Call shape [`cute_tiled_load_external_tileset`](../document.lm2#L66721):**

```lm2
document\map\cute_tiled\cute_tiled_load_external_tileset(input_path input_mem_ctx)
```

<details>
<summary>Details from the library documentation</summary>

Please note this function is *entirely optional*, and only useful if you want to intentionally
load tilesets externally from your map. If so, please also consider defining
`CUTE_TILED_NO_EXTERNAL_TILESET_WARNING` to disable warnings about missing embedded tilesets.

</details>

**Implementation in header:** [cute_tiled.h:3146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3146) · [LMX adapter: document.lm2:66712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66712)

Source: [cute_tiled.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-167) · [LMX adapter: document.lm2:66712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66712) · [cute_tiled.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-175) · [LMX adapter: document.lm2:66712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66712)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f7d52b32b7b8e664"></a>
## `cute_tiled_load_external_tileset_from_memory`

Load an external tileset from memory. `mem_ctx` can be NULL. It is used for custom allocations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const: @` | JSON bytes of the tile map or external tileset to parse. † |
| `size_in_bytes` | `int` | Number of available JSON input bytes. † |
| `mem_ctx` | `@` | Application context forwarded to the tile loader's allocation callbacks. † |

**LMX result type:** `@cute_tiled_tileset_t`.

```c
cute_tiled_tileset_t * cute_tiled_load_external_tileset_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )
```

**Native result:** `cute_tiled_tileset_t *`.

**Call shape [`cute_tiled_load_external_tileset_from_memory`](../document.lm2#L66750):**

```lm2
document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(input_memory input_size_in_bytes input_mem_ctx)
```

<details>
<summary>Details from the library documentation</summary>

Please note this function is *entirely optional*, and only useful if you want to intentionally
load tilesets externally from your map. If so, please also consider defining
`CUTE_TILED_NO_EXTERNAL_TILESET_WARNING` to disable warnings about missing embedded tilesets.

</details>

**Implementation in header:** [cute_tiled.h:3163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3163) · [LMX adapter: document.lm2:66740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66740)

Source: [cute_tiled.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-177) · [LMX adapter: document.lm2:66740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66740) · [cute_tiled.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-184) · [LMX adapter: document.lm2:66740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66740)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_30a34d217c53af01"></a>
## `cute_tiled_load_map_from_file`

Load a map from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mem_ctx` | `@` | Application context forwarded to the tile loader's allocation callbacks. † |

**LMX result type:** `@cute_tiled_map_t`.

```c
cute_tiled_map_t * cute_tiled_load_map_from_file ( const char * path , void * mem_ctx )
```

**Native result:** `cute_tiled_map_t *`.

**Call shape [`cute_tiled_load_map_from_file`](../document.lm2#L66708):**

```lm2
document\map\cute_tiled\cute_tiled_load_map_from_file(input_path input_mem_ctx)
```

**Implementation in header:** [cute_tiled.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-1445) · [LMX adapter: document.lm2:66699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66699)

Source: [cute_tiled.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-146) · [LMX adapter: document.lm2:66699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66699) · [cute_tiled.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-150) · [LMX adapter: document.lm2:66699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66699)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_597aeaa91faaf2d4"></a>
## `cute_tiled_load_map_from_memory`

Load a map from memory. `mem_ctx` can be NULL. It is used for custom allocations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const: @` | JSON bytes of the tile map or external tileset to parse. † |
| `size_in_bytes` | `int` | Number of available JSON input bytes. † |
| `mem_ctx` | `@` | Application context forwarded to the tile loader's allocation callbacks. † |

**LMX result type:** `@cute_tiled_map_t`.

```c
cute_tiled_map_t * cute_tiled_load_map_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )
```

**Native result:** `cute_tiled_map_t *`.

**Call shape [`cute_tiled_load_map_from_memory`](../document.lm2#L66736):**

```lm2
document\map\cute_tiled\cute_tiled_load_map_from_memory(input_memory input_size_in_bytes input_mem_ctx)
```

**Implementation in header:** [cute_tiled.h:3091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3091) · [LMX adapter: document.lm2:66726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66726)

Source: [cute_tiled.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-152) · [LMX adapter: document.lm2:66726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66726) · [cute_tiled.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-155) · [LMX adapter: document.lm2:66726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66726)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=en&ref=main#line-1)


<a id="method-capi_62d9235ce830da8d"></a>
## `cute_tiled_reverse_layers`

Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `map` | `@cute_tiled_map_t` | Parsed tile map containing map dimensions, tile sets, layers and object/property data. † |

```c
void cute_tiled_reverse_layers ( cute_tiled_map_t * map )
```

**Native result:** `void`.

**Call shape [`cute_tiled_reverse_layers`](../document.lm2#L66785):**

```lm2
document\map\cute_tiled\cute_tiled_reverse_layers(input_map)
```

**Implementation in header:** [cute_tiled.h:3067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-3067) · [LMX adapter: document.lm2:66772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66772)

Source: [cute_tiled.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-157) · [LMX adapter: document.lm2:66772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66772) · [cute_tiled.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-160) · [LMX adapter: document.lm2:66772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66772)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1ff8f679298e1845"></a>
## `cute_tiled_unset_flags`

Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Unsets all of the image flipping flags in the higher bit of /p `tile_data_gid`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tile_data_gid` | `int` | Packed global tile identifier containing the tile number and flip bits. † |

**LMX result type:** `int`.

```c
static CUTE_TILED_INLINE int cute_tiled_unset_flags ( int tile_data_gid )
```

**Native result:** `CUTE_TILED_INLINE int`.

**LMX example:**

```lm2
document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
```

Expected result — `7`.

**Call shape [`cute_tiled_unset_flags`](../document.lm2#L66694):**

```lm2
document\map\cute_tiled\cute_tiled_unset_flags(input_tile_data_gid)
```

**Implementation in header:** [cute_tiled.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-318) · [LMX adapter: document.lm2:66687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66687)

Source: [cute_tiled.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-314) · [LMX adapter: document.lm2:66687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66687) · [cute_tiled.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_tiled.h&lang=en#line-318) · [LMX adapter: document.lm2:66687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66687)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game) · [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game) · [Repository: cute_tiled](https://github.com/RandyGaul/cute_headers)
