# bundles_extra:cute_tiled — method reference

Pinned source version: `1.06`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e09e1a54bf4a5f1f"></a>
## `cute_tiled_free_external_tileset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tileset` | `cute_tiled_tileset_t *` | Parameter of the source C declaration. |

```c
void cute_tiled_free_external_tileset ( cute_tiled_tileset_t * tileset )
```

Free all dynamic memory associated with this external tileset.

**Native result:** `void`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_free_external_tileset(tileset := input_tileset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L186) · [cute_tiled.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L189)


<a id="method-capi_b46b2bb3d9a209b6"></a>
## `cute_tiled_free_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `map` | `cute_tiled_map_t *` | Parameter of the source C declaration. |

```c
void cute_tiled_free_map ( cute_tiled_map_t * map )
```

Free all dynamic memory associated with this map.

**Native result:** `void`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_free_map(map := input_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L162) · [cute_tiled.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L165)


<a id="method-capi_0a9c35c8175b407f"></a>
## `cute_tiled_get_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tile_data_gid` | `int` | Parameter of the source C declaration. |
| `flip_horizontal` | `int *` | Parameter of the source C declaration. |
| `flip_vertical` | `int *` | Parameter of the source C declaration. |
| `flip_diagonal` | `int *` | Parameter of the source C declaration. |

```c
static CUTE_TILED_INLINE void cute_tiled_get_flags ( int tile_data_gid , int * flip_horizontal , int * flip_vertical , int * flip_diagonal )
```

Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Flags are stored in the GID array `data` for flipping the image. Retrieves all three flag types.

**Native result:** `CUTE_TILED_INLINE void`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_get_flags(tile_data_gid := input_tile_data_gid; flip_horizontal := input_flip_horizontal; flip_vertical := input_flip_vertical; flip_diagonal := input_flip_diagonal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L324) · [cute_tiled.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L328)


<a id="method-capi_bacd8d415d2c5c6e"></a>
## `cute_tiled_load_external_tileset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `mem_ctx` | `void *` | Parameter of the source C declaration. |

```c
cute_tiled_tileset_t * cute_tiled_load_external_tileset ( const char * path , void * mem_ctx )
```

Load an external tileset from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

Please note this function is *entirely optional*, and only useful if you want to intentionally
load tilesets externally from your map. If so, please also consider defining
`CUTE_TILED_NO_EXTERNAL_TILESET_WARNING` to disable warnings about missing embedded tilesets.

**Native result:** `cute_tiled_tileset_t *`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_load_external_tileset(path := input_path; mem_ctx := input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L167) · [cute_tiled.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L175)


<a id="method-capi_f7d52b32b7b8e664"></a>
## `cute_tiled_load_external_tileset_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memory` | `const void *` | Parameter of the source C declaration. |
| `size_in_bytes` | `int` | Parameter of the source C declaration. |
| `mem_ctx` | `void *` | Parameter of the source C declaration. |

```c
cute_tiled_tileset_t * cute_tiled_load_external_tileset_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )
```

Load an external tileset from memory. `mem_ctx` can be NULL. It is used for custom allocations.

Please note this function is *entirely optional*, and only useful if you want to intentionally
load tilesets externally from your map. If so, please also consider defining
`CUTE_TILED_NO_EXTERNAL_TILESET_WARNING` to disable warnings about missing embedded tilesets.

**Native result:** `cute_tiled_tileset_t *`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_load_external_tileset_from_memory(memory := input_memory; size_in_bytes := input_size_in_bytes; mem_ctx := input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L177) · [cute_tiled.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L184)


<a id="method-capi_30a34d217c53af01"></a>
## `cute_tiled_load_map_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `mem_ctx` | `void *` | Parameter of the source C declaration. |

```c
cute_tiled_map_t * cute_tiled_load_map_from_file ( const char * path , void * mem_ctx )
```

Load a map from disk, placed into heap allocated memory. `mem_ctx` can be NULL. It is used for custom allocations.

**Native result:** `cute_tiled_map_t *`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_load_map_from_file(path := input_path; mem_ctx := input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L146) · [cute_tiled.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L150)


<a id="method-capi_597aeaa91faaf2d4"></a>
## `cute_tiled_load_map_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memory` | `const void *` | Parameter of the source C declaration. |
| `size_in_bytes` | `int` | Parameter of the source C declaration. |
| `mem_ctx` | `void *` | Parameter of the source C declaration. |

```c
cute_tiled_map_t * cute_tiled_load_map_from_memory ( const void * memory , int size_in_bytes , void * mem_ctx )
```

Load a map from memory. `mem_ctx` can be NULL. It is used for custom allocations.

**Native result:** `cute_tiled_map_t *`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_load_map_from_memory(memory := input_memory; size_in_bytes := input_size_in_bytes; mem_ctx := input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L152) · [cute_tiled.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L155)


<a id="method-capi_62d9235ce830da8d"></a>
## `cute_tiled_reverse_layers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `map` | `cute_tiled_map_t *` | Parameter of the source C declaration. |

```c
void cute_tiled_reverse_layers ( cute_tiled_map_t * map )
```

Reverses the layers order, so they appear in reverse-order from what is shown in the Tiled editor.

**Native result:** `void`.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_reverse_layers(map := input_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L157) · [cute_tiled.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L160)


<a id="method-capi_1ff8f679298e1845"></a>
## `cute_tiled_unset_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tile_data_gid` | `int` | Parameter of the source C declaration. |

```c
static CUTE_TILED_INLINE int cute_tiled_unset_flags ( int tile_data_gid )
```

Helper for processing tile data in /ref `cute_tiled_layer_t` `data`. Unsets all of the image flipping flags in the higher bit of /p `tile_data_gid`.

**Native result:** `CUTE_TILED_INLINE int`.

**LMX example:**

```lm2
document\map\cute_tiled\cute_tiled_unset_flags(1073741831)
```

Source-grounded example from the component help. Expected result: 7. Execution: NOT_RUN.

**Call shape:**

```lm2
document\map\cute_tiled\cute_tiled_unset_flags(tile_data_gid := input_tile_data_gid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_tiled.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L314) · [cute_tiled.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_tiled.h#L318)
