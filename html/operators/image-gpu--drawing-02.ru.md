# Рисование и dispatch — 2

Рисование и dispatch — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_sokol.lmx) |

<a id="purpose-drawing"></a>
## Рисование и dispatch

Команды рисования геометрии и запуска вычислений на GPU.

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2221)
- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2226)
- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2227)
- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2228)
- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2250)
- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2256)
- [`image\gpu\sg_dispatch`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2261)
- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2262)
- [`image\gpu\sg_draw`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2263)
- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2264)
- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2265)
- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2270)
- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2281)
- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2292)
- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2304)
- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2353)
- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2362)
- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2381)
- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2382)
- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2383)
- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2384)
- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2385)
- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2386)
- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2392)
- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2393)
- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2395)
- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2400)
- [`image\gpu\sgl_draw`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2402)
- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2403)
- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2410)
- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2413)
- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2417)
- [`image\gpu\sgl_point_size`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2427)
- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2429)
- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2431)
- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2435)
- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2436)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
