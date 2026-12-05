# Tiles, voxels and connectivity

Tiles, voxels and connectivity — the cute_png and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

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

- `image\cp_make_atlas`

<a id="family-tiles-connect"></a>
### Cell connectivity

- `image\stbcc_get_unique_id`
- `image\stbcc_grid_sizeof`
- `image\stbcc_init_grid`
- `image\stbcc_query_grid_node_connection`
- `image\stbcc_update_batch_begin`
- `image\stbcc_update_batch_end`
- `image\stbcc_update_grid`
- `image\stbcc_query_grid_open`

<a id="family-tiles-tiles"></a>
### Creating and using tiles

- `image\stbhw_build_tileset_from_image`
- `image\stbhw_free_tileset`
- `image\stbhw_generate_image`
- `image\stbhw_get_last_error`
- `image\stbhw_get_template_size`
- `image\stbhw_make_template`

<a id="family-tiles-voxel"></a>
### Voxel blocks and meshes

- `image\stbvox_get_buffer_count`
- `image\stbvox_get_buffer_size_per_quad`
- `image\stbvox_get_fragment_shader`
- `image\stbvox_get_input_description`
- `image\stbvox_get_quad_count`
- `image\stbvox_get_transform`
- `image\stbvox_get_uniform_info`
- `image\stbvox_get_vertex_shader`
- `image\stbvox_init_mesh_maker`
- `image\stbvox_make_mesh`
- `image\stbvox_reset_buffers`
- `image\stbvox_set_buffer`
- `image\stbvox_set_default_mesh`
- `image\stbvox_set_input_range`
- `image\stbvox_set_input_stride`
- `image\stbvox_set_mesh_coordinates`

<a id="family-tiles-editor"></a>
### Tile-map editing

- `image\stbte_action`
- `image\stbte_clear_map`
- `image\stbte_create_map`
- `image\stbte_define_tile`
- `image\stbte_draw`
- `image\stbte_get_dimensions`
- `image\stbte_get_link`
- `image\stbte_get_properties`
- `image\stbte_get_tile`
- `image\stbte_mouse_button`
- `image\stbte_mouse_move`
- `image\stbte_mouse_sdl`
- `image\stbte_mouse_wheel`
- `image\stbte_set_background_tile`
- `image\stbte_set_dimensions`
- `image\stbte_set_display`
- `image\stbte_set_layername`
- `image\stbte_set_link`
- `image\stbte_set_property`
- `image\stbte_set_sidewidths`
- `image\stbte_set_spacing`
- `image\stbte_set_tile`
- `image\stbte_tick`

[All operator groups](../operators.en.md) · [Images](image.en.md)
