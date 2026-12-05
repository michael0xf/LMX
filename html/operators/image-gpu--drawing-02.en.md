# Drawing and dispatch — 2

Drawing and dispatch — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |

<a id="purpose-drawing"></a>
## Drawing and dispatch

A draw command uses prepared vertices, programs, resources and state. Indexed forms read vertex order from a separate buffer; indirect forms read command parameters from memory. Dispatch launches compute workgroups.

<a id="family-drawing-pipeline"></a>
### Pipeline preparation

- `image\gpu\sg_alloc_pipeline`
- `image\gpu\sg_apply_pipeline`
- `image\gpu\sg_dealloc_pipeline`
- `image\gpu\sg_destroy_pipeline`
- `image\gpu\sg_fail_pipeline`
- `image\gpu\sg_init_pipeline`
- `image\gpu\sg_make_pipeline`
- `image\gpu\sg_uninit_pipeline`
- `image\gpu\sgl_context_make_pipeline`
- `image\gpu\sgl_destroy_pipeline`
- `image\gpu\sgl_load_default_pipeline`
- `image\gpu\sgl_load_pipeline`
- `image\gpu\sgl_make_pipeline`
- `image\gpu\sgl_pop_pipeline`
- `image\gpu\sgl_push_pipeline`

<a id="family-drawing-compute"></a>
### Compute and copying

- `image\gpu\sg_dispatch` — Record a dispatch of the requested number of compute workgroups.
- `image\gpu\sg_dispatch_indirect`

<a id="family-drawing-indirect"></a>
### Indirect commands

- `image\gpu\sg_draw_indirect`

<a id="family-drawing-geometry"></a>
### Geometry and drawing

- `image\gpu\sg_draw` — Record a draw of the requested element range with the current state.
- `image\gpu\sg_draw_ex`
- `image\gpu\sg_mtl_render_command_encoder`
- `image\gpu\sgl_begin_line_strip`
- `image\gpu\sgl_begin_lines`
- `image\gpu\sgl_begin_points`
- `image\gpu\sgl_begin_quads`
- `image\gpu\sgl_begin_triangle_strip`
- `image\gpu\sgl_begin_triangles`
- `image\gpu\sgl_context_draw`
- `image\gpu\sgl_context_draw_layer`
- `image\gpu\sgl_draw`
- `image\gpu\sgl_draw_layer`
- `image\gpu\sgl_point_size`

<a id="family-drawing-state"></a>
### Command settings

- `image\gpu\sg_apply_scissor_rect`
- `image\gpu\sg_apply_scissor_rectf`
- `image\gpu\sg_remove_commit_listener`
- `image\gpu\sgl_scissor_rect`
- `image\gpu\sgl_scissor_rectf`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
