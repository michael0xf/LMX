# Вершины и атрибуты — 1

Вершины и атрибуты — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-vertices"></a>
## Вершины и атрибуты

Атрибуты связывают данные вершины с входами шейдера. Для массива задаются число компонентов, тип, шаг между вершинами и смещение; индексный буфер позволяет использовать одну вершину в нескольких примитивах.

Треугольник использует три вершины с двумя координатами в каждой. Описание атрибута связывает пары из position с соответствующим входом шейдера.

```lmx
Vertices:
    [3][2]float: position [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
```

<a id="family-vertices-drawing"></a>
### Рисование примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode`, `render_pass` | Вид примитива либо графический проход SDL. |
| `count`, `num_vertices`, `num_indices`, `first_vertex`, `first_index` | Число вершин/индексов и начальная позиция в соответствующем массиве. |
| `indices`, `type`, `buffer`, `offset` | Массив индексов и их тип либо буфер команд со смещением в байтах. При element-buffer indices задаёт байтовое смещение. |
| `instancecount`, `num_instances`, `first_instance`, `baseinstance` | Число экземпляров и номер первого экземпляра. |
| `basevertex`, `vertex_offset`, `start`, `end`, `i` | Смещение, прибавляемое к индексу вершины; start/end ограничивают диапазон индексов, i выбирает одну запись массива. |
| `draw_count`, `drawcount` | Количество отдельных команд рисования. |

- [`image\gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L42520)

  Рисует данные, используя связанное графическое состояние с index buffer и включенным созданием экземпляров.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\DrawGPUIndexedPrimitives(render_pass := input_render_pass; num_indices := input_num_indices; num_instances := input_num_instances; first_index := input_first_index; vertex_offset := input_vertex_offset; first_instance := input_first_instance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3549) · [SDL_gpu.h:3572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fde9cdf337cd570).

- [`image\gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L42696)

  Рисует данные, используя связанное графическое состояние с включенным index buffer и parameter рисования, заданными из buffer.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\DrawGPUIndexedPrimitivesIndirect(render_pass := input_render_pass; buffer := input_buffer; offset := input_offset; draw_count := input_draw_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3629) · [SDL_gpu.h:3645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78503fda954f92f6).

- [`image\gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L42538)

  Рисует данные, используя связанное графическое состояние.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\DrawGPUPrimitives(render_pass := input_render_pass; num_vertices := input_num_vertices; num_instances := input_num_instances; first_vertex := input_first_vertex; first_instance := input_first_instance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3580) · [SDL_gpu.h:3600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8c8d5186c1c9afb).

- [`image\gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L42705)

  Рисует данные, используя связанное состояние графики и parameter рисования, заданные из buffer.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\DrawGPUPrimitivesIndirect(render_pass := input_render_pass; buffer := input_buffer; offset := input_offset; draw_count := input_draw_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3607) · [SDL_gpu.h:3623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff7cf206f1c931ac).

- [`image\gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L5519)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glArrayElement(i := input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_110b2948973701b4).

- [`image\gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L5510)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glArrayElementEXT(i := input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2461c3a73a33c842).

- [`image\gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L20007)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertex(mode := input_mode; count := input_count; type := input_type; indices := input_indices; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35625d803b774ee1).

- [`image\gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L20024)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertexEXT(mode := input_mode; count := input_count; type := input_type; indices := input_indices; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89810e6eb1ef3e9d).

- [`image\gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L20033)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertexOES(mode := input_mode; count := input_count; type := input_type; indices := input_indices; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2d2e5bafc001790).

- [`image\gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L19946)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertex(mode := input_mode; count := input_count; type := input_type; indices := input_indices; instancecount := input_instancecount; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1771)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b35fd316d05cf0e5).

- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L19968)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstance(mode := input_mode; count := input_count; type := input_type; indices := input_indices; instancecount := input_instancecount; basevertex := input_basevertex; baseinstance := input_baseinstance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0138ab2f5c58b4a1).

- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L19989)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstanceEXT(mode := input_mode; count := input_count; type := input_type; indices := input_indices; instancecount := input_instancecount; basevertex := input_basevertex; baseinstance := input_baseinstance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2d10887552622c).

- [`image\gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L19917)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexEXT(mode := input_mode; count := input_count; type := input_type; indices := input_indices; instancecount := input_instancecount; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bad275c916442db6).

- [`image\gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L19927)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexOES(mode := input_mode; count := input_count; type := input_type; indices := input_indices; instancecount := input_instancecount; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0f8c4385062c0b).

- [`image\gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L22080)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertex(mode := input_mode; start := input_start; end := input_end; count := input_count; type := input_type; indices := input_indices; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08001e031d9af623).

- [`image\gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L22048)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertexEXT(mode := input_mode; start := input_start; end := input_end; count := input_count; type := input_type; indices := input_indices; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71299f92a5ce12c8).

- [`image\gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L22059)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertexOES(mode := input_mode; start := input_start; end := input_end; count := input_count; type := input_type; indices := input_indices; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b87d9d3a5e84ffb5).

- [`image\gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L23833)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsBaseVertex(mode := input_mode; count := input_count; type := input_type; indices := input_indices; drawcount := input_drawcount; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1772)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b39112b4386252fd).

- [`image\gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L23814)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsBaseVertexEXT(mode := input_mode; count := input_count; type := input_type; indices := input_indices; drawcount := input_drawcount; basevertex := input_basevertex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3528436ce0ef79c4).

<a id="family-vertices-layout"></a>
### Массивы и раскладка атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `normalized` | Для Pointer/Format size — число компонентов, type — их тип; шаги/смещения задаются в байтах, normalized управляет преобразованием целых в float. GetActiveAttrib/ARB вместо этого возвращает в size число значений GLSL-типа, а в type — этот тип: у одного vec3 size = 1. |
| `index`, `attribindex`, `bindingindex`, `vaobj` | Индекс атрибута, номер привязки vertex-buffer и объект vertex array. |
| `divisor` | Число экземпляров, после которого выбирается следующий элемент атрибута. Ноль означает смену для каждой вершины. |
| `array`, `arrays`, `n`, `count`, `first` | Выбор vertex array или массив объектов и его количество; first — первая изменяемая привязка. |
| `program`, `programObj`, `name`, `maxLength`, `length`, `pname`, `param`, `params`, `data`, `target`, `bufSize`, `format`, `code`, `v`, `tx`, `ty`, `tz` | Программа/имя атрибута и выходные сведения о раскладке. bufSize/maxLength ограничивают выходной буфер; tx/ty/tz задают коэффициенты формата tangent/binormal. |

- [`image\gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L17532)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glArrayObjectATI(array := input_array; size := input_size; type := input_type; stride := input_stride; buffer := input_buffer; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6640)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c07404587a5e892b).

- [`image\gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L39930)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindAttribLocation(program := input_program; index := input_index; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1046)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcfd31bab6a09f44).

- [`image\gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L24628)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindAttribLocationARB(programObj := input_programObj; index := input_index; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25091e71a1051936).

- [`image\gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L6406)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindVertexArray(array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1582)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbef5d04e4ddb355).

- [`image\gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6411)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindVertexArrayAPPLE(array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29af377fb1b35a38).

- [`image\gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L6429)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindVertexArrayOES(array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_125cd9d38aa8c0df).

- [`image\gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L20464)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormalPointerEXT(type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b81ebb3cd02d970).

- [`image\gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L24871)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColorPointer(size := input_size; type := input_type; stride := input_stride; ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a8a22b6bee52af0).

- [`image\gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24837)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColorPointerEXT(size := input_size; type := input_type; stride := input_stride; count := input_count; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7e678a12b4a7a18).

- [`image\gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L24757)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColorPointerListIBM(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b56be6ef6bee7ef).

- [`image\gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24950)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColorPointervINTEL(size := input_size; type := input_type; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a35c6ae14cf5fb56).

- [`image\gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L27689)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCreateVertexArrays(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a4391198e645b6d).

- [`image\gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L27080)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteVertexArrays(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13ed1e1d583b972d).

- [`image\gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27086)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteVertexArraysAPPLE(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53eb23cfc5bca71f).

- [`image\gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L27097)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteVertexArraysOES(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63e011fca6d6e9d7).

- [`image\gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L7645)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayAttrib(vaobj := input_vaobj; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ce9976d7237c9e2).

- [`image\gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L7651)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayAttribEXT(vaobj := input_vaobj; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95e81c389bcca92b).

- [`image\gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L28934)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayEXT(vaobj := input_vaobj; array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e95c30fe3e11d46d).

- [`image\gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28856)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribAPPLE(index := input_index; pname := input_pname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0c38f66761bbe6b).

- [`image\gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L6786)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribArray(index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1053)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dd35c434f1fa84c).

- [`image\gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L6791)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribArrayARB(index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ea76d7067f7c643).

- [`image\gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L6268)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEdgeFlagFormatNV(stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11923)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8a888f11fcd8b44).

- [`image\gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L27558)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointer(stride := input_stride; ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_777972b82dbf4152).

- [`image\gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26889)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointerEXT(stride := input_stride; count := input_count; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_573cb3d3a8928ce4).

- [`image\gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26396)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointerListIBM(stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f48e822c93630c1).

- [`image\gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23965)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glElementPointerAPPLE(type := input_type; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdd3cd17314e79a1).

- [`image\gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L23971)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glElementPointerATI(type := input_type; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6355)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a05467813ffba44).

- [`image\gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L7657)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayAttrib(vaobj := input_vaobj; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3096)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_050f1e54ce3cf0f4).

- [`image\gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L7663)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayAttribEXT(vaobj := input_vaobj; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1185ee4daa5c5b92).

- [`image\gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L28940)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayEXT(vaobj := input_vaobj; array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31201c25cf7faaa1).

- [`image\gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28862)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribAPPLE(index := input_index; pname := input_pname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ec75af52a5d4d76).

- [`image\gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L6796)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribArray(index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee23b6af9e8db999).

- [`image\gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L6801)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribArrayARB(index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5153)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c21f012626a1c6d).

- [`image\gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L20471)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFogCoordPointer(type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee609001c281af6e).

- [`image\gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L20478)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFogCoordPointerEXT(type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fff52be508d1f2a4).

- [`image\gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L18851)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFogCoordPointerListIBM(type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9523)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2c9dd0875609a3d).

- [`image\gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L27695)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenVertexArrays(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1584)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1419fae2c065620d).

- [`image\gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27701)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenVertexArraysAPPLE(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_002644d7363bbb6a).

- [`image\gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L27712)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenVertexArraysOES(n := input_n; arrays := input_arrays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_baf24475d6dcbe29).

- [`image\gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L39503)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetActiveAttrib(program := input_program; index := input_index; bufSize := input_bufSize; length := input_length; size := input_size; type := input_type; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dad58de22e7b9329).

- [`image\gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L24603)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetActiveAttribARB(programObj := input_programObj; index := input_index; maxLength := input_maxLength; length := input_length; size := input_size; type := input_type; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2977b3ceefab4833).

- [`image\gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L15573)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetArrayObjectfvATI(array := input_array; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d201787d40e1412).

- [`image\gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L15840)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetArrayObjectivATI(array := input_array; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6642)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1aa3aed67a7820b2).

- [`image\gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L40106)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetAttribLocation(program := input_program; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc9505a344fdaf8).

- [`image\gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L24640)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetAttribLocationARB(programObj := input_programObj; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bc35c794ac623d3).

- [`image\gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21308)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetMapAttribParameterfvNV(target := input_target; index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c07423964ced08a1).

- [`image\gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21362)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetMapAttribParameterivNV(target := input_target; index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d8e555ed431066b).

- [`image\gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L22930)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPointerIndexedvEXT(target := input_target; index := input_index; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fa8966d63358d02).

- [`image\gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L22917)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPointeri_vEXT(pname := input_pname; index := input_index; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2ff920c09b1edcc).

- [`image\gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L24424)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPointerv(pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8523f599721216d).

- [`image\gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L24390)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPointervEXT(pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9080)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9958c8ccb88018c).

- [`image\gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L24401)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPointervKHR(pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21d6680662cd71d).

- [`image\gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L38834)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIndexed64iv(vaobj := input_vaobj; index := input_index; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8911345573e76a3a).

- [`image\gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L38780)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIndexediv(vaobj := input_vaobj; index := input_index; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48339301eb0df9f4).

- [`image\gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L38788)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIntegeri_vEXT(vaobj := input_vaobj; index := input_index; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fce4243e08abbe08).

- [`image\gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32628)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIntegervEXT(vaobj := input_vaobj; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73a84ef26145aace).

- [`image\gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L38882)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayPointeri_vEXT(vaobj := input_vaobj; index := input_index; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4614055ec825664d).

- [`image\gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L33024)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayPointervEXT(vaobj := input_vaobj; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7568)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91bf98eb40edadc9).

- [`image\gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L32635)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexArrayiv(vaobj := input_vaobj; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ae33da01d4fb767).

- [`image\gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L32155)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribArrayObjectfvATI(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c09ce6a47a17f81e).

- [`image\gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L32396)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribArrayObjectivATI(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039dd27251d8381d).

- [`image\gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L32403)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIiv(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1518)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ee1856685332013).

- [`image\gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32410)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIivEXT(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7937)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41567e3c3f339d14).

- [`image\gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L32803)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIuiv(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc5a74e2a635de7c).

- [`image\gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32810)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIuivEXT(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7938)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b80c5292c4dce101).

- [`image\gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L32060)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLdv(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd445e47705fa621).

- [`image\gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L32067)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLdvEXT(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd9487fc1871a248).

- [`image\gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L32722)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLi64vNV(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80314c64c328520b).

- [`image\gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L32930)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLui64vARB(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3245)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14c5c70dc5d32036).

- [`image\gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L32937)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLui64vNV(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11872)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8c335a9f14681ce).

- [`image\gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L32997)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointerv(index := input_index; pname := input_pname; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09516eb85794688c).

- [`image\gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L33004)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointervARB(index := input_index; pname := input_pname; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_534acaedfc18e241).

- [`image\gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L33011)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointervNV(index := input_index; pname := input_pname; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e5a76fb4d79073e).

- [`image\gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L32074)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdv(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93f1fc430122f5b9).

- [`image\gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L32081)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdvARB(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43068869f4319ce1).

- [`image\gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L32088)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdvNV(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08d53c9b7204aebb).

- [`image\gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L32162)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfv(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1068)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4140388dd0efa2b6).

- [`image\gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L32169)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfvARB(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_597d063b5a494442).

- [`image\gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L32176)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfvNV(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12093)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9bdcaaca602acee).

- [`image\gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L32417)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribiv(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e74e509493301d03).

- [`image\gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L32424)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribivARB(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f438a8387ba31c75).

- [`image\gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L32431)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetVertexAttribivNV(index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6084730d1d72e0f6).

- [`image\gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L19316)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexFormatNV(type := input_type; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbf7e49f8fb21387).

- [`image\gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L20423)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexPointer(type := input_type; stride := input_stride; ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_147e797f58c93fd5).

- [`image\gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L20209)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexPointerEXT(type := input_type; stride := input_stride; count := input_count; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a912b8a63db4a48a).

- [`image\gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L18859)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexPointerListIBM(type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03666a5efafeab0).

- [`image\gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L20410)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glInterleavedArrays(format := input_format; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd3b0b4e23121d6f).

- [`image\gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L6392)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsVertexArray(array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41c0ae96e38e6b12).

- [`image\gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6397)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsVertexArrayAPPLE(array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edca50ed76da2138).

- [`image\gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L6420)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsVertexArrayOES(array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d73ce5ca47ac802).

- [`image\gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28845)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsVertexAttribEnabledAPPLE(index := input_index; pname := input_pname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6baf8795d20effc).

- [`image\gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L25484)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glLockArraysEXT(first := input_first; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6906)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_992b99ae4bb9f57b).

- [`image\gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L24904)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMatrixIndexPointerARB(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1337f3ecdd5ba7d3).

- [`image\gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L19322)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalFormatNV(type := input_type; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88811f0a3bf36f24).

- [`image\gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L20430)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalPointer(type := input_type; stride := input_stride; ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26762b4d988fddd6).

- [`image\gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L20217)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalPointerEXT(type := input_type; stride := input_stride; count := input_count; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81634215e578e724).

- [`image\gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L18867)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalPointerListIBM(type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64d81578e84bb09).

- [`image\gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24114)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalPointervINTEL(type := input_type; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_506137fac60ccb52).

- [`image\gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L20499)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodePointerSUN(type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8794bdbc4f2e19bb).

- [`image\gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L6536)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiSUN(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ec91e0446a4087e).

- [`image\gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L24912)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointer(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_314423dc95e8251f).

- [`image\gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24920)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointerEXT(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bee7a3a049af0028).

- [`image\gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L24766)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointerListIBM(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26e6b29104a375a4).

- [`image\gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L2681)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3bEXT(tx := input_tx; ty := input_ty; tz := input_tz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd040758ebbe4613).

- [`image\gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L8044)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3bvEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43b5e09f4dac1238).

- [`image\gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L3018)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3dEXT(tx := input_tx; ty := input_ty; tz := input_tz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7004)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e73fae24ec17d913).

- [`image\gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L8198)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3dvEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7005)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_898e9ed68a86bd81).

- [`image\gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L5014)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3fEXT(tx := input_tx; ty := input_ty; tz := input_tz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bd04c99cb076b24).

- [`image\gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L8647)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3fvEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7007)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1abec843f5235aed).

- [`image\gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L5786)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3iEXT(tx := input_tx; ty := input_ty; tz := input_tz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_091fe49baded62d7).

- [`image\gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L8883)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3ivEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7009)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0ecaa80131ad0d2).

- [`image\gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L6095)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3sEXT(tx := input_tx; ty := input_ty; tz := input_tz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7010)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86faefecb7628446).

- [`image\gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L9032)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangent3svEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7011)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85b60b52085e9f64).

- [`image\gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L20485)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTangentPointerEXT(type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f3407664357eb1a).

- [`image\gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L44318)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUnlockArraysEXT()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:6907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1c45948c20b1b55).

- [`image\gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L7583)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribBinding(vaobj := input_vaobj; attribindex := input_attribindex; bindingindex := input_bindingindex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e24088ee2899d6d9).

- [`image\gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L39059)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribFormat(vaobj := input_vaobj; attribindex := input_attribindex; size := input_size; type := input_type; normalized := input_normalized; relativeoffset := input_relativeoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fea6f8831e627e6b).

- [`image\gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L39137)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribIFormat(vaobj := input_vaobj; attribindex := input_attribindex; size := input_size; type := input_type; relativeoffset := input_relativeoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fa61031125043eb).

- [`image\gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L39146)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribLFormat(vaobj := input_vaobj; attribindex := input_attribindex; size := input_size; type := input_type; relativeoffset := input_relativeoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc0ca970f0adad39).

- [`image\gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L7603)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayBindingDivisor(vaobj := input_vaobj; bindingindex := input_bindingindex; divisor := input_divisor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1a1a3eb2011fb04).

- [`image\gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39089)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayColorOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b75d7fac88dfff).

- [`image\gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39302)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayEdgeFlagOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d56cfc18a68e6e22).

- [`image\gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L38590)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayFogCoordOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_193ffc2fca927a36).

- [`image\gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L38599)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayIndexOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5aea8fb928ddbe1).

- [`image\gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L38608)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayNormalOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840a0718b91b970c).

- [`image\gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16981)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayParameteriAPPLE(pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a25bebd1c8676577).

- [`image\gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27613)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayRangeAPPLE(length := input_length; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2395091a3bb60e8).

- [`image\gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L27581)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayRangeNV(length := input_length; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11824)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3f135eeca126325).

- [`image\gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39099)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArraySecondaryColorOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7560)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_464de3e6431a5026).

- [`image\gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L7590)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribBindingEXT(vaobj := input_vaobj; attribindex := input_attribindex; bindingindex := input_bindingindex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07838133c312bdb2).

- [`image\gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L7634)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribDivisorEXT(vaobj := input_vaobj; index := input_index; divisor := input_divisor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fbbe09c96ab96a4).

- [`image\gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L39069)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribFormatEXT(vaobj := input_vaobj; attribindex := input_attribindex; size := input_size; type := input_type; normalized := input_normalized; relativeoffset := input_relativeoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1baa6405ba5c309b).

- [`image\gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L39155)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribIFormatEXT(vaobj := input_vaobj; attribindex := input_attribindex; size := input_size; type := input_type; relativeoffset := input_relativeoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fd254329acbaf).

- [`image\gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39709)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribIOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; index := input_index; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9ce814eebc5bc48).

- [`image\gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L39164)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribLFormatEXT(vaobj := input_vaobj; attribindex := input_attribindex; size := input_size; type := input_type; relativeoffset := input_relativeoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dacfda274968cd24).

- [`image\gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39720)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribLOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; index := input_index; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2289b502962ece19).

- [`image\gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39687)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; index := input_index; size := input_size; type := input_type; normalized := input_normalized; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7561)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_568e5a09698d2293).

- [`image\gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L7610)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexBindingDivisorEXT(vaobj := input_vaobj; bindingindex := input_bindingindex; divisor := input_divisor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ca577d40080bce7).

- [`image\gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39119)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d32b59f482bb2636).

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Контрольные точки evaluator: размер компоненты, шаги в элементах, число точек и параметрические границы. |

- [`image\gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L38419)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib1dAPPLE(index := input_index; size := input_size; u1 := input_u1; u2 := input_u2; stride := input_stride; order := input_order; points := input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b0e9bfa885ea6d6).

- [`image\gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L38995)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib1fAPPLE(index := input_index; size := input_size; u1 := input_u1; u2 := input_u2; stride := input_stride; order := input_order; points := input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0431be5d4e1ed243).

- [`image\gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L38397)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib2dAPPLE(index := input_index; size := input_size; u1 := input_u1; u2 := input_u2; ustride := input_ustride; uorder := input_uorder; v1 := input_v1; v2 := input_v2; vstride := input_vstride; vorder := input_vorder; points := input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8246809d500473ea).

- [`image\gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L38973)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib2fAPPLE(index := input_index; size := input_size; u1 := input_u1; u2 := input_u2; ustride := input_ustride; uorder := input_uorder; v1 := input_v1; v2 := input_v2; vstride := input_vstride; vorder := input_vorder; points := input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f7a0b2c953581e).

- [`image\gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L28446)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1d(index := input_index; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f71de77518eccec).

- [`image\gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L28452)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dARB(index := input_index; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dbfeaeecd02ffe8).

- [`image\gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L28458)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dNV(index := input_index; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c20178680d80c71).

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Нормаль и цвет в методах, передающих сразу несколько свойств вершины. |
| `mode`, `n` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L3767)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClientActiveVertexStreamATI(stream := input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_accf8bf85d2ce529).

- [`image\gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4781)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor3fVertex3fSUN(r := input_r; g := input_g; b := input_b; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9811abacd0ee505).

- [`image\gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8493)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor3fVertex3fvSUN(c := input_c; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13160)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bfb3303d2c52023).

- [`image\gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4690)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor4fNormal3fVertex3fSUN(r := input_r; g := input_g; b := input_b; a := input_a; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13163)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adaf3d799809e93a).

- [`image\gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8468)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor4fNormal3fVertex3fvSUN(c := input_c; n := input_n; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7d6c8b07cd630d6).

- [`image\gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L28115)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor4ubVertex2fSUN(r := input_r; g := input_g; b := input_b; a := input_a; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_447bf5bab5af81ab).

- [`image\gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41300)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor4ubVertex2fvSUN(c := input_c; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5789595ac38beecd).

- [`image\gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L28137)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor4ubVertex3fSUN(r := input_r; g := input_g; b := input_b; a := input_a; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdcbce86a23175e3).

- [`image\gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41306)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glColor4ubVertex3fvSUN(c := input_c; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36559bd2096a4a7d).

- [`image\gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L4663)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3fVertex3fSUN(nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5fca7b7ee654cdd).

- [`image\gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L8532)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3fVertex3fvSUN(n := input_n; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9ff74c8dc6dcdbe).

- [`image\gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L3485)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProvokingVertex(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1773)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_736b37e5097d07ac).

- [`image\gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L3490)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProvokingVertexEXT(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c504707a6d72753a).

- [`image\gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33311)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor3fVertex3fSUN(rc := input_rc; r := input_r; g := input_g; b := input_b; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc3cf8186bfdcd73).

- [`image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41356)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor3fVertex3fvSUN(rc := input_rc; c := input_c; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b900ad2f5b808287).

- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33401)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fSUN(rc := input_rc; r := input_r; g := input_g; b := input_b; a := input_a; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfeee3a1962ee87e).

- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41412)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fvSUN(rc := input_rc; c := input_c; n := input_n; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c3c6028eb58308d).

- [`image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L38163)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4ubVertex3fSUN(rc := input_rc; r := input_r; g := input_g; b := input_b; a := input_a; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b7111bc26a07bd4).

- [`image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41396)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4ubVertex3fvSUN(rc := input_rc; c := input_c; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4525aff478449b37).

- [`image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33290)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiNormal3fVertex3fSUN(rc := input_rc; nx := input_nx; ny := input_ny; nz := input_nz; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb3789c39555ece9).

- [`image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41369)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiNormal3fVertex3fvSUN(rc := input_rc; n := input_n; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c93efc599aed336c).

- [`image\gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L33169)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiVertex3fSUN(rc := input_rc; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c40dfe387f115ea1).

- [`image\gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L41439)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiVertex3fvSUN(rc := input_rc; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7da00dccb0b96fa7).

- [`image\gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L2692)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2bOES(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea58ae82cb352ca).

- [`image\gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L8010)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2bvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdc44ed6b504b285).

- [`image\gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L3093)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2d(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86eee33f29c9ab74).

- [`image\gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L8292)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2dv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L988)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17570399836d4525).

- [`image\gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L5142)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2f(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d779d0c41bfed72f).

- [`image\gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L8741)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2fv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50006defa337b7d6).

- [`image\gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L5367)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2hNV(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e956dfb262302351).

- [`image\gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L8819)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2hvNV(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10586)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2780e4509ef81b7).

- [`image\gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L5841)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2i(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a14aeeb9f79d1e66).

- [`image\gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L8977)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2iv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L990)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38d636274f5094c9).

- [`image\gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L6150)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2s(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b4bbcee0de94207).

- [`image\gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L9126)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2sv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b7ecfcd769239d6).

- [`image\gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L4322)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2xOES(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8621fba28d09bb72).

- [`image\gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L8385)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex2xvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a8fbf9d4a432792).

- [`image\gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L2705)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3bOES(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c2328c9c967c483).

- [`image\gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L8015)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3bvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_686c9c41dd616a83).

- [`image\gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L3154)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3d(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8023d23b9689d67).

- [`image\gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L8297)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3dv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c527b2539feb3891).

- [`image\gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L5203)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3f(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a7b2f6a1ca5740a).

- [`image\gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L8746)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3fv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90dbd1affde6f853).

- [`image\gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L5380)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3hNV(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6517e786b7304864).

- [`image\gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L8824)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3hvNV(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ff770ec9051240).

- [`image\gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L5888)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3i(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e6afe6aaf885d91).

- [`image\gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L8982)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3iv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_575523ba2ee8eb8c).

- [`image\gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L6197)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3s(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L981)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c48454505699824).

- [`image\gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L9131)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3sv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f587a7c3fd20854d).

- [`image\gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L4350)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3xOES(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5624)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9db4c6ef481af5c5).

- [`image\gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8390)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex3xvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_765f992981e53ddc).

- [`image\gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L2720)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4bOES(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_460b2218c3e824e4).

- [`image\gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L8020)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4bvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18ada81599f7df24).

- [`image\gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L3192)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4d(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_354d7b773bdec625).

- [`image\gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L8302)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4dv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L998)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bd97d294e68e940).

- [`image\gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L5241)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4f(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d148d56a7dd87859).

- [`image\gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L8751)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4fv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1b1677e1abede90).

- [`image\gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L5395)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4hNV(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de65cd3219ce1a3c).

- [`image\gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L8829)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4hvNV(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c91aa1d4d0bfdec).

- [`image\gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L5926)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4i(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3fad7b4f4e49712).

- [`image\gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L8987)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4iv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46ad88673a0b9a21).

- [`image\gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L6235)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4s(x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84b03d064834acf3).

- [`image\gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L9136)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4sv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1001)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e2254eba757fbd0).

- [`image\gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L4384)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4xOES(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5626)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de10bff65ea26cc1).

- [`image\gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L8395)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertex4xvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9affc282caf0530).

<a id="family-vertices-directions"></a>
### Нормали и бинормали

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Компоненты нормали/бинормали либо массив из трёх компонентов. |
| `stream`, `type` | Номер вершинного потока и представление компонентов. |

- [`image\gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L2550)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3bEXT(bx := input_bx; by := input_by; bz := input_bz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfb5a4dcaef1e103).

- [`image\gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L8029)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3bvEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_050570eb1e1e0652).

- [`image\gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L2826)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3dEXT(bx := input_bx; by := input_by; bz := input_bz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7014)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cb2ea0d2d0564a7).

- [`image\gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L8183)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3dvEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9585e37e08a7e254).

- [`image\gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L4428)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3fEXT(bx := input_bx; by := input_by; bz := input_bz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d142182b9db01f7c).

- [`image\gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L8632)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3fvEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79fb38593a1a23d8).

- [`image\gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L5469)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3iEXT(bx := input_bx; by := input_by; bz := input_bz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8232872c0504ec4e).

- [`image\gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L8868)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3ivEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ea4a3e518f033ea).

- [`image\gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L5955)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3sEXT(bx := input_bx; by := input_by; bz := input_bz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7020)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_000fd408fafc5464).

- [`image\gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L9017)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBinormal3svEXT(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fc20f993138be84).

- [`image\gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L2572)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3b(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1004)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a719012aa2d85eec).

- [`image\gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L8063)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3bv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1010)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96a767b6a14e4d42).

- [`image\gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L2909)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3d(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1005)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_524e981e4912cc96).

- [`image\gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L8252)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3dv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c925ec49b34bfec2).

- [`image\gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L4644)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3f(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c7ec99452e26bc1).

- [`image\gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L8701)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3fv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3fc28f037e078ba).

- [`image\gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L5264)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3hNV(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a677d489720076).

- [`image\gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L8789)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3hvNV(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_022b4a038fa01691).

- [`image\gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L5657)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3i(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1007)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_177ba768242f5baa).

- [`image\gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L8937)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3iv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5de6e68fc8e1f2bc).

- [`image\gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L5986)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3s(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14cedbbd7bd731c1).

- [`image\gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L9086)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3sv(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19ecdb7f2b32d2e5).

- [`image\gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L4151)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3xOES(nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77ad4339452bb23).

- [`image\gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8345)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormal3xvOES(coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5597)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad7a4df8ec23368).

- [`image\gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L21077)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalP3ui(type := input_type; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_064ddce4212ed897).

- [`image\gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23884)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalP3uiv(type := input_type; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_314dd3e8d700a6ed).

- [`image\gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L11502)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3bATI(stream := input_stream; nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1de302b658ad537e).

- [`image\gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L22942)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3bvATI(stream := input_stream; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6752)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d697390d08db013d).

- [`image\gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L11671)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3dATI(stream := input_stream; nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab3821812e871146).

- [`image\gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L23035)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3dvATI(stream := input_stream; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_663e8a8790ab528d).

- [`image\gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L16661)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3fATI(stream := input_stream; nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81250e48ab042c21).

- [`image\gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L23366)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3fvATI(stream := input_stream; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6758)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0284ef9d9e692e7b).

- [`image\gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L17677)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3iATI(stream := input_stream; nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6755)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f14c4b1b20f72aae).

- [`image\gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L23554)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3ivATI(stream := input_stream; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c9d5bc5954c5cf3).

- [`image\gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L19205)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3sATI(stream := input_stream; nx := input_nx; ny := input_ny; nz := input_nz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6753)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dbbe327538d5a5f).

- [`image\gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L23682)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNormalStream3svATI(stream := input_stream; coords := input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2715053ffa13a2d).

<a id="family-vertices-indices"></a>
### Индексы цвета

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Индекс цвета текущей вершины. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Выбираемые компоненты/сторона, функция сравнения индекса, маска и опорное значение. |

- [`image\gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L11547)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexFuncEXT(func := input_func; ref := input_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8001)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e73f05391a5a46d8).

- [`image\gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L6986)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexMask(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fdfc921b88f3583).

- [`image\gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L3287)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexMaterialEXT(face := input_face; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58142d4a37fefe0).

- [`image\gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L2835)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexd(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f5b3fae20fd3b04).

- [`image\gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L8098)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexdv(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3281bb22f0bb9d86).

- [`image\gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L4443)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexf(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b850335654305d22).

- [`image\gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L8455)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexfv(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1024)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ef03411a379211e).

- [`image\gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L5478)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexi(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecb1bbd873de2380).

- [`image\gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L8848)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexiv(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_733c3326f1446e65).

- [`image\gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L5964)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexs(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_985a3c7838c6c83e).

- [`image\gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L8997)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexsv(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1026)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b140cd54b4f394ad).

- [`image\gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L6316)

  1.1

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexub(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1021) · [SDL_opengl.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83d6a596eb68b2f8).

- [`image\gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L9147)

  1.1

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexubv(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1027) · [SDL_opengl.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a41174ee4442cf97).

- [`image\gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L4078)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexxOES(component := input_component)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5582)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd0849eaeaffa038).

- [`image\gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L8312)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIndexxvOES(component := input_component)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfc76f3a8cc45323).

<a id="family-vertices-primitive"></a>
### Границы и перезапуск примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Значение индекса, разделяющее примитивы при primitive restart. |
| `flag`, `code` | Признак границы ребра или битовый код подсказки cull. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Нижние и верхние границы объёма примитива в однородных координатах. |

- [`image\gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L2488)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEdgeFlag(flag := input_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L821)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80764261bf4716e8).

- [`image\gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L7980)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEdgeFlagv(flag := input_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b78c99b8ce8315e).

- [`image\gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L4620)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxARB(minX := input_minX; minY := input_minY; minZ := input_minZ; minW := input_minW; maxX := input_maxX; maxY := input_maxY; maxZ := input_maxZ; maxW := input_maxW)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2bf502a0631b4c5).

- [`image\gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L4585)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxEXT(minX := input_minX; minY := input_minY; minZ := input_minZ; minW := input_minW; maxX := input_maxX; maxY := input_maxY; maxZ := input_maxZ; maxW := input_maxW)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a30d5b6ff0ff17cf).

- [`image\gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L4597)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxOES(minX := input_minX; minY := input_minY; minZ := input_minZ; minW := input_minW; maxX := input_maxX; maxY := input_maxY; maxZ := input_maxZ; maxW := input_maxW)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09d39216e729b4a8).

- [`image\gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L6806)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartIndex(index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e18656d09f23a5ee).

- [`image\gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L6811)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartIndexNV(index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52693cc02d8d8ac6).

- [`image\gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L44268)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4baf1757b3242be8).

- [`image\gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L6325)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeubSUN(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eddd93aaefdce2f7).

- [`image\gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L9156)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeubvSUN(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a30397f7483ad09c).

- [`image\gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L9203)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeuivSUN(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e20f950b7c79234b).

- [`image\gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L7793)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeusSUN(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94260e836963ae35).

- [`image\gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L9241)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReplacementCodeusvSUN(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:13106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c97963a5d05325f).

<a id="family-vertices-saved-state"></a>
### Сохранение и восстановление атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска групп состояния, сохраняемых в стеке. Pop восстанавливает последнюю запись без аргументов. |

- [`image\gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L2419)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClientAttribDefaultEXT(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1fd76a95fbeeea0).

- [`image\gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L44361)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPopAttrib()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L858)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95a74a9e6d4bbfd5).

- [`image\gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L44367)

  1.1

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPopClientAttrib()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L863) · [SDL_opengl.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L863)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_823e3fc557dc5ac5).

- [`image\gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L2458)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPushAttrib(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L856)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6667c1d214ff446f).

- [`image\gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L2464)

  1.1

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPushClientAttrib(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L861) · [SDL_opengl.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L861)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f030682d4ceed64e).

- [`image\gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L2434)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPushClientAttribDefaultEXT(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e7a535b425f489f).

<a id="family-vertices-immediate"></a>
### Вершины с цветом и текстурными координатами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Положение вершины. |
| `u`, `v` | Текстурные координаты. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет отдельными компонентами либо упакованным RGBA. |

- [`image\gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L52607)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:913](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L913)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ee0973f9dfade5ca).

- [`image\gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L53476)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_c1i(x := input_x; y := input_y; rgba := input_rgba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:921](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L921)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ee9cf01bcb40fc07).

- [`image\gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L53493)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_c3b(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:918](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7b3d96c9ab68e995).

- [`image\gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L52623)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_c3f(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:917](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L917)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8d045a13c4692322).

- [`image\gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L53512)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_c4b(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:920](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L920)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ab8d458d16e9d1bc).

- [`image\gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L52641)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_c4f(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:919](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L919)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_abea34de80cda221).

- [`image\gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L52655)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f(x := input_x; y := input_y; u := input_u; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:915](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b479e1e61293f51f).

- [`image\gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L53635)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c1i(x := input_x; y := input_y; u := input_u; v := input_v; rgba := input_rgba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:931](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_11d2ce12ede08557).

- [`image\gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L53656)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c3b(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:928](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L928)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2fbd110cbb945a0b).

- [`image\gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L52675)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c3f(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:927](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L927)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_583e272cf9f70dba).

- [`image\gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L53679)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c4b(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:930](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L930)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_78cb902f46d32a3c).

- [`image\gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L52697)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c4f(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:929](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d331c9a0e1f74b92).

- [`image\gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L52723)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:914](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_df8294107bc0a349).

- [`image\gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L53527)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_c1i(x := input_x; y := input_y; z := input_z; rgba := input_rgba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:926](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7c328b4e009137b6).

- [`image\gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L53546)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_c3b(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:923](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L923)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9151ab5016ca9ec6).

- [`image\gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L52741)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_c3f(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:922](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e23b7a6f6bb414dc).

- [`image\gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L53567)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_c4b(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:925](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L925)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4502c67976148b31).

- [`image\gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L52761)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_c4f(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:924](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_83a049ad7a835517).

- [`image\gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L52777)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:916](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L916)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_afb5342e99a5276d).

- [`image\gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L53698)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c1i(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; rgba := input_rgba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:936](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L936)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a56160733d4fb787).

- [`image\gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L53721)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c3b(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:933](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a103bb96d11440e5).

- [`image\gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L52799)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c3f(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:932](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L932)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_91a8ec0d9f572b51).

- [`image\gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L53746)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c4b(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:935](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L935)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d101696a3288d0a9).

- [`image\gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L52823)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c4f(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:934](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L934)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d6c4bdebb1fcffcc).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
