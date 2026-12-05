# Рисование и dispatch — 2

Рисование и dispatch — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |

<a id="purpose-drawing"></a>
## Рисование и dispatch

Команда рисования использует подготовленные вершины, программу, ресурсы и состояние. Индексные формы читают порядок вершин из отдельного буфера; indirect-формы получают параметры команды из памяти. Dispatch запускает вычислительные группы.

<a id="family-drawing-pipeline"></a>
### Подготовка pipeline

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pip` | Pipeline с графическими или вычислительными стадиями. |
| `desc` | Описание создаваемого pipeline и его состояние. |
| `ctx` | Контекст/командный буфер либо проход, в котором pipeline станет текущим. |

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5865)
- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5921)
- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6228)
- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6300)
- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6475)
- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6609)
- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6750)
- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7581)
- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7977)
- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8036)
- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8155)
- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8189)
- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8245)
- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8391)
- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8413)

<a id="family-drawing-compute"></a>
### Вычисления и копирование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Количество рабочих групп по каждой оси. |
| `buf`, `offset` | Буфер indirect-команды и её байтовое смещение. При indirect размеры запуска читаются из этого буфера. |

- [`image\gpu\sg_dispatch`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6359) — Записать запуск заданного количества вычислительных групп.
- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6373)

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |

- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6416)

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `base_element`, `num_elements` | Начальный элемент и число вершин либо индексов в текущих привязках Sokol. Вид примитива задаётся выбранным pipeline. |
| `ctx`, `layer_id` | Графический проход/контекст или командный буфер и слой рисования. |
| `base_vertex`, `base_instance`, `num_instances` | Смещение индексов вершин, первый экземпляр и число экземпляров. |
| `s` | Источник/назначение пикселей, формат, выбранное состояние и маски очистки/сохранения; s задаёт общее масштабирование в Sokol. |

- [`image\gpu\sg_draw`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6386) — Записать рисование заданного диапазона элементов с текущим состоянием.
- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6400)
- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6891)
- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7804)
- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7815)
- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7826)
- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7837)
- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7848)
- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7859)
- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7940)
- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7952)
- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8059)
- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8070)
- [`image\gpu\sgl_point_size`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8368)

<a id="family-drawing-state"></a>
### Параметры команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `listener` | Командный буфер и обработчик уведомления о завершении commit. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Координаты/размеры прямоугольника и положение начала координат. |

- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5933)
- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5949)
- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7476)
- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8465)
- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8481)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
