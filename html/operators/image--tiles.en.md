# Tiles, voxels and connectivity

Tiles, voxels and connectivity — the cute_png and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | PNG processing and DEFLATE decompression. |

<a id="purpose-tiles"></a>
## Tiles, voxels and connectivity

Tile maps reuse image fragments, an atlas packs fragments into one image, and a voxel grid describes a volume. Connectivity queries answer a separate question: whether two cells are connected by an allowed path.

<a id="family-tiles-atlas"></a>
### Building an atlas

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `atlasWidth`, `atlasHeight` | Atlas width and height in pixels. |
| `pngs`, `png_count` | Source-image array and image count. |
| `imgs_out` | Output placement descriptions; provide one entry per input image. |

- [`image\cp_make_atlas`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L311)

<a id="family-tiles-connect"></a>
### Cell connectivity

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `g`, `map`, `w`, `h` | Connectivity grid, source map and its dimensions. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2` | Coordinates of one cell or the two cells being tested. |
| `solid` | Whether an updated cell is solid. |

- [`image\stbcc_get_unique_id`](../../docs/core_catalog/bindings/base_stb.lm3#L2955)
- [`image\stbcc_grid_sizeof`](../../docs/core_catalog/bindings/base_stb.lm3#L2969)
- [`image\stbcc_init_grid`](../../docs/core_catalog/bindings/base_stb.lm3#L2980)
- [`image\stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/base_stb.lm3#L2995)
- [`image\stbcc_update_batch_begin`](../../docs/core_catalog/bindings/base_stb.lm3#L3025)
- [`image\stbcc_update_batch_end`](../../docs/core_catalog/bindings/base_stb.lm3#L3037)
- [`image\stbcc_update_grid`](../../docs/core_catalog/bindings/base_stb.lm3#L3049)
- [`image\stbcc_query_grid_open`](../../docs/core_catalog/bindings/base_stb.lm3#L3011)

<a id="family-tiles-tiles"></a>
### Creating and using tiles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c`, `ts` | Generation settings and tile set. |
| `data`, `pixels`, `w`, `h`, `stride_in_bytes` | Pixel data, image dimensions and byte row stride. |
| `weighting` | Weights used to select tile variants. |

- [`image\stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/base_stb.lm3#L3284)
- [`image\stbhw_free_tileset`](../../docs/core_catalog/bindings/base_stb.lm3#L3300)
- [`image\stbhw_generate_image`](../../docs/core_catalog/bindings/base_stb.lm3#L3312)
- [`image\stbhw_get_last_error`](../../docs/core_catalog/bindings/base_stb.lm3#L3329)
- [`image\stbhw_get_template_size`](../../docs/core_catalog/bindings/base_stb.lm3#L3340)
- [`image\stbhw_make_template`](../../docs/core_catalog/bindings/base_stb.lm3#L3354)

<a id="family-tiles-voxel"></a>
### Voxel blocks and meshes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `info`, `uniform` | uniform selects a shader parameter; info receives information needed to set it. |
| `mm`, `mesh` | Mesh builder and selected mesh index. |
| `x`, `y`, `z`, `x0`, `y0`, `z0`, `x1`, `y1`, `z1` | Coordinates and bounds of the voxel block. |
| `buffer`, `len`, `slot` | Mesh output buffer, its size and buffer slot. |
| `x_stride_in_elements`, `y_stride_in_elements` | Input-grid strides along the axes in elements. |
| `transform` | Output mesh transform and required-uniform description. |

- [`image\stbvox_get_buffer_count`](../../docs/core_catalog/bindings/base_stb.lm3#L6314)
- [`image\stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/base_stb.lm3#L6326)
- [`image\stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/base_stb.lm3#L6339)
- [`image\stbvox_get_input_description`](../../docs/core_catalog/bindings/base_stb.lm3#L6361)
- [`image\stbvox_get_quad_count`](../../docs/core_catalog/bindings/base_stb.lm3#L6373)
- [`image\stbvox_get_transform`](../../docs/core_catalog/bindings/base_stb.lm3#L6386)
- [`image\stbvox_get_uniform_info`](../../docs/core_catalog/bindings/base_stb.lm3#L6399)
- [`image\stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/base_stb.lm3#L6412)
- [`image\stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/base_stb.lm3#L6423)
- [`image\stbvox_make_mesh`](../../docs/core_catalog/bindings/base_stb.lm3#L6435)
- [`image\stbvox_reset_buffers`](../../docs/core_catalog/bindings/base_stb.lm3#L6447)
- [`image\stbvox_set_buffer`](../../docs/core_catalog/bindings/base_stb.lm3#L6459)
- [`image\stbvox_set_default_mesh`](../../docs/core_catalog/bindings/base_stb.lm3#L6475)
- [`image\stbvox_set_input_range`](../../docs/core_catalog/bindings/base_stb.lm3#L6488)
- [`image\stbvox_set_input_stride`](../../docs/core_catalog/bindings/base_stb.lm3#L6506)
- [`image\stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/base_stb.lm3#L6520)

<a id="family-tiles-editor"></a>
### Tile-map editing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tm`, `map_x`, `map_y`, `map_layers`, `max_x`, `max_y`, `max_tiles` | Editor map, dimensions, layers and tile-set capacity. |
| `x`, `y`, `destx`, `desty`, `tile`, `id`, `layer`, `layermask`, `n`, `category`, `layername`, `val` | Cell coordinates, tile, layer and the property being changed. |
| `sdl_event`, `act`, `down`, `left`, `right`, `shifted`, `scrollkey`, `vscroll` | Input event, editor action and keyboard/button state. |
| `x0`, `y0`, `x1`, `y1`, `xoffset`, `yoffset`, `xscale`, `yscale`, `spacing_x`, `spacing_y`, `palette_spacing_x`, `palette_spacing_y` | Display region, offsets, scale and tile spacing in the map and palette. |
| `time_in_seconds_since_last_frame` | Elapsed seconds since the previous frame. |

- [`image\stbte_action`](../../docs/core_catalog/bindings/base_stb.lm3#L4915)
- [`image\stbte_clear_map`](../../docs/core_catalog/bindings/base_stb.lm3#L4928)
- [`image\stbte_create_map`](../../docs/core_catalog/bindings/base_stb.lm3#L4940)
- [`image\stbte_define_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L4957)
- [`image\stbte_draw`](../../docs/core_catalog/bindings/base_stb.lm3#L4972)
- [`image\stbte_get_dimensions`](../../docs/core_catalog/bindings/base_stb.lm3#L4984)
- [`image\stbte_get_link`](../../docs/core_catalog/bindings/base_stb.lm3#L4998)
- [`image\stbte_get_properties`](../../docs/core_catalog/bindings/base_stb.lm3#L5014)
- [`image\stbte_get_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L5028)
- [`image\stbte_mouse_button`](../../docs/core_catalog/bindings/base_stb.lm3#L5042)
- [`image\stbte_mouse_move`](../../docs/core_catalog/bindings/base_stb.lm3#L5060)
- [`image\stbte_mouse_sdl`](../../docs/core_catalog/bindings/base_stb.lm3#L5076)
- [`image\stbte_mouse_wheel`](../../docs/core_catalog/bindings/base_stb.lm3#L5093)
- [`image\stbte_set_background_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L5108)
- [`image\stbte_set_dimensions`](../../docs/core_catalog/bindings/base_stb.lm3#L5121)
- [`image\stbte_set_display`](../../docs/core_catalog/bindings/base_stb.lm3#L5135)
- [`image\stbte_set_layername`](../../docs/core_catalog/bindings/base_stb.lm3#L5150)
- [`image\stbte_set_link`](../../docs/core_catalog/bindings/base_stb.lm3#L5164)
- [`image\stbte_set_property`](../../docs/core_catalog/bindings/base_stb.lm3#L5180)
- [`image\stbte_set_sidewidths`](../../docs/core_catalog/bindings/base_stb.lm3#L5196)
- [`image\stbte_set_spacing`](../../docs/core_catalog/bindings/base_stb.lm3#L5209)
- [`image\stbte_set_tile`](../../docs/core_catalog/bindings/base_stb.lm3#L5225)
- [`image\stbte_tick`](../../docs/core_catalog/bindings/base_stb.lm3#L5241)

[All operator groups](../operators.en.md) · [Images](image.en.md)
