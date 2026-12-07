# Рисование и dispatch — 2

Рисование и dispatch — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |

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

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54307)

  **Форма вызова [`sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54307):**

  ```lm2
  image\gpu\sokol\sg_alloc_pipeline()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6395](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f290f1c1e6f4239).

- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51807)

  **Форма вызова [`sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51807):**

  ```lm2
  image\gpu\sokol\sg_apply_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_087c95bdd70e1fc1).

- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51812)

  **Форма вызова [`sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51812):**

  ```lm2
  image\gpu\sokol\sg_dealloc_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6401](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a1a2599832a1157c).

- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51817)

  **Форма вызова [`sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51817):**

  ```lm2
  image\gpu\sokol\sg_destroy_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_626ef9fba6e99613).

- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51822)

  **Форма вызова [`sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51822):**

  ```lm2
  image\gpu\sokol\sg_fail_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2d100f4f909997ac).

- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L53313)

  **Форма вызова [`sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L53313):**

  ```lm2
  image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6407](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0710656402da259).

- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51085)

  **Форма вызова [`sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51085):**

  ```lm2
  image\gpu\sokol\sg_make_pipeline(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b63352b3c89bbde6).

- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51827)

  **Форма вызова [`sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51827):**

  ```lm2
  image\gpu\sokol\sg_uninit_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9dec7817e6c0bcc3).

- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L53399)

  **Форма вызова [`sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L53399):**

  ```lm2
  image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:858](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25fb5c8f94cf28c3).

- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L52164)

  **Форма вызова [`sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L52164):**

  ```lm2
  image\gpu\sokol\sgl_destroy_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:859](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_38ca8a850fa82d96).

- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54687)

  function stack конвейера

  **Форма вызова [`sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54687):**

  ```lm2
  image\gpu\sokol\sgl_load_default_pipeline()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:872](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L872) · [sokol_gl.h:873](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_42c7fa91916ee927).

- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L52169)

  **Форма вызова [`sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L52169):**

  ```lm2
  image\gpu\sokol\sgl_load_pipeline(input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:874](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bfa25dc48b097ed2).

- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51104)

  создавать и уничтожать object конвейера

  **Форма вызова [`sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L51104):**

  ```lm2
  image\gpu\sokol\sgl_make_pipeline(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:856](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L856) · [sokol_gl.h:857](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4e0c25d81ab4eef2).

- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54718)

  **Форма вызова [`sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54718):**

  ```lm2
  image\gpu\sokol\sgl_pop_pipeline()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:876](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8529810bf5c52993).

- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54728)

  **Форма вызова [`sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L54728):**

  ```lm2
  image\gpu\sokol\sgl_push_pipeline()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:875](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_008136473ccbe664).

<a id="family-drawing-compute"></a>
### Вычисления и копирование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Количество рабочих групп по каждой оси. |
| `buf`, `offset` | Буфер indirect-команды и её байтовое смещение. При indirect размеры запуска читаются из этого буфера. |

- [`image\gpu\sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L52937)

  **Форма вызова [`sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L52937):**

  ```lm2
  image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6322](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56f13cf1957ec1e6).

- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L53285)

  **Форма вызова [`sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L53285):**

  ```lm2
  image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6323](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a79e48141c6eb60e).

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |

- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L53291)

  **Форма вызова [`sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L53291):**

  ```lm2
  image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6321](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9224b9376933d079).

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `base_element`, `num_elements` | Начальный элемент и число вершин либо индексов в текущих привязках Sokol. Вид примитива задаётся выбранным pipeline. |
| `ctx`, `layer_id` | Графический проход/контекст или командный буфер и слой рисования. |
| `base_vertex`, `base_instance`, `num_instances` | Смещение индексов вершин, первый экземпляр и число экземпляров. |
| `s` | Источник/назначение пикселей, формат, выбранное состояние и маски очистки/сохранения; s задаёт общее масштабирование в Sokol. |

- [`image\gpu\sg_draw`](../../docs/core_catalog/bindings/image.lm2#L52860)

  **Форма вызова [`sg_draw`](../../docs/core_catalog/bindings/image.lm2#L52860):**

  ```lm2
  image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_04b22cb3e6c17b60).

- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L52848)

  **Форма вызова [`sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L52848):**

  ```lm2
  image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6320](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_51f83e33ee2361ae).

- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L54080)

  Metal: возвращает преобразованный __bridge MTLRenderCommandEncoder при внутреннем проходе рендеринга (в противном случае — ноль)

  **Форма вызова [`sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L54080):**

  ```lm2
  image\gpu\sokol\sg_mtl_render_command_encoder()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6565) · [sokol_gfx.h:6566](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25f96e04dc0d3def).

- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L54628)

  **Форма вызова [`sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L54628):**

  ```lm2
  image\gpu\sokol\sgl_begin_line_strip()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:909](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fb695e57fb81b6d4).

- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L54633)

  **Форма вызова [`sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L54633):**

  ```lm2
  image\gpu\sokol\sgl_begin_lines()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:908](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_98db00389677cf27).

- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L54639)

  определить примитивы, каждое начало/конец — это одна команда рисования

  **Форма вызова [`sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L54639):**

  ```lm2
  image\gpu\sokol\sgl_begin_points()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:906](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L906) · [sokol_gl.h:907](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_204c33df1aeea532).

- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L54644)

  **Форма вызова [`sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L54644):**

  ```lm2
  image\gpu\sokol\sgl_begin_quads()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:912](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_14de6b79ade390bd).

- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L54649)

  **Форма вызова [`sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L54649):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangle_strip()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:911](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6a7e834834804c21).

- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L54654)

  **Форма вызова [`sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L54654):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangles()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:910](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4677b5059928f731).

- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L52145)

  **Форма вызова [`sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L52145):**

  ```lm2
  image\gpu\sokol\sgl_context_draw(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:852](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_049504034cdcbdf7).

- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L53410)

  **Форма вызова [`sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L53410):**

  ```lm2
  image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:854](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c02092d90a094f4).

- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L54671)

  рисовать записанные команды (вызов внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L54671):**

  ```lm2
  image\gpu\sokol\sgl_draw()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:850](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L850) · [sokol_gl.h:851](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5048fe8a00160d67).

- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L52920)

  **Форма вызова [`sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L52920):**

  ```lm2
  image\gpu\sokol\sgl_draw_layer(input_layer_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:853](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1a739532b9e0943e).

- [`image\gpu\sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L52553)

  **Форма вызова [`sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L52553):**

  ```lm2
  image\gpu\sokol\sgl_point_size(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:904](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ef167be65ddc6c34).

<a id="family-drawing-state"></a>
### Параметры команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `listener` | Командный буфер и обработчик уведомления о завершении commit. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Координаты/размеры прямоугольника и положение начала координат. |

- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L53827)

  **Форма вызова [`sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L53827):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_86db32f9d39f32da).

- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L53609)

  **Форма вызова [`sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L53609):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6315](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a2b04e4f0e06e0de).

- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L51589)

  **Форма вызова [`sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L51589):**

  ```lm2
  image\gpu\sokol\sg_remove_commit_listener(input_listener)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_31aaf36b0a60203d).

- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L53802)

  **Форма вызова [`sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L53802):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:865](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b35f951c7a46b327).

- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L53584)

  **Форма вызова [`sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L53584):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:866](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_46622a81d022613b).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
