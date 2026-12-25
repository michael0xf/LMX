# Вершины и атрибуты — 1

Вершины и атрибуты — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-vertices"></a>
## Вершины и атрибуты

Атрибуты связывают данные вершины с входами шейдера. Для массива задаются число компонентов, тип, шаг между вершинами и смещение; индексный буфер позволяет использовать одну вершину в нескольких примитивах.

Треугольник использует три вершины с двумя координатами в каждой. Описание атрибута связывает пары из position с соответствующим входом шейдера.

```lmx
Vertices:
    position :[3][2]float [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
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

- [`image.gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44232)

  Рисует данные, используя связанное графическое состояние с index buffer и включенным созданием экземпляров.

  **Форма вызова [`SDL_DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44232):**

  ```lm2
  image.gpu\sdl\DrawGPUIndexedPrimitives(input_render_pass input_num_indices input_num_instances input_first_index input_vertex_offset input_first_instance)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны вызывать эту function перед binding графического конвейера.

  Обратите внимание, что parameter `first_vertex` и `first_instance` несовместимы со встроенными переменными vertex/instance ID в shader (например, SV_VertexID); GPU API и языки shader не определяют эти встроенные переменные последовательно, поэтому, если ваш shader зависит от них, единственный способ сохранить согласованность и переносимость поведения — всегда передавать 0 для коррелирующего parameter в вызовах отрисовки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2323)

  Источник: [SDL_gpu.h:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3549) · [LMX adapter: image.lm2:44219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44219) · [SDL_gpu.h:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3572) · [LMX adapter: image.lm2:44219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fde9cdf337cd570).

  <a id="reading-method-capi_9fde9cdf337cd570"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44366)

  Рисует данные, используя связанное графическое состояние с включенным index buffer и parameter рисования, заданными из buffer.

  **Форма вызова [`SDL_DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44366):**

  ```lm2
  image.gpu\sdl\DrawGPUIndexedPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer должен состоять из плотно упакованных наборов parameter отрисовки, каждый из которых соответствует макету SDL_GPUIndexedIndirectDrawCommand. Вы не должны вызывать эту function перед binding графического конвейера.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2405)

  Источник: [SDL_gpu.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3629) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44356) · [SDL_gpu.h:3645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3645) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78503fda954f92f6).

  <a id="reading-method-capi_78503fda954f92f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44247)

  Рисует данные, используя связанное графическое состояние.

  **Форма вызова [`SDL_DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L44247):**

  ```lm2
  image.gpu\sdl\DrawGPUPrimitives(input_render_pass input_num_vertices input_num_instances input_first_vertex input_first_instance)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны вызывать эту function перед binding графического конвейера.

  Обратите внимание, что parameter `first_vertex` и `first_instance` несовместимы со встроенными переменными vertex/instance ID в shader (например, SV_VertexID); GPU API и языки shader не определяют эти встроенные переменные последовательно, поэтому, если ваш shader зависит от них, единственный способ сохранить согласованность и переносимость поведения — всегда передавать 0 для коррелирующего parameter в вызовах отрисовки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2351)

  Источник: [SDL_gpu.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3580) · [LMX adapter: image.lm2:44237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44237) · [SDL_gpu.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3600) · [LMX adapter: image.lm2:44237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44237)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8c8d5186c1c9afb).

  <a id="reading-method-capi_f8c8d5186c1c9afb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44375)

  Рисует данные, используя связанное состояние графики и parameter рисования, заданные из buffer.

  **Форма вызова [`SDL_DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L44375):**

  ```lm2
  image.gpu\sdl\DrawGPUPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer должен состоять из плотно упакованных наборов parameter отрисовки, каждый из которых соответствует макету SDL_GPUIndirectDrawCommand. Вы не должны вызывать эту function перед binding графического конвейера.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2377)

  Источник: [SDL_gpu.h:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3607) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44356) · [SDL_gpu.h:3623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3623) · [LMX adapter: image.lm2:44356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff7cf206f1c931ac).

  <a id="reading-method-capi_ff7cf206f1c931ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7728)

  **Форма вызова [`glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7728):**

  ```lm2
  image.gpu\sdl\glArrayElement(input_i)
  ```

  <a id="worked-capi_110b2948973701b4"></a>
  **Пример на LMX · `glArrayElement`**

  Посчитаем вызовы `glArrayElement` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glArrayElement(i)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1182) · [LMX adapter: image.lm2:7723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7723) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_110b2948973701b4).

  <a id="reading-method-capi_110b2948973701b4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7719)

  **Форма вызова [`glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7719):**

  ```lm2
  image.gpu\sdl\glArrayElementEXT(input_i)
  ```

  Источник: [SDL_opengl_glext.h:9076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9076) · [LMX adapter: image.lm2:7714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7714) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2461c3a73a33c842).

  <a id="reading-method-capi_2461c3a73a33c842"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21176)

  **Форма вызова [`glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21176):**

  ```lm2
  image.gpu\sdl\glDrawElementsBaseVertex(input_mode input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1769) · [LMX adapter: image.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21163) · [gl.xml:11351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35625d803b774ee1).

  <a id="reading-method-capi_35625d803b774ee1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21193)

  **Форма вызова [`glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21193):**

  ```lm2
  image.gpu\sdl\glDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1381) · [LMX adapter: image.lm2:21180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21180) · [gl.xml:11359](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89810e6eb1ef3e9d).

  <a id="reading-method-capi_89810e6eb1ef3e9d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21202)

  **Форма вызова [`glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21202):**

  ```lm2
  image.gpu\sdl\glDrawElementsBaseVertexOES(input_mode input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-336) · [LMX adapter: image.lm2:21180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21180) · [gl.xml:11368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2d2e5bafc001790).

  <a id="reading-method-capi_a2d2e5bafc001790"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21312)

  **Форма вызова [`glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L21312):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertex(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1771) · [LMX adapter: image.lm2:21297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21297) · [gl.xml:11428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b35fd316d05cf0e5).

  <a id="reading-method-capi_b35fd316d05cf0e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21363)

  **Форма вызова [`glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21363):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstance(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Источник: [SDL_opengl_glext.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2450) · [LMX adapter: image.lm2:21346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21346) · [gl.xml:11437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0138ab2f5c58b4a1).

  <a id="reading-method-capi_0138ab2f5c58b4a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21384)

  **Форма вызова [`glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21384):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstanceEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1116) · [LMX adapter: image.lm2:21367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21367) · [gl.xml:11447](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2d10887552622c).

  <a id="reading-method-capi_1b2d10887552622c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21331)

  **Форма вызова [`glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L21331):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1383) · [LMX adapter: image.lm2:21316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21316) · [gl.xml:11458](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bad275c916442db6).

  <a id="reading-method-capi_bad275c916442db6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21341)

  **Форма вызова [`glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L21341):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseVertexOES(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-338) · [LMX adapter: image.lm2:21316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21316) · [gl.xml:11468](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11468)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0f8c4385062c0b).

  <a id="reading-method-capi_bb0f8c4385062c0b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L23530)

  **Форма вызова [`glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L23530):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsBaseVertex(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1770) · [LMX adapter: image.lm2:23514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23514) · [gl.xml:11556](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08001e031d9af623).

  <a id="reading-method-capi_08001e031d9af623"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L23550)

  **Форма вызова [`glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L23550):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsBaseVertexEXT(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1382) · [LMX adapter: image.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23534) · [gl.xml:11566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71299f92a5ce12c8).

  <a id="reading-method-capi_71299f92a5ce12c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L23561)

  **Форма вызова [`glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L23561):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsBaseVertexOES(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-337) · [LMX adapter: image.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23534) · [gl.xml:11577](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11577)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b87d9d3a5e84ffb5).

  <a id="reading-method-capi_b87d9d3a5e84ffb5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L25888)

  **Форма вызова [`glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L25888):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsBaseVertex(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1772) · [LMX adapter: image.lm2:25869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25869) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b39112b4386252fd).

  <a id="reading-method-capi_b39112b4386252fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L25911)

  **Форма вызова [`glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L25911):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-339) · [LMX adapter: image.lm2:25892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25892) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3528436ce0ef79c4).

  <a id="reading-method-capi_3528436ce0ef79c4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L18798)

  **Форма вызова [`glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L18798):**

  ```lm2
  image.gpu\sdl\glArrayObjectATI(input_array input_size input_type input_stride input_buffer input_offset)
  ```

  Источник: [SDL_opengl_glext.h:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6640) · [LMX adapter: image.lm2:18784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c07404587a5e892b).

  <a id="reading-method-capi_c07404587a5e892b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L41860)

  **Форма вызова [`glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L41860):**

  ```lm2
  image.gpu\sdl\glBindAttribLocation(input_program input_index input_name)
  ```

  Источник: [SDL_opengl_glext.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1046) · [LMX adapter: image.lm2:41851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41851) · [glBindAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindAttribLocation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcfd31bab6a09f44).

  <a id="reading-method-capi_dcfd31bab6a09f44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26259)

  **Форма вызова [`glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26259):**

  ```lm2
  image.gpu\sdl\glBindAttribLocationARB(input_programObj input_index input_name)
  ```

  Источник: [SDL_opengl_glext.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5175) · [LMX adapter: image.lm2:26250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26250) · [gl.xml:7519](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25091e71a1051936).

  <a id="reading-method-capi_25091e71a1051936"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8660)

  **Форма вызова [`glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8660):**

  ```lm2
  image.gpu\sdl\glBindVertexArray(input_array)
  ```

  Источник: [SDL_opengl_glext.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1582) · [LMX adapter: image.lm2:8655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8655) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbef5d04e4ddb355).

  <a id="reading-method-capi_cbef5d04e4ddb355"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8665)

  **Форма вызова [`glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8665):**

  ```lm2
  image.gpu\sdl\glBindVertexArrayAPPLE(input_array)
  ```

  Источник: [SDL_opengl_glext.h:6262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6262) · [LMX adapter: image.lm2:8655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8655) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29af377fb1b35a38).

  <a id="reading-method-capi_29af377fb1b35a38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8683)

  **Форма вызова [`glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8683):**

  ```lm2
  image.gpu\sdl\glBindVertexArrayOES(input_array)
  ```

  Источник: [SDL_opengles2_gl2ext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-743) · [LMX adapter: image.lm2:8678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8678) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_125cd9d38aa8c0df).

  <a id="reading-method-capi_125cd9d38aa8c0df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21698)

  **Форма вызова [`glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21698):**

  ```lm2
  image.gpu\sdl\glBinormalPointerEXT(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7023) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21689) · [gl.xml:7912](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b81ebb3cd02d970).

  <a id="reading-method-capi_2b81ebb3cd02d970"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26552)

  **Форма вызова [`glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26552):**

  ```lm2
  image.gpu\sdl\glColorPointer(input_size input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1169) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26537) · [glColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a8a22b6bee52af0).

  <a id="reading-method-capi_9a8a22b6bee52af0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26458)

  **Форма вызова [`glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26458):**

  ```lm2
  image.gpu\sdl\glColorPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9077) · [LMX adapter: image.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26446) · [gl.xml:9222](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7e678a12b4a7a18).

  <a id="reading-method-capi_e7e678a12b4a7a18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26379)

  **Форма вызова [`glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26379):**

  ```lm2
  image.gpu\sdl\glColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9520) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26366) · [gl.xml:9230](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b56be6ef6bee7ef).

  <a id="reading-method-capi_4b56be6ef6bee7ef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26590)

  **Форма вызова [`glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26590):**

  ```lm2
  image.gpu\sdl\glColorPointervINTEL(input_size input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9608) · [LMX adapter: image.lm2:26581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a35c6ae14cf5fb56).

  <a id="reading-method-capi_a35c6ae14cf5fb56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28818)

  **Форма вызова [`glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28818):**

  ```lm2
  image.gpu\sdl\glCreateVertexArrays(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3094) · [LMX adapter: image.lm2:28811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28811) · [glCreateVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a4391198e645b6d).

  <a id="reading-method-capi_8a4391198e645b6d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29290)

  **Форма вызова [`glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L29290):**

  ```lm2
  image.gpu\sdl\glDeleteVertexArrays(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1583) · [LMX adapter: image.lm2:29282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29282) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13ed1e1d583b972d).

  <a id="reading-method-capi_13ed1e1d583b972d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29297)

  **Форма вызова [`glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29297):**

  ```lm2
  image.gpu\sdl\glDeleteVertexArraysAPPLE(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6263) · [LMX adapter: image.lm2:29282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29282) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53eb23cfc5bca71f).

  <a id="reading-method-capi_53eb23cfc5bca71f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29309)

  **Форма вызова [`glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L29309):**

  ```lm2
  image.gpu\sdl\glDeleteVertexArraysOES(input_n input_arrays)
  ```

  Источник: [SDL_opengles2_gl2ext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-744) · [LMX adapter: image.lm2:29301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29301) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63e011fca6d6e9d7).

  <a id="reading-method-capi_63e011fca6d6e9d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9853)

  **Форма вызова [`glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9853):**

  ```lm2
  image.gpu\sdl\glDisableVertexArrayAttrib(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3095) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9846) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ce9976d7237c9e2).

  <a id="reading-method-capi_4ce9976d7237c9e2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9859)

  **Форма вызова [`glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9859):**

  ```lm2
  image.gpu\sdl\glDisableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7566) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9846) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95e81c389bcca92b).

  <a id="reading-method-capi_95e81c389bcca92b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30684)

  **Форма вызова [`glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30684):**

  ```lm2
  image.gpu\sdl\glDisableVertexArrayEXT(input_vaobj input_array)
  ```

  Источник: [SDL_opengl_glext.h:7564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7564) · [LMX adapter: image.lm2:30677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30677) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e95c30fe3e11d46d).

  <a id="reading-method-capi_e95c30fe3e11d46d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30606)

  **Форма вызова [`glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30606):**

  ```lm2
  image.gpu\sdl\glDisableVertexAttribAPPLE(input_index input_pname)
  ```

  Источник: [SDL_opengl_glext.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6307) · [LMX adapter: image.lm2:30599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0c38f66761bbe6b).

  <a id="reading-method-capi_a0c38f66761bbe6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9042)

  **Форма вызова [`glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9042):**

  ```lm2
  image.gpu\sdl\glDisableVertexAttribArray(input_index)
  ```

  Источник: [SDL_opengl_glext.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1053) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dd35c434f1fa84c).

  <a id="reading-method-capi_2dd35c434f1fa84c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9047)

  **Форма вызова [`glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9047):**

  ```lm2
  image.gpu\sdl\glDisableVertexAttribArrayARB(input_index)
  ```

  Источник: [SDL_opengl_glext.h:5154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5154) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ea76d7067f7c643).

  <a id="reading-method-capi_6ea76d7067f7c643"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L8445)

  **Форма вызова [`glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L8445):**

  ```lm2
  image.gpu\sdl\glEdgeFlagFormatNV(input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11923) · [LMX adapter: image.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8440) · [gl.xml:11734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8a888f11fcd8b44).

  <a id="reading-method-capi_a8a888f11fcd8b44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L29764)

  **Форма вызова [`glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L29764):**

  ```lm2
  image.gpu\sdl\glEdgeFlagPointer(input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1178) · [LMX adapter: image.lm2:29756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29756) · [glEdgeFlagPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlagPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_777972b82dbf4152).

  <a id="reading-method-capi_777972b82dbf4152"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L28662)

  **Форма вызова [`glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L28662):**

  ```lm2
  image.gpu\sdl\glEdgeFlagPointerEXT(input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9079) · [LMX adapter: image.lm2:28654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28654) · [gl.xml:11743](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_573cb3d3a8928ce4).

  <a id="reading-method-capi_573cb3d3a8928ce4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L28367)

  **Форма вызова [`glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L28367):**

  ```lm2
  image.gpu\sdl\glEdgeFlagPointerListIBM(input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9522) · [LMX adapter: image.lm2:28358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28358) · [gl.xml:11749](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f48e822c93630c1).

  <a id="reading-method-capi_3f48e822c93630c1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24427)

  **Форма вызова [`glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24427):**

  ```lm2
  image.gpu\sdl\glElementPointerAPPLE(input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6134) · [LMX adapter: image.lm2:24420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24420) · [gl.xml:11760](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdd3cd17314e79a1).

  <a id="reading-method-capi_fdd3cd17314e79a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L24433)

  **Форма вызова [`glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L24433):**

  ```lm2
  image.gpu\sdl\glElementPointerATI(input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6355) · [LMX adapter: image.lm2:24420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24420) · [gl.xml:11765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a05467813ffba44).

  <a id="reading-method-capi_5a05467813ffba44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9866)

  **Форма вызова [`glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9866):**

  ```lm2
  image.gpu\sdl\glEnableVertexArrayAttrib(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3096) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9846) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_050f1e54ce3cf0f4).

  <a id="reading-method-capi_050f1e54ce3cf0f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9872)

  **Форма вызова [`glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9872):**

  ```lm2
  image.gpu\sdl\glEnableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7565) · [LMX adapter: image.lm2:9846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9846) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1185ee4daa5c5b92).

  <a id="reading-method-capi_1185ee4daa5c5b92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30690)

  **Форма вызова [`glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L30690):**

  ```lm2
  image.gpu\sdl\glEnableVertexArrayEXT(input_vaobj input_array)
  ```

  Источник: [SDL_opengl_glext.h:7563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7563) · [LMX adapter: image.lm2:30677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30677) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31201c25cf7faaa1).

  <a id="reading-method-capi_31201c25cf7faaa1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30612)

  **Форма вызова [`glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30612):**

  ```lm2
  image.gpu\sdl\glEnableVertexAttribAPPLE(input_index input_pname)
  ```

  Источник: [SDL_opengl_glext.h:6306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6306) · [LMX adapter: image.lm2:30599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ec75af52a5d4d76).

  <a id="reading-method-capi_7ec75af52a5d4d76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9052)

  **Форма вызова [`glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L9052):**

  ```lm2
  image.gpu\sdl\glEnableVertexAttribArray(input_index)
  ```

  Источник: [SDL_opengl_glext.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1054) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee23b6af9e8db999).

  <a id="reading-method-capi_ee23b6af9e8db999"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9057)

  **Форма вызова [`glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L9057):**

  ```lm2
  image.gpu\sdl\glEnableVertexAttribArrayARB(input_index)
  ```

  Источник: [SDL_opengl_glext.h:5153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5153) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9037) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c21f012626a1c6d).

  <a id="reading-method-capi_0c21f012626a1c6d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L21705)

  **Форма вызова [`glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L21705):**

  ```lm2
  image.gpu\sdl\glFogCoordPointer(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-724) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21689) · [gl.xml:12237](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12237)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee609001c281af6e).

  <a id="reading-method-capi_ee609001c281af6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21712)

  **Форма вызова [`glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21712):**

  ```lm2
  image.gpu\sdl\glFogCoordPointerEXT(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7672) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21689) · [gl.xml:12243](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fff52be508d1f2a4).

  <a id="reading-method-capi_fff52be508d1f2a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20116)

  **Форма вызова [`glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20116):**

  ```lm2
  image.gpu\sdl\glFogCoordPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9523) · [LMX adapter: image.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20105) · [gl.xml:12250](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2c9dd0875609a3d).

  <a id="reading-method-capi_f2c9dd0875609a3d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28824)

  **Форма вызова [`glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L28824):**

  ```lm2
  image.gpu\sdl\glGenVertexArrays(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1584) · [LMX adapter: image.lm2:28811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28811) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1419fae2c065620d).

  <a id="reading-method-capi_1419fae2c065620d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28830)

  **Форма вызова [`glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28830):**

  ```lm2
  image.gpu\sdl\glGenVertexArraysAPPLE(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6264) · [LMX adapter: image.lm2:28811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28811) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_002644d7363bbb6a).

  <a id="reading-method-capi_002644d7363bbb6a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L28841)

  **Форма вызова [`glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L28841):**

  ```lm2
  image.gpu\sdl\glGenVertexArraysOES(input_n input_arrays)
  ```

  Источник: [SDL_opengles2_gl2ext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-745) · [LMX adapter: image.lm2:28834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28834) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_baf24475d6dcbe29).

  <a id="reading-method-capi_baf24475d6dcbe29"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L41310)

  **Форма вызова [`glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L41310):**

  ```lm2
  image.gpu\sdl\glGetActiveAttrib(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1055) · [LMX adapter: image.lm2:41292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41292) · [glGetActiveAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dad58de22e7b9329).

  <a id="reading-method-capi_dad58de22e7b9329"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L26234)

  **Форма вызова [`glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L26234):**

  ```lm2
  image.gpu\sdl\glGetActiveAttribARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5176) · [LMX adapter: image.lm2:26217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26217) · [gl.xml:13061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2977b3ceefab4833).

  <a id="reading-method-capi_2977b3ceefab4833"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16021)

  **Форма вызова [`glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16021):**

  ```lm2
  image.gpu\sdl\glGetArrayObjectfvATI(input_array input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6641) · [LMX adapter: image.lm2:16013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16013) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d201787d40e1412).

  <a id="reading-method-capi_0d201787d40e1412"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L16317)

  **Форма вызова [`glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L16317):**

  ```lm2
  image.gpu\sdl\glGetArrayObjectivATI(input_array input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6642) · [LMX adapter: image.lm2:16309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16309) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1aa3aed67a7820b2).

  <a id="reading-method-capi_1aa3aed67a7820b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42058)

  **Форма вызова [`glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L42058):**

  ```lm2
  image.gpu\sdl\glGetAttribLocation(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1058) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42050) · [glGetAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttribLocation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc9505a344fdaf8).

  <a id="reading-method-capi_5cc9505a344fdaf8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26271)

  **Форма вызова [`glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26271):**

  ```lm2
  image.gpu\sdl\glGetAttribLocationARB(input_programObj input_name)
  ```

  Источник: [SDL_opengl_glext.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5177) · [LMX adapter: image.lm2:26264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26264) · [gl.xml:13195](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bc35c794ac623d3).

  <a id="reading-method-capi_9bc35c794ac623d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22800)

  **Форма вызова [`glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22800):**

  ```lm2
  image.gpu\sdl\glGetMapAttribParameterfvNV(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10232) · [LMX adapter: image.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c07423964ced08a1).

  <a id="reading-method-capi_c07423964ced08a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L22854)

  **Форма вызова [`glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L22854):**

  ```lm2
  image.gpu\sdl\glGetMapAttribParameterivNV(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10231) · [LMX adapter: image.lm2:22843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d8e555ed431066b).

  <a id="reading-method-capi_2d8e555ed431066b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24389)

  **Форма вызова [`glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24389):**

  ```lm2
  image.gpu\sdl\glGetPointerIndexedvEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7433) · [LMX adapter: image.lm2:24380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24380) · [gl.xml:14794](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fa8966d63358d02).

  <a id="reading-method-capi_7fa8966d63358d02"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24376)

  **Форма вызова [`glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24376):**

  ```lm2
  image.gpu\sdl\glGetPointeri_vEXT(input_pname input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7520) · [LMX adapter: image.lm2:24367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24367) · [gl.xml:14800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2ff920c09b1edcc).

  <a id="reading-method-capi_a2ff920c09b1edcc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L26059)

  **Форма вызова [`glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L26059):**

  ```lm2
  image.gpu\sdl\glGetPointerv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1180) · [LMX adapter: image.lm2:26051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26051) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8523f599721216d).

  <a id="reading-method-capi_a8523f599721216d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L26023)

  **Форма вызова [`glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L26023):**

  ```lm2
  image.gpu\sdl\glGetPointervEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9080) · [LMX adapter: image.lm2:26015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26015) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9958c8ccb88018c).

  <a id="reading-method-capi_c9958c8ccb88018c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L26035)

  **Форма вызова [`glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L26035):**

  ```lm2
  image.gpu\sdl\glGetPointervKHR(input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-134) · [LMX adapter: image.lm2:26027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26027) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21d6680662cd71d).

  <a id="reading-method-capi_a21d6680662cd71d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L40724)

  **Форма вызова [`glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L40724):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIndexed64iv(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3107) · [LMX adapter: image.lm2:40708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40708) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8911345573e76a3a).

  <a id="reading-method-capi_8911345573e76a3a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L40667)

  **Форма вызова [`glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L40667):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIndexediv(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3106) · [LMX adapter: image.lm2:40651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40651) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48339301eb0df9f4).

  <a id="reading-method-capi_48339301eb0df9f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40675)

  **Форма вызова [`glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40675):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIntegeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7569) · [LMX adapter: image.lm2:40651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40651) · [gl.xml:15976](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fce4243e08abbe08).

  <a id="reading-method-capi_fce4243e08abbe08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34160)

  **Форма вызова [`glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34160):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayIntegervEXT(input_vaobj input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7567) · [LMX adapter: image.lm2:34151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34151) · [gl.xml:15983](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73a84ef26145aace).

  <a id="reading-method-capi_73a84ef26145aace"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40828)

  **Форма вызова [`glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L40828):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayPointeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7570) · [LMX adapter: image.lm2:40818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40818) · [gl.xml:15989](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4614055ec825664d).

  <a id="reading-method-capi_4614055ec825664d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34974)

  **Форма вызова [`glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34974):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayPointervEXT(input_vaobj input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7568) · [LMX adapter: image.lm2:34965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34965) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91bf98eb40edadc9).

  <a id="reading-method-capi_91bf98eb40edadc9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L34167)

  **Форма вызова [`glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L34167):**

  ```lm2
  image.gpu\sdl\glGetVertexArrayiv(input_vaobj input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3105) · [LMX adapter: image.lm2:34151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34151) · [glGetVertexArrayiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayiv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ae33da01d4fb767).

  <a id="reading-method-capi_0ae33da01d4fb767"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33595)

  **Форма вызова [`glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33595):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribArrayObjectfvATI(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6656) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33586) · [gl.xml:16008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c09ce6a47a17f81e).

  <a id="reading-method-capi_c09ce6a47a17f81e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33872)

  **Форма вызова [`glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33872):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribArrayObjectivATI(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6657) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33863) · [gl.xml:16014](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16014)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039dd27251d8381d).

  <a id="reading-method-capi_039dd27251d8381d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L33883)

  **Форма вызова [`glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L33883):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIiv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1518) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ee1856685332013).

  <a id="reading-method-capi_7ee1856685332013"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33894)

  **Форма вызова [`glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33894):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIivEXT(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7937) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41567e3c3f339d14).

  <a id="reading-method-capi_41567e3c3f339d14"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L34359)

  **Форма вызова [`glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L34359):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIuiv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1519) · [LMX adapter: image.lm2:34346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34346) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc5a74e2a635de7c).

  <a id="reading-method-capi_bc5a74e2a635de7c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34370)

  **Форма вызова [`glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34370):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribIuivEXT(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7938) · [LMX adapter: image.lm2:34346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34346) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b80c5292c4dce101).

  <a id="reading-method-capi_b80c5292c4dce101"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L33484)

  **Форма вызова [`glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L33484):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLdv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2307) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd445e47705fa621).

  <a id="reading-method-capi_fd445e47705fa621"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33495)

  **Форма вызова [`glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33495):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLdvEXT(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9126) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd9487fc1871a248).

  <a id="reading-method-capi_fd9487fc1871a248"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34266)

  **Форма вызова [`glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34266):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLi64vNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11871) · [LMX adapter: image.lm2:34257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34257) · [gl.xml:16059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80314c64c328520b).

  <a id="reading-method-capi_80314c64c328520b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L34515)

  **Форма вызова [`glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L34515):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLui64vARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3245) · [LMX adapter: image.lm2:34506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34506) · [gl.xml:16065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14c5c70dc5d32036).

  <a id="reading-method-capi_14c5c70dc5d32036"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34522)

  **Форма вызова [`glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34522):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribLui64vNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11872) · [LMX adapter: image.lm2:34506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34506) · [gl.xml:16071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8c335a9f14681ce).

  <a id="reading-method-capi_d8c335a9f14681ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L34945)

  **Форма вызова [`glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L34945):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribPointerv(input_index input_pname input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1070) · [LMX adapter: image.lm2:34935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34935) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09516eb85794688c).

  <a id="reading-method-capi_09516eb85794688c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L34953)

  **Форма вызова [`glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L34953):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribPointervARB(input_index input_pname input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:5158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5158) · [LMX adapter: image.lm2:34935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34935) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_534acaedfc18e241).

  <a id="reading-method-capi_534acaedfc18e241"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L34961)

  **Форма вызова [`glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L34961):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribPointervNV(input_index input_pname input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:12095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12095) · [LMX adapter: image.lm2:34935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34935) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e5a76fb4d79073e).

  <a id="reading-method-capi_2e5a76fb4d79073e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L33506)

  **Форма вызова [`glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L33506):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribdv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1067) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93f1fc430122f5b9).

  <a id="reading-method-capi_93f1fc430122f5b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L33517)

  **Форма вызова [`glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L33517):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribdvARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5155) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43068869f4319ce1).

  <a id="reading-method-capi_43068869f4319ce1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L33528)

  **Форма вызова [`glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L33528):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribdvNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12092) · [LMX adapter: image.lm2:33471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33471) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08d53c9b7204aebb).

  <a id="reading-method-capi_08d53c9b7204aebb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L33606)

  **Форма вызова [`glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L33606):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribfv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1068) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33586) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4140388dd0efa2b6).

  <a id="reading-method-capi_4140388dd0efa2b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L33617)

  **Форма вызова [`glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L33617):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribfvARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5156) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33586) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_597d063b5a494442).

  <a id="reading-method-capi_597d063b5a494442"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L33628)

  **Форма вызова [`glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L33628):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribfvNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12093) · [LMX adapter: image.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33586) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9bdcaaca602acee).

  <a id="reading-method-capi_d9bdcaaca602acee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L33905)

  **Форма вызова [`glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L33905):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribiv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1069) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e74e509493301d03).

  <a id="reading-method-capi_e74e509493301d03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L33916)

  **Форма вызова [`glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L33916):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribivARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5157) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f438a8387ba31c75).

  <a id="reading-method-capi_f438a8387ba31c75"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L33927)

  **Форма вызова [`glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L33927):**

  ```lm2
  image.gpu\sdl\glGetVertexAttribivNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12094) · [LMX adapter: image.lm2:33863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33863) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6084730d1d72e0f6).

  <a id="reading-method-capi_6084730d1d72e0f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20703)

  **Форма вызова [`glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20703):**

  ```lm2
  image.gpu\sdl\glIndexFormatNV(input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11921) · [LMX adapter: image.lm2:20690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20690) · [gl.xml:16673](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16673)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbf7e49f8fb21387).

  <a id="reading-method-capi_cbf7e49f8fb21387"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L22025)

  **Форма вызова [`glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L22025):**

  ```lm2
  image.gpu\sdl\glIndexPointer(input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1172) · [LMX adapter: image.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22014) · [glIndexPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_147e797f58c93fd5).

  <a id="reading-method-capi_147e797f58c93fd5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21656)

  **Форма вызова [`glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21656):**

  ```lm2
  image.gpu\sdl\glIndexPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9081) · [LMX adapter: image.lm2:21646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21646) · [gl.xml:16699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a912b8a63db4a48a).

  <a id="reading-method-capi_a912b8a63db4a48a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20124)

  **Форма вызова [`glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20124):**

  ```lm2
  image.gpu\sdl\glIndexPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9524) · [LMX adapter: image.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20105) · [gl.xml:16706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16706)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03666a5efafeab0).

  <a id="reading-method-capi_e03666a5efafeab0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L22010)

  **Форма вызова [`glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L22010):**

  ```lm2
  image.gpu\sdl\glInterleavedArrays(input_format input_stride input_pointer)
  ```

  Источник: [SDL_opengl.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1189) · [LMX adapter: image.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21999) · [glInterleavedArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glInterleavedArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd3b0b4e23121d6f).

  <a id="reading-method-capi_bd3b0b4e23121d6f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8646)

  **Форма вызова [`glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8646):**

  ```lm2
  image.gpu\sdl\glIsVertexArray(input_array)
  ```

  <a id="worked-capi_41c0ae96e38e6b12"></a>
  **Пример на LMX · `glIsVertexArray`**

  Соберём входные данные для `glIsVertexArray` в одном описании метода.

  ```lm2
  ReadGlIsVertexArray:
      array :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glIsVertexArray(array)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1585) · [LMX adapter: image.lm2:8641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8641) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41c0ae96e38e6b12).

  <a id="reading-method-capi_41c0ae96e38e6b12"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8651)

  **Форма вызова [`glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8651):**

  ```lm2
  image.gpu\sdl\glIsVertexArrayAPPLE(input_array)
  ```

  Источник: [SDL_opengl_glext.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6265) · [LMX adapter: image.lm2:8641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8641) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edca50ed76da2138).

  <a id="reading-method-capi_edca50ed76da2138"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8674)

  **Форма вызова [`glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8674):**

  ```lm2
  image.gpu\sdl\glIsVertexArrayOES(input_array)
  ```

  Источник: [SDL_opengles2_gl2ext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-746) · [LMX adapter: image.lm2:8669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8669) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d73ce5ca47ac802).

  <a id="reading-method-capi_4d73ce5ca47ac802"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30595)

  **Форма вызова [`glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30595):**

  ```lm2
  image.gpu\sdl\glIsVertexAttribEnabledAPPLE(input_index input_pname)
  ```

  Источник: [SDL_opengl_glext.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6308) · [LMX adapter: image.lm2:30588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6baf8795d20effc).

  <a id="reading-method-capi_a6baf8795d20effc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L27157)

  **Форма вызова [`glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L27157):**

  ```lm2
  image.gpu\sdl\glLockArraysEXT(input_first input_count)
  ```

  Источник: [SDL_opengl_glext.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6906) · [LMX adapter: image.lm2:27150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27150) · [gl.xml:17405](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_992b99ae4bb9f57b).

  <a id="reading-method-capi_992b99ae4bb9f57b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26492)

  **Форма вызова [`glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26492):**

  ```lm2
  image.gpu\sdl\glMatrixIndexPointerARB(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3984) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26481) · [gl.xml:17788](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1337f3ecdd5ba7d3).

  <a id="reading-method-capi_1337f3ecdd5ba7d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20709)

  **Форма вызова [`glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20709):**

  ```lm2
  image.gpu\sdl\glNormalFormatNV(input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11919) · [LMX adapter: image.lm2:20690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20690) · [gl.xml:19800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88811f0a3bf36f24).

  <a id="reading-method-capi_88811f0a3bf36f24"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L22035)

  **Форма вызова [`glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L22035):**

  ```lm2
  image.gpu\sdl\glNormalPointer(input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1166) · [LMX adapter: image.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22014) · [glNormalPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormalPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26762b4d988fddd6).

  <a id="reading-method-capi_26762b4d988fddd6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21664)

  **Форма вызова [`glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21664):**

  ```lm2
  image.gpu\sdl\glNormalPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9082) · [LMX adapter: image.lm2:21646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21646) · [gl.xml:19821](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19821)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81634215e578e724).

  <a id="reading-method-capi_81634215e578e724"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20132)

  **Форма вызова [`glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L20132):**

  ```lm2
  image.gpu\sdl\glNormalPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9525) · [LMX adapter: image.lm2:20105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20105) · [gl.xml:19828](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64d81578e84bb09).

  <a id="reading-method-capi_f64d81578e84bb09"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24590)

  **Форма вызова [`glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24590):**

  ```lm2
  image.gpu\sdl\glNormalPointervINTEL(input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9607) · [LMX adapter: image.lm2:24583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24583) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_506137fac60ccb52).

  <a id="reading-method-capi_506137fac60ccb52"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L21733)

  **Форма вызова [`glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L21733):**

  ```lm2
  image.gpu\sdl\glReplacementCodePointerSUN(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:13108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13108) · [LMX adapter: image.lm2:21724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21724) · [gl.xml:22608](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8794bdbc4f2e19bb).

  <a id="reading-method-capi_8794bdbc4f2e19bb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8790)

  **Форма вызова [`glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8790):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13102) · [LMX adapter: image.lm2:8785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8785) · [gl.xml:22692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ec91e0446a4087e).

  <a id="reading-method-capi_7ec91e0446a4087e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26504)

  **Форма вызова [`glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L26504):**

  ```lm2
  image.gpu\sdl\glSecondaryColorPointer(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-741) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26481) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_314423dc95e8251f).

  <a id="reading-method-capi_314423dc95e8251f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26516)

  **Форма вызова [`glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26516):**

  ```lm2
  image.gpu\sdl\glSecondaryColorPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:8373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8373) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26481) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bee7a3a049af0028).

  <a id="reading-method-capi_bee7a3a049af0028"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26388)

  **Форма вызова [`glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26388):**

  ```lm2
  image.gpu\sdl\glSecondaryColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9521) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26366) · [gl.xml:23342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26e6b29104a375a4).

  <a id="reading-method-capi_26e6b29104a375a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4962)

  **Форма вызова [`glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4962):**

  ```lm2
  image.gpu\sdl\glTangent3bEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7002) · [LMX adapter: image.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4955) · [gl.xml:23772](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23772)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd040758ebbe4613).

  <a id="reading-method-capi_cd040758ebbe4613"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46846)

  **Форма вызова [`glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46846):**

  ```lm2
  image.gpu\sdl\glTangent3bvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7003) · [LMX adapter: image.lm2:46826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46826) · [gl.xml:23779](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23779)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43b5e09f4dac1238).

  <a id="reading-method-capi_43b5e09f4dac1238"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5285)

  **Форма вызова [`glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5285):**

  ```lm2
  image.gpu\sdl\glTangent3dEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7004) · [LMX adapter: image.lm2:5278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5278) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e73fae24ec17d913).

  <a id="reading-method-capi_e73fae24ec17d913"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46994)

  **Форма вызова [`glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46994):**

  ```lm2
  image.gpu\sdl\glTangent3dvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7005) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_898e9ed68a86bd81).

  <a id="reading-method-capi_898e9ed68a86bd81"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L7251)

  **Форма вызова [`glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L7251):**

  ```lm2
  image.gpu\sdl\glTangent3fEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7006) · [LMX adapter: image.lm2:7244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7244) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bd04c99cb076b24).

  <a id="reading-method-capi_4bd04c99cb076b24"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47447)

  **Форма вызова [`glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47447):**

  ```lm2
  image.gpu\sdl\glTangent3fvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7007) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1abec843f5235aed).

  <a id="reading-method-capi_1abec843f5235aed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7978)

  **Форма вызова [`glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7978):**

  ```lm2
  image.gpu\sdl\glTangent3iEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7008) · [LMX adapter: image.lm2:7971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7971) · [gl.xml:23805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_091fe49baded62d7).

  <a id="reading-method-capi_091fe49baded62d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47702)

  **Форма вызова [`glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47702):**

  ```lm2
  image.gpu\sdl\glTangent3ivEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7009) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [gl.xml:23812](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0ecaa80131ad0d2).

  <a id="reading-method-capi_c0ecaa80131ad0d2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8278)

  **Форма вызова [`glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8278):**

  ```lm2
  image.gpu\sdl\glTangent3sEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7010) · [LMX adapter: image.lm2:8271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8271) · [gl.xml:23816](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23816)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86faefecb7628446).

  <a id="reading-method-capi_86faefecb7628446"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47870)

  **Форма вызова [`glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47870):**

  ```lm2
  image.gpu\sdl\glTangent3svEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7011) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [gl.xml:23823](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85b60b52085e9f64).

  <a id="reading-method-capi_85b60b52085e9f64"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21719)

  **Форма вызова [`glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L21719):**

  ```lm2
  image.gpu\sdl\glTangentPointerEXT(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7022) · [LMX adapter: image.lm2:21689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21689) · [gl.xml:23827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f3407664357eb1a).

  <a id="reading-method-capi_5f3407664357eb1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L46181)

  **Форма вызова [`glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L46181):**

  ```lm2
  image.gpu\sdl\glUnlockArraysEXT()
  ```

  Источник: [SDL_opengl_glext.h:6907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6907) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1c45948c20b1b55).

  <a id="reading-method-capi_a1c45948c20b1b55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9796)

  **Форма вызова [`glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9796):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribBinding(input_vaobj input_attribindex input_bindingindex)
  ```

  Источник: [SDL_opengl_glext.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3100) · [LMX adapter: image.lm2:9788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9788) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e24088ee2899d6d9).

  <a id="reading-method-capi_e24088ee2899d6d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L40985)

  **Форма вызова [`glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L40985):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribFormat(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3101) · [LMX adapter: image.lm2:40968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40968) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fea6f8831e627e6b).

  <a id="reading-method-capi_fea6f8831e627e6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L41062)

  **Форма вызова [`glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L41062):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribIFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:3102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3102) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41049) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fa61031125043eb).

  <a id="reading-method-capi_9fa61031125043eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L41072)

  **Форма вызова [`glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L41072):**

  ```lm2
  image.gpu\sdl\glVertexArrayAttribLFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3103) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41049) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc0ca970f0adad39).

  <a id="reading-method-capi_cc0ca970f0adad39"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9814)

  **Форма вызова [`glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9814):**

  ```lm2
  image.gpu\sdl\glVertexArrayBindingDivisor(input_vaobj input_bindingindex input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3104) · [LMX adapter: image.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9807) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1a1a3eb2011fb04).

  <a id="reading-method-capi_c1a1a3eb2011fb04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41014)

  **Форма вызова [`glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41014):**

  ```lm2
  image.gpu\sdl\glVertexArrayColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7553) · [LMX adapter: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b75d7fac88dfff).

  <a id="reading-method-capi_79b75d7fac88dfff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41216)

  **Форма вызова [`glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41216):**

  ```lm2
  image.gpu\sdl\glVertexArrayEdgeFlagOffsetEXT(input_vaobj input_buffer input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7554) · [LMX adapter: image.lm2:41206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41206) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d56cfc18a68e6e22).

  <a id="reading-method-capi_d56cfc18a68e6e22"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40541)

  **Форма вызова [`glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40541):**

  ```lm2
  image.gpu\sdl\glVertexArrayFogCoordOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7559) · [LMX adapter: image.lm2:40529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_193ffc2fca927a36).

  <a id="reading-method-capi_193ffc2fca927a36"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40550)

  **Форма вызова [`glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40550):**

  ```lm2
  image.gpu\sdl\glVertexArrayIndexOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7555) · [LMX adapter: image.lm2:40529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5aea8fb928ddbe1).

  <a id="reading-method-capi_c5aea8fb928ddbe1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40559)

  **Форма вызова [`glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40559):**

  ```lm2
  image.gpu\sdl\glVertexArrayNormalOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7556) · [LMX adapter: image.lm2:40529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840a0718b91b970c).

  <a id="reading-method-capi_840a0718b91b970c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18164)

  **Форма вызова [`glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18164):**

  ```lm2
  image.gpu\sdl\glVertexArrayParameteriAPPLE(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6282) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a25bebd1c8676577).

  <a id="reading-method-capi_a25bebd1c8676577"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28742)

  **Форма вызова [`glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28742):**

  ```lm2
  image.gpu\sdl\glVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6280) · [LMX adapter: image.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28729) · [gl.xml:27162](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2395091a3bb60e8).

  <a id="reading-method-capi_a2395091a3bb60e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L28710)

  **Форма вызова [`glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L28710):**

  ```lm2
  image.gpu\sdl\glVertexArrayRangeNV(input_length input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:11824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11824) · [LMX adapter: image.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28703) · [gl.xml:27167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3f135eeca126325).

  <a id="reading-method-capi_a3f135eeca126325"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41024)

  **Форма вызова [`glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41024):**

  ```lm2
  image.gpu\sdl\glVertexArraySecondaryColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7560) · [LMX adapter: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_464de3e6431a5026).

  <a id="reading-method-capi_464de3e6431a5026"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9803)

  **Форма вызова [`glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9803):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribBindingEXT(input_vaobj input_attribindex input_bindingindex)
  ```

  Источник: [SDL_opengl_glext.h:7605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7605) · [LMX adapter: image.lm2:9788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9788) · [gl.xml:27190](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27190)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07838133c312bdb2).

  <a id="reading-method-capi_07838133c312bdb2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9842)

  **Форма вызова [`glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9842):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribDivisorEXT(input_vaobj input_index input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:7609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7609) · [LMX adapter: image.lm2:9835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9835) · [gl.xml:27196](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fbbe09c96ab96a4).

  <a id="reading-method-capi_3fbbe09c96ab96a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L40995)

  **Форма вызова [`glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L40995):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribFormatEXT(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:7602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7602) · [LMX adapter: image.lm2:40968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40968) · [gl.xml:27202](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27202)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1baa6405ba5c309b).

  <a id="reading-method-capi_1baa6405ba5c309b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41081)

  **Форма вызова [`glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41081):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribIFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:7603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7603) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41049) · [gl.xml:27211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fd254329acbaf).

  <a id="reading-method-capi_8c6fd254329acbaf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41597)

  **Форма вызова [`glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41597):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribIOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7562) · [LMX adapter: image.lm2:41582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9ce814eebc5bc48).

  <a id="reading-method-capi_d9ce814eebc5bc48"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41090)

  **Форма вызова [`glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L41090):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribLFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7604) · [LMX adapter: image.lm2:41049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41049) · [gl.xml:27229](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dacfda274968cd24).

  <a id="reading-method-capi_dacfda274968cd24"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41608)

  **Форма вызова [`glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41608):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribLOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7607) · [LMX adapter: image.lm2:41582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2289b502962ece19).

  <a id="reading-method-capi_2289b502962ece19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41577)

  **Форма вызова [`glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41577):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexAttribOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_normalized input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7561) · [LMX adapter: image.lm2:41560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41560) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_568e5a09698d2293).

  <a id="reading-method-capi_568e5a09698d2293"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9821)

  **Форма вызова [`glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9821):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexBindingDivisorEXT(input_vaobj input_bindingindex input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:7606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7606) · [LMX adapter: image.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9807) · [gl.xml:27258](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27258)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ca577d40080bce7).

  <a id="reading-method-capi_7ca577d40080bce7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41044)

  **Форма вызова [`glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41044):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7552) · [LMX adapter: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d32b59f482bb2636).

  <a id="reading-method-capi_d32b59f482bb2636"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Контрольные точки evaluator: размер компоненты, шаги в элементах, число точек и параметрические границы. |

- [`image.gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40374)

  **Форма вызова [`glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40374):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib1dAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl_glext.h:6309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6309) · [LMX adapter: image.lm2:40360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40360) · [gl.xml:17678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b0e9bfa885ea6d6).

  <a id="reading-method-capi_4b0e9bfa885ea6d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40920)

  **Форма вызова [`glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40920):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib1fAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl_glext.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6310) · [LMX adapter: image.lm2:40906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40906) · [gl.xml:17688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0431be5d4e1ed243).

  <a id="reading-method-capi_0431be5d4e1ed243"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40355)

  **Форма вызова [`glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40355):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib2dAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl_glext.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6311) · [LMX adapter: image.lm2:40335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40335) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8246809d500473ea).

  <a id="reading-method-capi_8246809d500473ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40901)

  **Форма вызова [`glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L40901):**

  ```lm2
  image.gpu\sdl\glMapVertexAttrib2fAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl_glext.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6312) · [LMX adapter: image.lm2:40881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f7a0b2c953581e).

  <a id="reading-method-capi_c9f7a0b2c953581e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L30184)

  **Форма вызова [`glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L30184):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1d(input_index input_x)
  ```

  <a id="worked-capi_8f71de77518eccec"></a>
  **Пример на LMX · `glVertexAttrib1d`**

  Посчитаем вызовы `glVertexAttrib1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexAttrib1d(index x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1096) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f71de77518eccec).

  <a id="reading-method-capi_8f71de77518eccec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L30190)

  **Форма вызова [`glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L30190):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dARB(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5116) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dbfeaeecd02ffe8).

  <a id="reading-method-capi_0dbfeaeecd02ffe8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L30196)

  **Форма вызова [`glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L30196):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dNV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:12107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12107) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c20178680d80c71).

  <a id="reading-method-capi_1c20178680d80c71"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Нормаль и цвет в методах, передающих сразу несколько свойств вершины. |
| `mode`, `n` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image.gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L6077)

  **Форма вызова [`glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L6077):**

  ```lm2
  image.gpu\sdl\glClientActiveVertexStreamATI(input_stream)
  ```

  Источник: [SDL_opengl_glext.h:6761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6761) · [LMX adapter: image.lm2:6072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6072) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_accf8bf85d2ce529).

  <a id="reading-method-capi_accf8bf85d2ce529"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7065)

  **Форма вызова [`glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7065):**

  ```lm2
  image.gpu\sdl\glColor3fVertex3fSUN(input_r input_g input_b input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13159) · [LMX adapter: image.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7055) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9811abacd0ee505).

  <a id="reading-method-capi_f9811abacd0ee505"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47297)

  **Форма вызова [`glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47297):**

  ```lm2
  image.gpu\sdl\glColor3fVertex3fvSUN(input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13160) · [LMX adapter: image.lm2:47291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47291) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bfb3303d2c52023).

  <a id="reading-method-capi_1bfb3303d2c52023"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6984)

  **Форма вызова [`glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6984):**

  ```lm2
  image.gpu\sdl\glColor4fNormal3fVertex3fSUN(input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13163) · [LMX adapter: image.lm2:6970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6970) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adaf3d799809e93a).

  <a id="reading-method-capi_adaf3d799809e93a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47273)

  **Форма вызова [`glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47273):**

  ```lm2
  image.gpu\sdl\glColor4fNormal3fVertex3fvSUN(input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13164) · [LMX adapter: image.lm2:47266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47266) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7d6c8b07cd630d6).

  <a id="reading-method-capi_a7d6c8b07cd630d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L29874)

  **Форма вызова [`glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L29874):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex2fSUN(input_r input_g input_b input_a input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:13155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13155) · [LMX adapter: image.lm2:29863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29863) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_447bf5bab5af81ab).

  <a id="reading-method-capi_447bf5bab5af81ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45736)

  **Форма вызова [`glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45736):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex2fvSUN(input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13156) · [LMX adapter: image.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45729) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5789595ac38beecd).

  <a id="reading-method-capi_5789595ac38beecd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L29891)

  **Форма вызова [`glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L29891):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex3fSUN(input_r input_g input_b input_a input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13157) · [LMX adapter: image.lm2:29879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29879) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdcbce86a23175e3).

  <a id="reading-method-capi_fdcbce86a23175e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45742)

  **Форма вызова [`glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45742):**

  ```lm2
  image.gpu\sdl\glColor4ubVertex3fvSUN(input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13158) · [LMX adapter: image.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45729) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36559bd2096a4a7d).

  <a id="reading-method-capi_36559bd2096a4a7d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6966)

  **Форма вызова [`glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6966):**

  ```lm2
  image.gpu\sdl\glNormal3fVertex3fSUN(input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13161) · [LMX adapter: image.lm2:6956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5fca7b7ee654cdd).

  <a id="reading-method-capi_b5fca7b7ee654cdd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47339)

  **Форма вызова [`glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47339):**

  ```lm2
  image.gpu\sdl\glNormal3fVertex3fvSUN(input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13162) · [LMX adapter: image.lm2:47333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47333) · [gl.xml:19738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9ff74c8dc6dcdbe).

  <a id="reading-method-capi_c9ff74c8dc6dcdbe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L5768)

  **Форма вызова [`glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L5768):**

  ```lm2
  image.gpu\sdl\glProvokingVertex(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1773) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5727) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_736b37e5097d07ac).

  <a id="reading-method-capi_736b37e5097d07ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L5773)

  **Форма вызова [`glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L5773):**

  ```lm2
  image.gpu\sdl\glProvokingVertexEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8307) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5727) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c504707a6d72753a).

  <a id="reading-method-capi_c504707a6d72753a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35242)

  **Форма вызова [`glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35242):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor3fVertex3fSUN(input_rc input_r input_g input_b input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13183) · [LMX adapter: image.lm2:35230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35230) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc3cf8186bfdcd73).

  <a id="reading-method-capi_fc3cf8186bfdcd73"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45785)

  **Форма вызова [`glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45785):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor3fVertex3fvSUN(input_rc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13184) · [LMX adapter: image.lm2:45777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45777) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b900ad2f5b808287).

  <a id="reading-method-capi_b900ad2f5b808287"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35286)

  **Форма вызова [`glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35286):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fSUN(input_rc input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13187) · [LMX adapter: image.lm2:35270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35270) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfeee3a1962ee87e).

  <a id="reading-method-capi_bfeee3a1962ee87e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45838)

  **Форма вызова [`glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45838):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fvSUN(input_rc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13188) · [LMX adapter: image.lm2:45829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45829) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c3c6028eb58308d).

  <a id="reading-method-capi_6c3c6028eb58308d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L40138)

  **Форма вызова [`glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L40138):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4ubVertex3fSUN(input_rc input_r input_g input_b input_a input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13181) · [LMX adapter: image.lm2:40124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40124) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b7111bc26a07bd4).

  <a id="reading-method-capi_6b7111bc26a07bd4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45865)

  **Форма вызова [`glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45865):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiColor4ubVertex3fvSUN(input_rc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13182) · [LMX adapter: image.lm2:45856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45856) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4525aff478449b37).

  <a id="reading-method-capi_4525aff478449b37"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35226)

  **Форма вызова [`glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35226):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiNormal3fVertex3fSUN(input_rc input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13185) · [LMX adapter: image.lm2:35214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35214) · [gl.xml:22676](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb3789c39555ece9).

  <a id="reading-method-capi_cb3789c39555ece9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45797)

  **Форма вызова [`glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45797):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiNormal3fVertex3fvSUN(input_rc input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13186) · [LMX adapter: image.lm2:45789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45789) · [gl.xml:22686](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22686)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c93efc599aed336c).

  <a id="reading-method-capi_c93efc599aed336c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35111)

  **Форма вызова [`glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35111):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiVertex3fSUN(input_rc input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13179) · [LMX adapter: image.lm2:35102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35102) · [gl.xml:22754](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c40dfe387f115ea1).

  <a id="reading-method-capi_c40dfe387f115ea1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45772)

  **Форма вызова [`glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45772):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiVertex3fvSUN(input_rc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13180) · [LMX adapter: image.lm2:45765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45765) · [gl.xml:22761](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7da00dccb0b96fa7).

  <a id="reading-method-capi_7da00dccb0b96fa7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L4972)

  **Форма вызова [`glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L4972):**

  ```lm2
  image.gpu\sdl\glVertex2bOES(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5394) · [LMX adapter: image.lm2:4966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4966)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea58ae82cb352ca).

  <a id="reading-method-capi_1ea58ae82cb352ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46810)

  **Форма вызова [`glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46810):**

  ```lm2
  image.gpu\sdl\glVertex2bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5395) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784) · [gl.xml:26825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26825)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdc44ed6b504b285).

  <a id="reading-method-capi_cdc44ed6b504b285"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L5359)

  **Форма вызова [`glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L5359):**

  ```lm2
  image.gpu\sdl\glVertex2d(input_x input_y)
  ```

  Источник: [SDL_opengl.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-973) · [LMX adapter: image.lm2:5345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5345) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86eee33f29c9ab74).

  <a id="reading-method-capi_86eee33f29c9ab74"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L47105)

  **Форма вызова [`glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L47105):**

  ```lm2
  image.gpu\sdl\glVertex2dv(input_v)
  ```

  Источник: [SDL_opengl.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-988) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17570399836d4525).

  <a id="reading-method-capi_17570399836d4525"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L7377)

  **Форма вызова [`glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L7377):**

  ```lm2
  image.gpu\sdl\glVertex2f(input_x input_y)
  ```

  Источник: [SDL_opengl.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-974) · [LMX adapter: image.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7363) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d779d0c41bfed72f).

  <a id="reading-method-capi_d779d0c41bfed72f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L47558)

  **Форма вызова [`glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L47558):**

  ```lm2
  image.gpu\sdl\glVertex2fv(input_v)
  ```

  Источник: [SDL_opengl.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-989) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50006defa337b7d6).

  <a id="reading-method-capi_50006defa337b7d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L7585)

  **Форма вызова [`glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L7585):**

  ```lm2
  image.gpu\sdl\glVertex2hNV(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10585) · [LMX adapter: image.lm2:7579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e956dfb262302351).

  <a id="reading-method-capi_e956dfb262302351"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47638)

  **Форма вызова [`glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47638):**

  ```lm2
  image.gpu\sdl\glVertex2hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10586) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2780e4509ef81b7).

  <a id="reading-method-capi_c2780e4509ef81b7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L8030)

  **Форма вызова [`glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L8030):**

  ```lm2
  image.gpu\sdl\glVertex2i(input_x input_y)
  ```

  Источник: [SDL_opengl.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-975) · [LMX adapter: image.lm2:8016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8016) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a14aeeb9f79d1e66).

  <a id="reading-method-capi_a14aeeb9f79d1e66"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L47813)

  **Форма вызова [`glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L47813):**

  ```lm2
  image.gpu\sdl\glVertex2iv(input_v)
  ```

  Источник: [SDL_opengl.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-990) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38d636274f5094c9).

  <a id="reading-method-capi_38d636274f5094c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L8330)

  **Форма вызова [`glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L8330):**

  ```lm2
  image.gpu\sdl\glVertex2s(input_x input_y)
  ```

  Источник: [SDL_opengl.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-976) · [LMX adapter: image.lm2:8316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8316) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b4bbcee0de94207).

  <a id="reading-method-capi_1b4bbcee0de94207"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L47981)

  **Форма вызова [`glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L47981):**

  ```lm2
  image.gpu\sdl\glVertex2sv(input_v)
  ```

  Источник: [SDL_opengl.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-991) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b7ecfcd769239d6).

  <a id="reading-method-capi_2b7ecfcd769239d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L6635)

  **Форма вызова [`glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L6635):**

  ```lm2
  image.gpu\sdl\glVertex2xOES(input_x)
  ```

  <a id="worked-capi_8621fba28d09bb72"></a>
  **Пример на LMX · `glVertex2xOES`**

  Посчитаем вызовы `glVertex2xOES` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertex2xOES(x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5622) · [LMX adapter: image.lm2:6630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6630)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8621fba28d09bb72).

  <a id="reading-method-capi_8621fba28d09bb72"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47205)

  **Форма вызова [`glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47205):**

  ```lm2
  image.gpu\sdl\glVertex2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5623) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145) · [gl.xml:26888](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26888)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a8fbf9d4a432792).

  <a id="reading-method-capi_1a8fbf9d4a432792"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L4983)

  **Форма вызова [`glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L4983):**

  ```lm2
  image.gpu\sdl\glVertex3bOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5396) · [LMX adapter: image.lm2:4976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c2328c9c967c483).

  <a id="reading-method-capi_9c2328c9c967c483"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46816)

  **Форма вызова [`glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46816):**

  ```lm2
  image.gpu\sdl\glVertex3bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5397) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784) · [gl.xml:26898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_686c9c41dd616a83).

  <a id="reading-method-capi_686c9c41dd616a83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L5419)

  **Форма вызова [`glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L5419):**

  ```lm2
  image.gpu\sdl\glVertex3d(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-978) · [LMX adapter: image.lm2:5388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5388) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8023d23b9689d67).

  <a id="reading-method-capi_e8023d23b9689d67"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L47111)

  **Форма вызова [`glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L47111):**

  ```lm2
  image.gpu\sdl\glVertex3dv(input_v)
  ```

  Источник: [SDL_opengl.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-993) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c527b2539feb3891).

  <a id="reading-method-capi_c527b2539feb3891"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L7437)

  **Форма вызова [`glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L7437):**

  ```lm2
  image.gpu\sdl\glVertex3f(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-979) · [LMX adapter: image.lm2:7406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7406) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a7b2f6a1ca5740a).

  <a id="reading-method-capi_0a7b2f6a1ca5740a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L47564)

  **Форма вызова [`glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L47564):**

  ```lm2
  image.gpu\sdl\glVertex3fv(input_v)
  ```

  Источник: [SDL_opengl.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-994) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90dbd1affde6f853).

  <a id="reading-method-capi_90dbd1affde6f853"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L7596)

  **Форма вызова [`glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L7596):**

  ```lm2
  image.gpu\sdl\glVertex3hNV(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10587) · [LMX adapter: image.lm2:7589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6517e786b7304864).

  <a id="reading-method-capi_6517e786b7304864"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47643)

  **Форма вызова [`glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47643):**

  ```lm2
  image.gpu\sdl\glVertex3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10588) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ff770ec9051240).

  <a id="reading-method-capi_04ff770ec9051240"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L8076)

  **Форма вызова [`glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L8076):**

  ```lm2
  image.gpu\sdl\glVertex3i(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-980) · [LMX adapter: image.lm2:8059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8059) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e6afe6aaf885d91).

  <a id="reading-method-capi_6e6afe6aaf885d91"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L47819)

  **Форма вызова [`glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L47819):**

  ```lm2
  image.gpu\sdl\glVertex3iv(input_v)
  ```

  Источник: [SDL_opengl.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-995) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_575523ba2ee8eb8c).

  <a id="reading-method-capi_575523ba2ee8eb8c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L8376)

  **Форма вызова [`glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L8376):**

  ```lm2
  image.gpu\sdl\glVertex3s(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-981) · [LMX adapter: image.lm2:8359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8359) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c48454505699824).

  <a id="reading-method-capi_0c48454505699824"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L47987)

  **Форма вызова [`glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L47987):**

  ```lm2
  image.gpu\sdl\glVertex3sv(input_v)
  ```

  Источник: [SDL_opengl.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-996) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f587a7c3fd20854d).

  <a id="reading-method-capi_f587a7c3fd20854d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L6661)

  **Форма вызова [`glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L6661):**

  ```lm2
  image.gpu\sdl\glVertex3xOES(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5624) · [LMX adapter: image.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9db4c6ef481af5c5).

  <a id="reading-method-capi_9db4c6ef481af5c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47211)

  **Форма вызова [`glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47211):**

  ```lm2
  image.gpu\sdl\glVertex3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5625) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145) · [gl.xml:26967](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26967)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_765f992981e53ddc).

  <a id="reading-method-capi_765f992981e53ddc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L4995)

  **Форма вызова [`glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L4995):**

  ```lm2
  image.gpu\sdl\glVertex4bOES(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5398) · [LMX adapter: image.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_460b2218c3e824e4).

  <a id="reading-method-capi_460b2218c3e824e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46822)

  **Форма вызова [`glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46822):**

  ```lm2
  image.gpu\sdl\glVertex4bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5399) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784) · [gl.xml:26978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18ada81599f7df24).

  <a id="reading-method-capi_18ada81599f7df24"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L5455)

  **Форма вызова [`glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L5455):**

  ```lm2
  image.gpu\sdl\glVertex4d(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-983) · [LMX adapter: image.lm2:5435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5435) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_354d7b773bdec625).

  <a id="reading-method-capi_354d7b773bdec625"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L47117)

  **Форма вызова [`glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L47117):**

  ```lm2
  image.gpu\sdl\glVertex4dv(input_v)
  ```

  Источник: [SDL_opengl.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-998) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bd97d294e68e940).

  <a id="reading-method-capi_6bd97d294e68e940"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L7473)

  **Форма вызова [`glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L7473):**

  ```lm2
  image.gpu\sdl\glVertex4f(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-984) · [LMX adapter: image.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7453) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d148d56a7dd87859).

  <a id="reading-method-capi_d148d56a7dd87859"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L47570)

  **Форма вызова [`glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L47570):**

  ```lm2
  image.gpu\sdl\glVertex4fv(input_v)
  ```

  Источник: [SDL_opengl.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-999) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1b1677e1abede90).

  <a id="reading-method-capi_d1b1677e1abede90"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L7608)

  **Форма вызова [`glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L7608):**

  ```lm2
  image.gpu\sdl\glVertex4hNV(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10589) · [LMX adapter: image.lm2:7600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de65cd3219ce1a3c).

  <a id="reading-method-capi_de65cd3219ce1a3c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47648)

  **Форма вызова [`glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47648):**

  ```lm2
  image.gpu\sdl\glVertex4hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10590) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c91aa1d4d0bfdec).

  <a id="reading-method-capi_5c91aa1d4d0bfdec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L8112)

  **Форма вызова [`glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L8112):**

  ```lm2
  image.gpu\sdl\glVertex4i(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-985) · [LMX adapter: image.lm2:8092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8092) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3fad7b4f4e49712).

  <a id="reading-method-capi_b3fad7b4f4e49712"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L47825)

  **Форма вызова [`glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L47825):**

  ```lm2
  image.gpu\sdl\glVertex4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1000) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46ad88673a0b9a21).

  <a id="reading-method-capi_46ad88673a0b9a21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L8412)

  **Форма вызова [`glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L8412):**

  ```lm2
  image.gpu\sdl\glVertex4s(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-986) · [LMX adapter: image.lm2:8392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8392) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84b03d064834acf3).

  <a id="reading-method-capi_84b03d064834acf3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L47993)

  **Форма вызова [`glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L47993):**

  ```lm2
  image.gpu\sdl\glVertex4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1001) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e2254eba757fbd0).

  <a id="reading-method-capi_4e2254eba757fbd0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L6693)

  **Форма вызова [`glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L6693):**

  ```lm2
  image.gpu\sdl\glVertex4xOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5626) · [LMX adapter: image.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6665)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de10bff65ea26cc1).

  <a id="reading-method-capi_de10bff65ea26cc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47217)

  **Форма вызова [`glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47217):**

  ```lm2
  image.gpu\sdl\glVertex4xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5627) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145) · [gl.xml:27053](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27053)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9affc282caf0530).

  <a id="reading-method-capi_c9affc282caf0530"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-directions"></a>
### Нормали и бинормали

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Компоненты нормали/бинормали либо массив из трёх компонентов. |
| `stream`, `type` | Номер вершинного потока и представление компонентов. |

- [`image.gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4844)

  **Форма вызова [`glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4844):**

  ```lm2
  image.gpu\sdl\glBinormal3bEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7012) · [LMX adapter: image.lm2:4837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfb5a4dcaef1e103).

  <a id="reading-method-capi_bfb5a4dcaef1e103"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46831)

  **Форма вызова [`glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46831):**

  ```lm2
  image.gpu\sdl\glBinormal3bvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7013) · [LMX adapter: image.lm2:46826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46826)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_050570eb1e1e0652).

  <a id="reading-method-capi_050570eb1e1e0652"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5096)

  **Форма вызова [`glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L5096):**

  ```lm2
  image.gpu\sdl\glBinormal3dEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7014) · [LMX adapter: image.lm2:5089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5089) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cb2ea0d2d0564a7).

  <a id="reading-method-capi_0cb2ea0d2d0564a7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46979)

  **Форма вызова [`glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L46979):**

  ```lm2
  image.gpu\sdl\glBinormal3dvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7015) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9585e37e08a7e254).

  <a id="reading-method-capi_9585e37e08a7e254"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6729)

  **Форма вызова [`glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6729):**

  ```lm2
  image.gpu\sdl\glBinormal3fEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7016) · [LMX adapter: image.lm2:6722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6722) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d142182b9db01f7c).

  <a id="reading-method-capi_d142182b9db01f7c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47432)

  **Форма вызова [`glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L47432):**

  ```lm2
  image.gpu\sdl\glBinormal3fvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7017) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79fb38593a1a23d8).

  <a id="reading-method-capi_79fb38593a1a23d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7678)

  **Форма вызова [`glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7678):**

  ```lm2
  image.gpu\sdl\glBinormal3iEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7018) · [LMX adapter: image.lm2:7671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7671)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8232872c0504ec4e).

  <a id="reading-method-capi_8232872c0504ec4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47687)

  **Форма вызова [`glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L47687):**

  ```lm2
  image.gpu\sdl\glBinormal3ivEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7019) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ea4a3e518f033ea).

  <a id="reading-method-capi_7ea4a3e518f033ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8140)

  **Форма вызова [`glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L8140):**

  ```lm2
  image.gpu\sdl\glBinormal3sEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7020) · [LMX adapter: image.lm2:8133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_000fd408fafc5464).

  <a id="reading-method-capi_000fd408fafc5464"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47855)

  **Форма вызова [`glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L47855):**

  ```lm2
  image.gpu\sdl\glBinormal3svEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7021) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fc20f993138be84).

  <a id="reading-method-capi_1fc20f993138be84"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L4867)

  **Форма вызова [`glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L4867):**

  ```lm2
  image.gpu\sdl\glNormal3b(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1004) · [LMX adapter: image.lm2:4857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4857) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a719012aa2d85eec).

  <a id="reading-method-capi_a719012aa2d85eec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L46868)

  **Форма вызова [`glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L46868):**

  ```lm2
  image.gpu\sdl\glNormal3bv(input_v)
  ```

  <a id="worked-capi_96a767b6a14e4d42"></a>
  **Пример на LMX · `glNormal3bv`**

  Посчитаем вызовы `glNormal3bv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glNormal3bv(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1010) · [LMX adapter: image.lm2:46850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46850) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96a767b6a14e4d42).

  <a id="reading-method-capi_96a767b6a14e4d42"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L5180)

  **Форма вызова [`glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L5180):**

  ```lm2
  image.gpu\sdl\glNormal3d(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1005) · [LMX adapter: image.lm2:5170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5170) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_524e981e4912cc96).

  <a id="reading-method-capi_524e981e4912cc96"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L47057)

  **Форма вызова [`glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L47057):**

  ```lm2
  image.gpu\sdl\glNormal3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1011) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c925ec49b34bfec2).

  <a id="reading-method-capi_c925ec49b34bfec2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6952)

  **Форма вызова [`glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6952):**

  ```lm2
  image.gpu\sdl\glNormal3f(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1006) · [LMX adapter: image.lm2:6942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6942) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c7ec99452e26bc1).

  <a id="reading-method-capi_3c7ec99452e26bc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L47510)

  **Форма вызова [`glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L47510):**

  ```lm2
  image.gpu\sdl\glNormal3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1012) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3fc28f037e078ba).

  <a id="reading-method-capi_b3fc28f037e078ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L7494)

  **Форма вызова [`glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L7494):**

  ```lm2
  image.gpu\sdl\glNormal3hNV(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10591) · [LMX adapter: image.lm2:7487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a677d489720076).

  <a id="reading-method-capi_28a677d489720076"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47608)

  **Форма вызова [`glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47608):**

  ```lm2
  image.gpu\sdl\glNormal3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10592) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_022b4a038fa01691).

  <a id="reading-method-capi_022b4a038fa01691"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7856)

  **Форма вызова [`glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7856):**

  ```lm2
  image.gpu\sdl\glNormal3i(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1007) · [LMX adapter: image.lm2:7846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7846) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_177ba768242f5baa).

  <a id="reading-method-capi_177ba768242f5baa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L47765)

  **Форма вызова [`glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L47765):**

  ```lm2
  image.gpu\sdl\glNormal3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1013) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5de6e68fc8e1f2bc).

  <a id="reading-method-capi_5de6e68fc8e1f2bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L8173)

  **Форма вызова [`glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L8173):**

  ```lm2
  image.gpu\sdl\glNormal3s(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1008) · [LMX adapter: image.lm2:8163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8163) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14cedbbd7bd731c1).

  <a id="reading-method-capi_14cedbbd7bd731c1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L47933)

  **Форма вызова [`glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L47933):**

  ```lm2
  image.gpu\sdl\glNormal3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1014) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19ecdb7f2b32d2e5).

  <a id="reading-method-capi_19ecdb7f2b32d2e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L6467)

  **Форма вызова [`glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L6467):**

  ```lm2
  image.gpu\sdl\glNormal3xOES(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5548) · [LMX adapter: image.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77ad4339452bb23).

  <a id="reading-method-capi_c77ad4339452bb23"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47161)

  **Форма вызова [`glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47161):**

  ```lm2
  image.gpu\sdl\glNormal3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5597) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145) · [gl.xml:19796](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19796)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad7a4df8ec23368).

  <a id="reading-method-capi_6ad7a4df8ec23368"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L22574)

  **Форма вызова [`glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L22574):**

  ```lm2
  image.gpu\sdl\glNormalP3ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1918) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22567) · [gl.xml:19805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_064ddce4212ed897).

  <a id="reading-method-capi_064ddce4212ed897"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25946)

  **Форма вызова [`glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25946):**

  ```lm2
  image.gpu\sdl\glNormalP3uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1919) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25939) · [gl.xml:19810](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_314dd3e8d700a6ed).

  <a id="reading-method-capi_314dd3e8d700a6ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12349)

  **Форма вызова [`glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12349):**

  ```lm2
  image.gpu\sdl\glNormalStream3bATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6751) · [LMX adapter: image.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12340) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1de302b658ad537e).

  <a id="reading-method-capi_1de302b658ad537e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L24882)

  **Форма вызова [`glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L24882):**

  ```lm2
  image.gpu\sdl\glNormalStream3bvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6752) · [LMX adapter: image.lm2:24875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24875) · [gl.xml:19847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19847)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d697390d08db013d).

  <a id="reading-method-capi_d697390d08db013d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12524)

  **Форма вызова [`glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12524):**

  ```lm2
  image.gpu\sdl\glNormalStream3dATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6759) · [LMX adapter: image.lm2:12515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12515) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab3821812e871146).

  <a id="reading-method-capi_ab3821812e871146"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24977)

  **Форма вызова [`glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24977):**

  ```lm2
  image.gpu\sdl\glNormalStream3dvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6760) · [LMX adapter: image.lm2:24970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24970) · [gl.xml:19859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_663e8a8790ab528d).

  <a id="reading-method-capi_663e8a8790ab528d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17830)

  **Форма вызова [`glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17830):**

  ```lm2
  image.gpu\sdl\glNormalStream3fATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6757) · [LMX adapter: image.lm2:17821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17821) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81250e48ab042c21).

  <a id="reading-method-capi_81250e48ab042c21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25345)

  **Форма вызова [`glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25345):**

  ```lm2
  image.gpu\sdl\glNormalStream3fvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6758) · [LMX adapter: image.lm2:25338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25338) · [gl.xml:19871](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0284ef9d9e692e7b).

  <a id="reading-method-capi_0284ef9d9e692e7b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18971)

  **Форма вызова [`glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18971):**

  ```lm2
  image.gpu\sdl\glNormalStream3iATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6755) · [LMX adapter: image.lm2:18962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18962) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f14c4b1b20f72aae).

  <a id="reading-method-capi_f14c4b1b20f72aae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25564)

  **Форма вызова [`glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25564):**

  ```lm2
  image.gpu\sdl\glNormalStream3ivATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6756) · [LMX adapter: image.lm2:25557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25557) · [gl.xml:19883](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c9d5bc5954c5cf3).

  <a id="reading-method-capi_6c9d5bc5954c5cf3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20580)

  **Форма вызова [`glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20580):**

  ```lm2
  image.gpu\sdl\glNormalStream3sATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6753) · [LMX adapter: image.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20571) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dbbe327538d5a5f).

  <a id="reading-method-capi_1dbbe327538d5a5f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25720)

  **Форма вызова [`glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25720):**

  ```lm2
  image.gpu\sdl\glNormalStream3svATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6754) · [LMX adapter: image.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25713) · [gl.xml:19895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2715053ffa13a2d).

  <a id="reading-method-capi_b2715053ffa13a2d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-indices"></a>
### Индексы цвета

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Индекс цвета текущей вершины. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Выбираемые компоненты/сторона, функция сравнения индекса, маска и опорное значение. |

- [`image.gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12389)

  **Форма вызова [`glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12389):**

  ```lm2
  image.gpu\sdl\glIndexFuncEXT(input_func input_ref)
  ```

  Источник: [SDL_opengl_glext.h:8001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8001) · [LMX adapter: image.lm2:12382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12382) · [gl.xml:16678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e73f05391a5a46d8).

  <a id="reading-method-capi_e73f05391a5a46d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L9232)

  **Форма вызова [`glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L9232):**

  ```lm2
  image.gpu\sdl\glIndexMask(input_mask)
  ```

  Источник: [SDL_opengl.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-793) · [LMX adapter: image.lm2:9226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9226) · [glIndexMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fdfc921b88f3583).

  <a id="reading-method-capi_9fdfc921b88f3583"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5546)

  **Форма вызова [`glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5546):**

  ```lm2
  image.gpu\sdl\glIndexMaterialEXT(input_face input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8012) · [LMX adapter: image.lm2:5534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58142d4a37fefe0).

  <a id="reading-method-capi_d58142d4a37fefe0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L5106)

  **Форма вызова [`glIndexd`](../../docs/core_catalog/bindings/image.lm2#L5106):**

  ```lm2
  image.gpu\sdl\glIndexd(input_c)
  ```

  Источник: [SDL_opengl.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1017) · [LMX adapter: image.lm2:5100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5100) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f5b3fae20fd3b04).

  <a id="reading-method-capi_2f5b3fae20fd3b04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L46889)

  **Форма вызова [`glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L46889):**

  ```lm2
  image.gpu\sdl\glIndexdv(input_c)
  ```

  Источник: [SDL_opengl.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1023) · [LMX adapter: image.lm2:46883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46883) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3281bb22f0bb9d86).

  <a id="reading-method-capi_3281bb22f0bb9d86"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L6745)

  **Форма вызова [`glIndexf`](../../docs/core_catalog/bindings/image.lm2#L6745):**

  ```lm2
  image.gpu\sdl\glIndexf(input_c)
  ```

  Источник: [SDL_opengl.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1018) · [LMX adapter: image.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6733) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b850335654305d22).

  <a id="reading-method-capi_b850335654305d22"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L47262)

  **Форма вызова [`glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L47262):**

  ```lm2
  image.gpu\sdl\glIndexfv(input_c)
  ```

  Источник: [SDL_opengl.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1024) · [LMX adapter: image.lm2:47256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47256) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ef03411a379211e).

  <a id="reading-method-capi_7ef03411a379211e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7687)

  **Форма вызова [`glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7687):**

  ```lm2
  image.gpu\sdl\glIndexi(input_c)
  ```

  Источник: [SDL_opengl.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1019) · [LMX adapter: image.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7682) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecb1bbd873de2380).

  <a id="reading-method-capi_ecb1bbd873de2380"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L47668)

  **Форма вызова [`glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L47668):**

  ```lm2
  image.gpu\sdl\glIndexiv(input_c)
  ```

  Источник: [SDL_opengl.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1025) · [LMX adapter: image.lm2:47662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47662) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_733c3326f1446e65).

  <a id="reading-method-capi_733c3326f1446e65"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L8150)

  **Форма вызова [`glIndexs`](../../docs/core_catalog/bindings/image.lm2#L8150):**

  ```lm2
  image.gpu\sdl\glIndexs(input_c)
  ```

  Источник: [SDL_opengl.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1020) · [LMX adapter: image.lm2:8144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8144) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_985a3c7838c6c83e).

  <a id="reading-method-capi_985a3c7838c6c83e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L47836)

  **Форма вызова [`glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L47836):**

  ```lm2
  image.gpu\sdl\glIndexsv(input_c)
  ```

  Источник: [SDL_opengl.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1026) · [LMX adapter: image.lm2:47830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47830) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b140cd54b4f394ad).

  <a id="reading-method-capi_b140cd54b4f394ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L8494)

  1.1

  **Форма вызова [`glIndexub`](../../docs/core_catalog/bindings/image.lm2#L8494):**

  ```lm2
  image.gpu\sdl\glIndexub(input_c)
  ```

  <a id="worked-capi_83d6a596eb68b2f8"></a>
  **Пример на LMX · `glIndexub`**

  Посчитаем вызовы `glIndexub` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glIndexub(c)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1021) · [LMX adapter: image.lm2:8487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8487) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83d6a596eb68b2f8).

  <a id="reading-method-capi_83d6a596eb68b2f8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L48005)

  1.1

  **Форма вызова [`glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L48005):**

  ```lm2
  image.gpu\sdl\glIndexubv(input_c)
  ```

  Источник: [SDL_opengl.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1027) · [LMX adapter: image.lm2:47998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47998) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a41174ee4442cf97).

  <a id="reading-method-capi_a41174ee4442cf97"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L6403)

  **Форма вызова [`glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L6403):**

  ```lm2
  image.gpu\sdl\glIndexxOES(input_component)
  ```

  Источник: [SDL_opengl_glext.h:5582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5582) · [LMX adapter: image.lm2:6398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6398) · [gl.xml:16763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd0849eaeaffa038).

  <a id="reading-method-capi_bd0849eaeaffa038"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L47127)

  **Форма вызова [`glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L47127):**

  ```lm2
  image.gpu\sdl\glIndexxvOES(input_component)
  ```

  Источник: [SDL_opengl_glext.h:5583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5583) · [LMX adapter: image.lm2:47122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47122) · [gl.xml:16767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfc76f3a8cc45323).

  <a id="reading-method-capi_bfc76f3a8cc45323"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-primitive"></a>
### Границы и перезапуск примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Значение индекса, разделяющее примитивы при primitive restart. |
| `flag`, `code` | Признак границы ребра или битовый код подсказки cull. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Нижние и верхние границы объёма примитива в однородных координатах. |

- [`image.gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L4786)

  **Форма вызова [`glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L4786):**

  ```lm2
  image.gpu\sdl\glEdgeFlag(input_flag)
  ```

  <a id="worked-capi_80764261bf4716e8"></a>
  **Пример на LMX · `glEdgeFlag`**

  Посчитаем вызовы `glEdgeFlag` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glEdgeFlag(flag)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-821) · [LMX adapter: image.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4774) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80764261bf4716e8).

  <a id="reading-method-capi_80764261bf4716e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L46779)

  **Форма вызова [`glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L46779):**

  ```lm2
  image.gpu\sdl\glEdgeFlagv(input_flag)
  ```

  Источник: [SDL_opengl.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-823) · [LMX adapter: image.lm2:46773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46773) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b78c99b8ce8315e).

  <a id="reading-method-capi_4b78c99b8ce8315e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6884)

  **Форма вызова [`glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6884):**

  ```lm2
  image.gpu\sdl\glPrimitiveBoundingBoxARB(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Источник: [SDL_opengl_glext.h:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3193) · [LMX adapter: image.lm2:6864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6864) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2bf502a0631b4c5).

  <a id="reading-method-capi_c2bf502a0631b4c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6908)

  **Форма вызова [`glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6908):**

  ```lm2
  image.gpu\sdl\glPrimitiveBoundingBoxEXT(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1712) · [LMX adapter: image.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6888) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a30d5b6ff0ff17cf).

  <a id="reading-method-capi_a30d5b6ff0ff17cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6928)

  **Форма вызова [`glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6928):**

  ```lm2
  image.gpu\sdl\glPrimitiveBoundingBoxOES(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Источник: [SDL_opengles2_gl2ext.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-445) · [LMX adapter: image.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6888) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09d39216e729b4a8).

  <a id="reading-method-capi_09d39216e729b4a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L9062)

  **Форма вызова [`glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L9062):**

  ```lm2
  image.gpu\sdl\glPrimitiveRestartIndex(input_index)
  ```

  Источник: [SDL_opengl_glext.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1668) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9037) · [glPrimitiveRestartIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPrimitiveRestartIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e18656d09f23a5ee).

  <a id="reading-method-capi_e18656d09f23a5ee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L9067)

  **Форма вызова [`glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L9067):**

  ```lm2
  image.gpu\sdl\glPrimitiveRestartIndexNV(input_index)
  ```

  Источник: [SDL_opengl_glext.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11179) · [LMX adapter: image.lm2:9037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9037) · [gl.xml:20630](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20630)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52693cc02d8d8ac6).

  <a id="reading-method-capi_52693cc02d8d8ac6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L46131)

  **Форма вызова [`glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L46131):**

  ```lm2
  image.gpu\sdl\glPrimitiveRestartNV()
  ```

  Источник: [SDL_opengl_glext.h:11178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11178) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4baf1757b3242be8).

  <a id="reading-method-capi_4baf1757b3242be8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L8503)

  **Форма вызова [`glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L8503):**

  ```lm2
  image.gpu\sdl\glReplacementCodeubSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13104) · [LMX adapter: image.lm2:8498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8498) · [gl.xml:22614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eddd93aaefdce2f7).

  <a id="reading-method-capi_eddd93aaefdce2f7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L48014)

  **Форма вызова [`glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L48014):**

  ```lm2
  image.gpu\sdl\glReplacementCodeubvSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13107) · [LMX adapter: image.lm2:48009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48009) · [gl.xml:22618](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22618)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a30397f7483ad09c).

  <a id="reading-method-capi_a30397f7483ad09c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L48064)

  **Форма вызова [`glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L48064):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuivSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13105) · [LMX adapter: image.lm2:48059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48059) · [gl.xml:22766](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e20f950b7c79234b).

  <a id="reading-method-capi_e20f950b7c79234b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9917)

  **Форма вызова [`glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9917):**

  ```lm2
  image.gpu\sdl\glReplacementCodeusSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13103) · [LMX adapter: image.lm2:9912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9912) · [gl.xml:22770](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94260e836963ae35).

  <a id="reading-method-capi_94260e836963ae35"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L48104)

  **Форма вызова [`glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L48104):**

  ```lm2
  image.gpu\sdl\glReplacementCodeusvSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13106) · [LMX adapter: image.lm2:48099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48099) · [gl.xml:22774](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c97963a5d05325f).

  <a id="reading-method-capi_7c97963a5d05325f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-saved-state"></a>
### Сохранение и восстановление атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска групп состояния, сохраняемых в стеке. Pop восстанавливает последнюю запись без аргументов. |

- [`image.gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4714)

  **Форма вызова [`glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4714):**

  ```lm2
  image.gpu\sdl\glClientAttribDefaultEXT(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:7370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7370) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4709) · [gl.xml:8714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1fd76a95fbeeea0).

  <a id="reading-method-capi_c1fd76a95fbeeea0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L46224)

  **Форма вызова [`glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L46224):**

  ```lm2
  image.gpu\sdl\glPopAttrib()
  ```

  Источник: [SDL_opengl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-858) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95a74a9e6d4bbfd5).

  <a id="reading-method-capi_95a74a9e6d4bbfd5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L46230)

  1.1

  **Форма вызова [`glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L46230):**

  ```lm2
  image.gpu\sdl\glPopClientAttrib()
  ```

  Источник: [SDL_opengl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-863) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_823e3fc557dc5ac5).

  <a id="reading-method-capi_823e3fc557dc5ac5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L4754)

  **Форма вызова [`glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L4754):**

  ```lm2
  image.gpu\sdl\glPushAttrib(input_mask)
  ```

  Источник: [SDL_opengl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-856) · [LMX adapter: image.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4743) · [glPushAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6667c1d214ff446f).

  <a id="reading-method-capi_6667c1d214ff446f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L4760)

  1.1

  **Форма вызова [`glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L4760):**

  ```lm2
  image.gpu\sdl\glPushClientAttrib(input_mask)
  ```

  <a id="worked-capi_f030682d4ceed64e"></a>
  **Пример на LMX · `glPushClientAttrib`**

  Посчитаем вызовы `glPushClientAttrib` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPushClientAttrib(mask)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-861) · [LMX adapter: image.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4743) · [glPushClientAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushClientAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f030682d4ceed64e).

  <a id="reading-method-capi_f030682d4ceed64e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4729)

  **Форма вызова [`glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L4729):**

  ```lm2
  image.gpu\sdl\glPushClientAttribDefaultEXT(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7371) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4709) · [gl.xml:22094](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e7a535b425f489f).

  <a id="reading-method-capi_4e7a535b425f489f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-immediate"></a>
### Вершины с цветом и текстурными координатами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Положение вершины. |
| `u`, `v` | Текстурные координаты. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет отдельными компонентами либо упакованным RGBA. |

- [`image.gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L54394)

  **Форма вызова [`sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L54394):**

  ```lm2
  image.gpu\sokol\sgl_v2f(input_x input_y)
  ```

  <a id="worked-capi_ee0973f9dfade5ca"></a>
  **Пример на LMX · `sgl_v2f`**

  Посчитаем вызовы `sgl_v2f` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sokol\sgl_v2f(x y)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4160) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376)

  Источник: [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376) · [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ee0973f9dfade5ca).

  <a id="reading-method-capi_ee0973f9dfade5ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54902)

  **Форма вызова [`sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54902):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4216) · [LMX adapter: image.lm2:54895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54895)

  Источник: [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [LMX adapter: image.lm2:54895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54895) · [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [LMX adapter: image.lm2:54895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ee9cf01bcb40fc07).

  <a id="reading-method-capi_ee9cf01bcb40fc07"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54916)

  **Форма вызова [`sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54916):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4195) · [LMX adapter: image.lm2:54907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54907)

  Источник: [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [LMX adapter: image.lm2:54907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54907) · [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [LMX adapter: image.lm2:54907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54907)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7b3d96c9ab68e995).

  <a id="reading-method-capi_7b3d96c9ab68e995"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54406)

  **Форма вызова [`sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54406):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4188) · [LMX adapter: image.lm2:54398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54398)

  Источник: [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [LMX adapter: image.lm2:54398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54398) · [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [LMX adapter: image.lm2:54398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54398)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8d045a13c4692322).

  <a id="reading-method-capi_8d045a13c4692322"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54931)

  **Форма вызова [`sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54931):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4209) · [LMX adapter: image.lm2:54921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54921)

  Источник: [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [LMX adapter: image.lm2:54921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54921) · [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [LMX adapter: image.lm2:54921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54921)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ab8d458d16e9d1bc).

  <a id="reading-method-capi_ab8d458d16e9d1bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54419)

  **Форма вызова [`sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54419):**

  ```lm2
  image.gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4202) · [LMX adapter: image.lm2:54410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54410)

  Источник: [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [LMX adapter: image.lm2:54410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54410) · [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [LMX adapter: image.lm2:54410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54410)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_abea34de80cda221).

  <a id="reading-method-capi_abea34de80cda221"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54430)

  **Форма вызова [`sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54430):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4174) · [LMX adapter: image.lm2:54423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54423)

  Источник: [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [LMX adapter: image.lm2:54423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54423) · [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [LMX adapter: image.lm2:54423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54423)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b479e1e61293f51f).

  <a id="reading-method-capi_b479e1e61293f51f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54813)

  **Форма вызова [`sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54813):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4286) · [LMX adapter: image.lm2:54804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54804)

  Источник: [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [LMX adapter: image.lm2:54804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54804) · [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [LMX adapter: image.lm2:54804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54804)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_11d2ce12ede08557).

  <a id="reading-method-capi_11d2ce12ede08557"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54829)

  **Форма вызова [`sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54829):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4265) · [LMX adapter: image.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54818)

  Источник: [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [LMX adapter: image.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54818) · [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [LMX adapter: image.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54818)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2fbd110cbb945a0b).

  <a id="reading-method-capi_2fbd110cbb945a0b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54444)

  **Форма вызова [`sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54444):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4258) · [LMX adapter: image.lm2:54434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54434)

  Источник: [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [LMX adapter: image.lm2:54434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54434) · [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [LMX adapter: image.lm2:54434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54434)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_583e272cf9f70dba).

  <a id="reading-method-capi_583e272cf9f70dba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54846)

  **Форма вызова [`sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54846):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4279) · [LMX adapter: image.lm2:54834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54834)

  Источник: [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [LMX adapter: image.lm2:54834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54834) · [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [LMX adapter: image.lm2:54834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_78cb902f46d32a3c).

  <a id="reading-method-capi_78cb902f46d32a3c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54459)

  **Форма вызова [`sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54459):**

  ```lm2
  image.gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4272) · [LMX adapter: image.lm2:54448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54448)

  Источник: [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [LMX adapter: image.lm2:54448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54448) · [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [LMX adapter: image.lm2:54448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54448)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d331c9a0e1f74b92).

  <a id="reading-method-capi_d331c9a0e1f74b92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L54483)

  **Форма вызова [`sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L54483):**

  ```lm2
  image.gpu\sokol\sgl_v3f(input_x input_y input_z)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4167) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54463)

  Источник: [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54463) · [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [LMX adapter: image.lm2:54463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54463)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_df8294107bc0a349).

  <a id="reading-method-capi_df8294107bc0a349"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54859)

  **Форма вызова [`sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54859):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4251) · [LMX adapter: image.lm2:54851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54851)

  Источник: [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [LMX adapter: image.lm2:54851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54851) · [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [LMX adapter: image.lm2:54851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54851)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7c328b4e009137b6).

  <a id="reading-method-capi_7c328b4e009137b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54874)

  **Форма вызова [`sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54874):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4230) · [LMX adapter: image.lm2:54864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54864)

  Источник: [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [LMX adapter: image.lm2:54864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54864) · [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [LMX adapter: image.lm2:54864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54864)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9151ab5016ca9ec6).

  <a id="reading-method-capi_9151ab5016ca9ec6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54496)

  **Форма вызова [`sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54496):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4223) · [LMX adapter: image.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54487)

  Источник: [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [LMX adapter: image.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54487) · [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [LMX adapter: image.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54487)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e23b7a6f6bb414dc).

  <a id="reading-method-capi_e23b7a6f6bb414dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54890)

  **Форма вызова [`sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54890):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4244) · [LMX adapter: image.lm2:54879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54879)

  Источник: [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [LMX adapter: image.lm2:54879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54879) · [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [LMX adapter: image.lm2:54879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54879)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4502c67976148b31).

  <a id="reading-method-capi_4502c67976148b31"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54510)

  **Форма вызова [`sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54510):**

  ```lm2
  image.gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4237) · [LMX adapter: image.lm2:54500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54500)

  Источник: [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [LMX adapter: image.lm2:54500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54500) · [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [LMX adapter: image.lm2:54500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54500)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_83a049ad7a835517).

  <a id="reading-method-capi_83a049ad7a835517"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54522)

  **Форма вызова [`sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L54522):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4181) · [LMX adapter: image.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54514)

  Источник: [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [LMX adapter: image.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54514) · [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [LMX adapter: image.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54514)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_afb5342e99a5276d).

  <a id="reading-method-capi_afb5342e99a5276d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54719)

  **Форма вызова [`sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L54719):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4321) · [LMX adapter: image.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54709)

  Источник: [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [LMX adapter: image.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54709) · [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [LMX adapter: image.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54709)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a56160733d4fb787).

  <a id="reading-method-capi_a56160733d4fb787"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54736)

  **Форма вызова [`sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L54736):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4300) · [LMX adapter: image.lm2:54724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54724)

  Источник: [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [LMX adapter: image.lm2:54724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54724) · [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [LMX adapter: image.lm2:54724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54724)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a103bb96d11440e5).

  <a id="reading-method-capi_a103bb96d11440e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54537)

  **Форма вызова [`sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L54537):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4293) · [LMX adapter: image.lm2:54526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54526)

  Источник: [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [LMX adapter: image.lm2:54526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54526) · [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [LMX adapter: image.lm2:54526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54526)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_91a8ec0d9f572b51).

  <a id="reading-method-capi_91a8ec0d9f572b51"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54754)

  **Форма вызова [`sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L54754):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4314) · [LMX adapter: image.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54741)

  Источник: [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [LMX adapter: image.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54741) · [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [LMX adapter: image.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54741)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d101696a3288d0a9).

  <a id="reading-method-capi_d101696a3288d0a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54553)

  **Форма вызова [`sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L54553):**

  ```lm2
  image.gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4307) · [LMX adapter: image.lm2:54541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54541)

  Источник: [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [LMX adapter: image.lm2:54541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54541) · [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [LMX adapter: image.lm2:54541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54541)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d6c4bdebb1fcffcc).

  <a id="reading-method-capi_d6c4bdebb1fcffcc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
