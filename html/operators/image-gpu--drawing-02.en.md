# Drawing and dispatch — 2

Drawing and dispatch — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |

<a id="purpose-drawing"></a>
## Drawing and dispatch

A draw command uses prepared vertices, programs, resources and state. Indexed forms read vertex order from a separate buffer; indirect forms read command parameters from memory. Dispatch launches compute workgroups.

<a id="family-drawing-pipeline"></a>
### Pipeline preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pip` | Graphics or compute pipeline. |
| `desc` | Pipeline creation description and state. |
| `ctx` | Context/command buffer or pass in which the pipeline becomes current. |

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81641)
- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81646)
- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81670)
- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81676)
- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81690)
- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81701)
- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81712)
- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81782)
- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81815)
- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81820)
- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81830)
- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81833)
- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81837)
- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81849)
- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81851)

<a id="family-drawing-compute"></a>
### Compute and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Workgroup count along each axis. |
| `buf`, `offset` | Indirect-command buffer and byte offset. Indirect dispatch reads launch dimensions from this buffer. |

- [`image\gpu\sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L81681) — Record a dispatch of the requested number of compute workgroups.
- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L81682)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `offset` | Command/data buffer and indirect-command address/byte offset. |

- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L81685)

<a id="family-drawing-geometry"></a>
### Geometry and drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `base_element`, `num_elements` | First element and vertex/index count in the current Sokol bindings. The selected pipeline determines the primitive mode. |
| `ctx`, `layer_id` | Render pass/context or command buffer and drawing layer. |
| `base_vertex`, `base_instance`, `num_instances` | Vertex-index offset, first instance and instance count. |
| `s` | Pixel source/destination, format, selected state and clear/preserve masks; s specifies uniform Sokol scaling. |

- [`image\gpu\sg_draw`](../../docs/core_catalog/bindings/image.lm2#L81683) — Record a draw of the requested element range with the current state.
- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L81684)
- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L81724)
- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L81801)
- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L81802)
- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L81803)
- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L81804)
- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L81805)
- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L81806)
- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L81812)
- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L81813)
- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L81822)
- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L81823)
- [`image\gpu\sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L81847)

<a id="family-drawing-state"></a>
### Command settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `listener` | Command buffer and commit-completion listener. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Rectangle coordinates/dimensions and coordinate-origin placement. |

- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L81647)
- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L81648)
- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L81773)
- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L81855)
- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L81856)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
