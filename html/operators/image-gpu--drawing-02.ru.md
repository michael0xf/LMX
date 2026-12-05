# Рисование и dispatch — 2

Рисование и dispatch — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |

<a id="purpose-drawing"></a>
## Рисование и dispatch

Команда рисования использует подготовленные вершины, программу, ресурсы и состояние. Индексные формы читают порядок вершин из отдельного буфера; indirect-формы получают параметры команды из памяти. Dispatch запускает вычислительные группы.

<a id="family-drawing-pipeline"></a>
### Подготовка pipeline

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
### Вычисления и копирование

- `image\gpu\sg_dispatch` — Записать запуск заданного количества вычислительных групп.
- `image\gpu\sg_dispatch_indirect`

<a id="family-drawing-indirect"></a>
### Indirect-команды

- `image\gpu\sg_draw_indirect`

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

- `image\gpu\sg_draw` — Записать рисование заданного диапазона элементов с текущим состоянием.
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
### Параметры команды

- `image\gpu\sg_apply_scissor_rect`
- `image\gpu\sg_apply_scissor_rectf`
- `image\gpu\sg_remove_commit_listener`
- `image\gpu\sgl_scissor_rect`
- `image\gpu\sgl_scissor_rectf`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
