# Вершины и атрибуты — 1

Вершины и атрибуты — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56224) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L46346)

  Рисует данные, используя связанное графическое состояние с index buffer и включенным созданием экземпляров.

  **Форма вызова [`SDL_DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L46346):**

  ```lm2
  image\gpu\sdl\DrawGPUIndexedPrimitives(input_render_pass input_num_indices input_num_instances input_first_index input_vertex_offset input_first_instance)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны вызывать эту function перед binding графического конвейера.

  Обратите внимание, что parameter `first_vertex` и `first_instance` несовместимы со встроенными переменными vertex/instance ID в shader (например, SV_VertexID); GPU API и языки shader не определяют эти встроенные переменные последовательно, поэтому, если ваш shader зависит от них, единственный способ сохранить согласованность и переносимость поведения — всегда передавать 0 для коррелирующего parameter в вызовах отрисовки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2323)

  Источник: [SDL_gpu.h:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3549) · [Адаптер LMX: image.lm2:46331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46331) · [SDL_gpu.h:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3572) · [Адаптер LMX: image.lm2:46331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fde9cdf337cd570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DrawGPUIndexedPrimitives](https://wiki.libsdl.org/SDL3/SDL_DrawGPUIndexedPrimitives) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L46484)

  Рисует данные, используя связанное графическое состояние с включенным index buffer и parameter рисования, заданными из buffer.

  **Форма вызова [`SDL_DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L46484):**

  ```lm2
  image\gpu\sdl\DrawGPUIndexedPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer должен состоять из плотно упакованных наборов parameter отрисовки, каждый из которых соответствует макету SDL_GPUIndexedIndirectDrawCommand. Вы не должны вызывать эту function перед binding графического конвейера.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2405)

  Источник: [SDL_gpu.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3629) · [Адаптер LMX: image.lm2:46473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46473) · [SDL_gpu.h:3645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3645) · [Адаптер LMX: image.lm2:46473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78503fda954f92f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DrawGPUIndexedPrimitivesIndirect](https://wiki.libsdl.org/SDL3/SDL_DrawGPUIndexedPrimitivesIndirect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L46364)

  Рисует данные, используя связанное графическое состояние.

  **Форма вызова [`SDL_DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L46364):**

  ```lm2
  image\gpu\sdl\DrawGPUPrimitives(input_render_pass input_num_vertices input_num_instances input_first_vertex input_first_instance)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны вызывать эту function перед binding графического конвейера.

  Обратите внимание, что parameter `first_vertex` и `first_instance` несовместимы со встроенными переменными vertex/instance ID в shader (например, SV_VertexID); GPU API и языки shader не определяют эти встроенные переменные последовательно, поэтому, если ваш shader зависит от них, единственный способ сохранить согласованность и переносимость поведения — всегда передавать 0 для коррелирующего parameter в вызовах отрисовки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2351)

  Источник: [SDL_gpu.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3580) · [Адаптер LMX: image.lm2:46351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46351) · [SDL_gpu.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3600) · [Адаптер LMX: image.lm2:46351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8c8d5186c1c9afb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DrawGPUPrimitives](https://wiki.libsdl.org/SDL3/SDL_DrawGPUPrimitives) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L46493)

  Рисует данные, используя связанное состояние графики и parameter рисования, заданные из buffer.

  **Форма вызова [`SDL_DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L46493):**

  ```lm2
  image\gpu\sdl\DrawGPUPrimitivesIndirect(input_render_pass input_buffer input_offset input_draw_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer должен состоять из плотно упакованных наборов parameter отрисовки, каждый из которых соответствует макету SDL_GPUIndirectDrawCommand. Вы не должны вызывать эту function перед binding графического конвейера.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2377)

  Источник: [SDL_gpu.h:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3607) · [Адаптер LMX: image.lm2:46473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46473) · [SDL_gpu.h:3623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3623) · [Адаптер LMX: image.lm2:46473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff7cf206f1c931ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DrawGPUPrimitivesIndirect](https://wiki.libsdl.org/SDL3/SDL_DrawGPUPrimitivesIndirect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7160)

  **Форма вызова [`glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L7160):**

  ```lm2
  image\gpu\sdl\glArrayElement(input_i)
  ```

  <a id="worked-capi_110b2948973701b4"></a>
  **Пример на LMX · `glArrayElement`**

  Посчитаем вызовы `glArrayElement` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glArrayElement(i)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1182) · [Адаптер LMX: image.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7155) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_110b2948973701b4).

  **По теме:** [DevDocs: glArrayElement](https://devdocs.io/opengl~2.1/glarrayelement.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7151)

  **Форма вызова [`glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L7151):**

  ```lm2
  image\gpu\sdl\glArrayElementEXT(input_i)
  ```

  Источник: [SDL_opengl_glext.h:9076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9076) · [Адаптер LMX: image.lm2:7146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7146) · [glArrayElement.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glArrayElement.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2461c3a73a33c842).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L22407)

  **Форма вызова [`glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L22407):**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertex(input_mode input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1769) · [Адаптер LMX: image.lm2:22394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22394) · [gl.xml:11351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35625d803b774ee1).

  **По теме:** [DevDocs: glDrawElementsBaseVertex](https://devdocs.io/opengl~4/gldrawelementsbasevertex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L22424)

  **Форма вызова [`glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L22424):**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1381) · [Адаптер LMX: image.lm2:22411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22411) · [gl.xml:11359](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89810e6eb1ef3e9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L22433)

  **Форма вызова [`glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L22433):**

  ```lm2
  image\gpu\sdl\glDrawElementsBaseVertexOES(input_mode input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-336) · [Адаптер LMX: image.lm2:22411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22411) · [gl.xml:11368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2d2e5bafc001790).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L22543)

  **Форма вызова [`glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L22543):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertex(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1771) · [Адаптер LMX: image.lm2:22528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22528) · [gl.xml:11428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b35fd316d05cf0e5).

  **По теме:** [DevDocs: glDrawElementsInstancedBaseVertex](https://devdocs.io/opengl~4/gldrawelementsinstancedbasevertex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L22594)

  **Форма вызова [`glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L22594):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstance(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Источник: [SDL_opengl_glext.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2450) · [Адаптер LMX: image.lm2:22577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22577) · [gl.xml:11437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0138ab2f5c58b4a1).

  **По теме:** [DevDocs: glDrawElementsInstancedBaseVertexBaseInstance](https://devdocs.io/opengl~4/gldrawelementsinstancedbasevertexbaseinstance.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L22615)

  **Форма вызова [`glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L22615):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexBaseInstanceEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex input_baseinstance)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1116) · [Адаптер LMX: image.lm2:22598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22598) · [gl.xml:11447](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2d10887552622c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L22562)

  **Форма вызова [`glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L22562):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexEXT(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1383) · [Адаптер LMX: image.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22547) · [gl.xml:11458](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bad275c916442db6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L22572)

  **Форма вызова [`glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L22572):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseVertexOES(input_mode input_count input_type input_indices input_instancecount input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22547) · [gl.xml:11468](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11468)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0f8c4385062c0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L24804)

  **Форма вызова [`glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L24804):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertex(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1770) · [Адаптер LMX: image.lm2:24787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24787) · [gl.xml:11556](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08001e031d9af623).

  **По теме:** [DevDocs: glDrawRangeElementsBaseVertex](https://devdocs.io/opengl~4/gldrawrangeelementsbasevertex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L24825)

  **Форма вызова [`glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L24825):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertexEXT(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1382) · [Адаптер LMX: image.lm2:24808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24808) · [gl.xml:11566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71299f92a5ce12c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L24836)

  **Форма вызова [`glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L24836):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsBaseVertexOES(input_mode input_start input_end input_count input_type input_indices input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-337) · [Адаптер LMX: image.lm2:24808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24808) · [gl.xml:11577](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11577)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b87d9d3a5e84ffb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L27231)

  **Форма вызова [`glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L27231):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsBaseVertex(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Источник: [SDL_opengl_glext.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1772) · [Адаптер LMX: image.lm2:27212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27212) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b39112b4386252fd).

  **По теме:** [DevDocs: glMultiDrawElementsBaseVertex](https://devdocs.io/opengl~4/glmultidrawelementsbasevertex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L27254)

  **Форма вызова [`glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L27254):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsBaseVertexEXT(input_mode input_count input_type input_indices input_drawcount input_basevertex)
  ```

  Источник: [SDL_opengles2_gl2ext.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-339) · [Адаптер LMX: image.lm2:27235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27235) · [glMultiDrawElementsBaseVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsBaseVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3528436ce0ef79c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L19845)

  **Форма вызова [`glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L19845):**

  ```lm2
  image\gpu\sdl\glArrayObjectATI(input_array input_size input_type input_stride input_buffer input_offset)
  ```

  Источник: [SDL_opengl_glext.h:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6640) · [Адаптер LMX: image.lm2:19830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19830) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c07404587a5e892b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L43955)

  **Форма вызова [`glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L43955):**

  ```lm2
  image\gpu\sdl\glBindAttribLocation(input_program input_index input_name)
  ```

  Источник: [SDL_opengl_glext.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1046) · [Адаптер LMX: image.lm2:43945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43945) · [glBindAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindAttribLocation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcfd31bab6a09f44).

  **По теме:** [DevDocs: glBindAttribLocation](https://devdocs.io/opengl~4/glbindattriblocation.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L27608)

  **Форма вызова [`glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L27608):**

  ```lm2
  image\gpu\sdl\glBindAttribLocationARB(input_programObj input_index input_name)
  ```

  Источник: [SDL_opengl_glext.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5175) · [Адаптер LMX: image.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27599) · [gl.xml:7519](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25091e71a1051936).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8289)

  **Форма вызова [`glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8289):**

  ```lm2
  image\gpu\sdl\glBindVertexArray(input_array)
  ```

  Источник: [SDL_opengl_glext.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1582) · [Адаптер LMX: image.lm2:8284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8284) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbef5d04e4ddb355).

  **По теме:** [DevDocs: glBindVertexArray](https://devdocs.io/opengl~4/glbindvertexarray.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8294)

  **Форма вызова [`glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8294):**

  ```lm2
  image\gpu\sdl\glBindVertexArrayAPPLE(input_array)
  ```

  Источник: [SDL_opengl_glext.h:6262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6262) · [Адаптер LMX: image.lm2:8284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8284) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29af377fb1b35a38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8312)

  **Форма вызова [`glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8312):**

  ```lm2
  image\gpu\sdl\glBindVertexArrayOES(input_array)
  ```

  Источник: [SDL_opengles2_gl2ext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-743) · [Адаптер LMX: image.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8307) · [glBindVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_125cd9d38aa8c0df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22946)

  **Форма вызова [`glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22946):**

  ```lm2
  image\gpu\sdl\glBinormalPointerEXT(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7023) · [Адаптер LMX: image.lm2:22937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22937) · [gl.xml:7912](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b81ebb3cd02d970).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L27911)

  **Форма вызова [`glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L27911):**

  ```lm2
  image\gpu\sdl\glColorPointer(input_size input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1169) · [Адаптер LMX: image.lm2:27896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27896) · [glColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a8a22b6bee52af0).

  **По теме:** [DevDocs: glColorPointer](https://devdocs.io/opengl~2.1/glcolorpointer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27817)

  **Форма вызова [`glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27817):**

  ```lm2
  image\gpu\sdl\glColorPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9077) · [Адаптер LMX: image.lm2:27804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27804) · [gl.xml:9222](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7e678a12b4a7a18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L27737)

  **Форма вызова [`glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L27737):**

  ```lm2
  image\gpu\sdl\glColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9520) · [Адаптер LMX: image.lm2:27724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27724) · [gl.xml:9230](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b56be6ef6bee7ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L27949)

  **Форма вызова [`glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L27949):**

  ```lm2
  image\gpu\sdl\glColorPointervINTEL(input_size input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9608) · [Адаптер LMX: image.lm2:27940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a35c6ae14cf5fb56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L30268)

  **Форма вызова [`glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L30268):**

  ```lm2
  image\gpu\sdl\glCreateVertexArrays(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3094) · [Адаптер LMX: image.lm2:30261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30261) · [glCreateVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a4391198e645b6d).

  **По теме:** [DevDocs: glCreateVertexArrays](https://devdocs.io/opengl~4/glcreatevertexarrays.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L30740)

  **Форма вызова [`glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L30740):**

  ```lm2
  image\gpu\sdl\glDeleteVertexArrays(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1583) · [Адаптер LMX: image.lm2:30732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30732) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13ed1e1d583b972d).

  **По теме:** [DevDocs: glDeleteVertexArrays](https://devdocs.io/opengl~4/gldeletevertexarrays.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30747)

  **Форма вызова [`glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30747):**

  ```lm2
  image\gpu\sdl\glDeleteVertexArraysAPPLE(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6263) · [Адаптер LMX: image.lm2:30732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30732) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53eb23cfc5bca71f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L30759)

  **Форма вызова [`glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L30759):**

  ```lm2
  image\gpu\sdl\glDeleteVertexArraysOES(input_n input_arrays)
  ```

  Источник: [SDL_opengles2_gl2ext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-744) · [Адаптер LMX: image.lm2:30751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30751) · [glDeleteVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63e011fca6d6e9d7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9542)

  **Форма вызова [`glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9542):**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayAttrib(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3095) · [Адаптер LMX: image.lm2:9534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9534) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ce9976d7237c9e2).

  **По теме:** [DevDocs: glDisableVertexArrayAttrib](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml#glDisableVertexArrayAttrib) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9548)

  **Форма вызова [`glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9548):**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7566) · [Адаптер LMX: image.lm2:9534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95e81c389bcca92b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L32193)

  **Форма вызова [`glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L32193):**

  ```lm2
  image\gpu\sdl\glDisableVertexArrayEXT(input_vaobj input_array)
  ```

  Источник: [SDL_opengl_glext.h:7564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7564) · [Адаптер LMX: image.lm2:32186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32186) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e95c30fe3e11d46d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L32115)

  **Форма вызова [`glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L32115):**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribAPPLE(input_index input_pname)
  ```

  Источник: [SDL_opengl_glext.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6307) · [Адаптер LMX: image.lm2:32108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0c38f66761bbe6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8676)

  **Форма вызова [`glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8676):**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribArray(input_index)
  ```

  Источник: [SDL_opengl_glext.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1053) · [Адаптер LMX: image.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8671) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dd35c434f1fa84c).

  **По теме:** [DevDocs: glDisableVertexAttribArray](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml#glDisableVertexAttribArray) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8681)

  **Форма вызова [`glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8681):**

  ```lm2
  image\gpu\sdl\glDisableVertexAttribArrayARB(input_index)
  ```

  Источник: [SDL_opengl_glext.h:5154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5154) · [Адаптер LMX: image.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8671) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ea76d7067f7c643).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L7997)

  **Форма вызова [`glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L7997):**

  ```lm2
  image\gpu\sdl\glEdgeFlagFormatNV(input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11923) · [Адаптер LMX: image.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7992) · [gl.xml:11734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8a888f11fcd8b44).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L31225)

  **Форма вызова [`glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L31225):**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointer(input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1178) · [Адаптер LMX: image.lm2:31217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31217) · [glEdgeFlagPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlagPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_777972b82dbf4152).

  **По теме:** [DevDocs: glEdgeFlagPointer](https://devdocs.io/opengl~2.1/gledgeflagpointer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L30111)

  **Форма вызова [`glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L30111):**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointerEXT(input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9079) · [Адаптер LMX: image.lm2:30102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30102) · [gl.xml:11743](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_573cb3d3a8928ce4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L29798)

  **Форма вызова [`glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L29798):**

  ```lm2
  image\gpu\sdl\glEdgeFlagPointerListIBM(input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9522) · [Адаптер LMX: image.lm2:29789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29789) · [gl.xml:11749](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f48e822c93630c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L25763)

  **Форма вызова [`glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L25763):**

  ```lm2
  image\gpu\sdl\glElementPointerAPPLE(input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6134) · [Адаптер LMX: image.lm2:25756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25756) · [gl.xml:11760](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdd3cd17314e79a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L25769)

  **Форма вызова [`glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L25769):**

  ```lm2
  image\gpu\sdl\glElementPointerATI(input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6355) · [Адаптер LMX: image.lm2:25756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25756) · [gl.xml:11765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a05467813ffba44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9555)

  **Форма вызова [`glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L9555):**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayAttrib(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3096) · [Адаптер LMX: image.lm2:9534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9534) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_050f1e54ce3cf0f4).

  **По теме:** [DevDocs: glEnableVertexArrayAttrib](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml#glEnableVertexArrayAttrib) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9561)

  **Форма вызова [`glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L9561):**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayAttribEXT(input_vaobj input_index)
  ```

  Источник: [SDL_opengl_glext.h:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7565) · [Адаптер LMX: image.lm2:9534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1185ee4daa5c5b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L32199)

  **Форма вызова [`glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L32199):**

  ```lm2
  image\gpu\sdl\glEnableVertexArrayEXT(input_vaobj input_array)
  ```

  Источник: [SDL_opengl_glext.h:7563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7563) · [Адаптер LMX: image.lm2:32186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32186) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31201c25cf7faaa1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L32121)

  **Форма вызова [`glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L32121):**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribAPPLE(input_index input_pname)
  ```

  Источник: [SDL_opengl_glext.h:6306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6306) · [Адаптер LMX: image.lm2:32108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ec75af52a5d4d76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8686)

  **Форма вызова [`glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L8686):**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribArray(input_index)
  ```

  Источник: [SDL_opengl_glext.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1054) · [Адаптер LMX: image.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8671) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee23b6af9e8db999).

  **По теме:** [DevDocs: glEnableVertexAttribArray](https://devdocs.io/opengl~4/glenablevertexattribarray.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8691)

  **Форма вызова [`glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L8691):**

  ```lm2
  image\gpu\sdl\glEnableVertexAttribArrayARB(input_index)
  ```

  Источник: [SDL_opengl_glext.h:5153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5153) · [Адаптер LMX: image.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8671) · [glEnableVertexAttribArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnableVertexAttribArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c21f012626a1c6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L22953)

  **Форма вызова [`glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L22953):**

  ```lm2
  image\gpu\sdl\glFogCoordPointer(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-724) · [Адаптер LMX: image.lm2:22937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22937) · [gl.xml:12237](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12237)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee609001c281af6e).

  **По теме:** [DevDocs: glFogCoordPointer](https://devdocs.io/opengl~2.1/glfogcoordpointer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22960)

  **Форма вызова [`glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22960):**

  ```lm2
  image\gpu\sdl\glFogCoordPointerEXT(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7672) · [Адаптер LMX: image.lm2:22937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22937) · [gl.xml:12243](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fff52be508d1f2a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L21314)

  **Форма вызова [`glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L21314):**

  ```lm2
  image\gpu\sdl\glFogCoordPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9523) · [Адаптер LMX: image.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21303) · [gl.xml:12250](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2c9dd0875609a3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L30274)

  **Форма вызова [`glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L30274):**

  ```lm2
  image\gpu\sdl\glGenVertexArrays(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1584) · [Адаптер LMX: image.lm2:30261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30261) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1419fae2c065620d).

  **По теме:** [DevDocs: glGenVertexArrays](https://devdocs.io/opengl~4/glgenvertexarrays.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30280)

  **Форма вызова [`glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30280):**

  ```lm2
  image\gpu\sdl\glGenVertexArraysAPPLE(input_n input_arrays)
  ```

  Источник: [SDL_opengl_glext.h:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6264) · [Адаптер LMX: image.lm2:30261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30261) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_002644d7363bbb6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L30291)

  **Форма вызова [`glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L30291):**

  ```lm2
  image\gpu\sdl\glGenVertexArraysOES(input_n input_arrays)
  ```

  Источник: [SDL_opengles2_gl2ext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-745) · [Адаптер LMX: image.lm2:30284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30284) · [glGenVertexArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenVertexArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_baf24475d6dcbe29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L43342)

  **Форма вызова [`glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L43342):**

  ```lm2
  image\gpu\sdl\glGetActiveAttrib(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1055) · [Адаптер LMX: image.lm2:43323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43323) · [glGetActiveAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dad58de22e7b9329).

  **По теме:** [DevDocs: glGetActiveAttrib](https://devdocs.io/opengl~4/glgetactiveattrib.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L27583)

  **Форма вызова [`glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L27583):**

  ```lm2
  image\gpu\sdl\glGetActiveAttribARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5176) · [Адаптер LMX: image.lm2:27566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27566) · [gl.xml:13061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2977b3ceefab4833).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16933)

  **Форма вызова [`glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L16933):**

  ```lm2
  image\gpu\sdl\glGetArrayObjectfvATI(input_array input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6641) · [Адаптер LMX: image.lm2:16924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16924) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d201787d40e1412).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L17243)

  **Форма вызова [`glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L17243):**

  ```lm2
  image\gpu\sdl\glGetArrayObjectivATI(input_array input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6642) · [Адаптер LMX: image.lm2:17234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17234) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1aa3aed67a7820b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L44156)

  **Форма вызова [`glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L44156):**

  ```lm2
  image\gpu\sdl\glGetAttribLocation(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:44148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44148) · [glGetAttribLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttribLocation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc9505a344fdaf8).

  **По теме:** [DevDocs: glGetAttribLocation](https://devdocs.io/opengl~4/glgetattriblocation.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L27620)

  **Форма вызова [`glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L27620):**

  ```lm2
  image\gpu\sdl\glGetAttribLocationARB(input_programObj input_name)
  ```

  Источник: [SDL_opengl_glext.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5177) · [Адаптер LMX: image.lm2:27613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27613) · [gl.xml:13195](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bc35c794ac623d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L24057)

  **Форма вызова [`glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L24057):**

  ```lm2
  image\gpu\sdl\glGetMapAttribParameterfvNV(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10232) · [Адаптер LMX: image.lm2:24046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24046)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c07423964ced08a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L24111)

  **Форма вызова [`glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L24111):**

  ```lm2
  image\gpu\sdl\glGetMapAttribParameterivNV(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10231) · [Адаптер LMX: image.lm2:24100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d8e555ed431066b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25725)

  **Форма вызова [`glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L25725):**

  ```lm2
  image\gpu\sdl\glGetPointerIndexedvEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7433) · [Адаптер LMX: image.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25716) · [gl.xml:14794](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fa8966d63358d02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25712)

  **Форма вызова [`glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L25712):**

  ```lm2
  image\gpu\sdl\glGetPointeri_vEXT(input_pname input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7520) · [Адаптер LMX: image.lm2:25703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25703) · [gl.xml:14800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2ff920c09b1edcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L27402)

  **Форма вызова [`glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L27402):**

  ```lm2
  image\gpu\sdl\glGetPointerv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1180) · [Адаптер LMX: image.lm2:27394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27394) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8523f599721216d).

  **По теме:** [DevDocs: glGetPointerv](https://devdocs.io/opengl~4/glgetpointerv.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L27366)

  **Форма вызова [`glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L27366):**

  ```lm2
  image\gpu\sdl\glGetPointervEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9080) · [Адаптер LMX: image.lm2:27358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27358) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9958c8ccb88018c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L27378)

  **Форма вызова [`glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L27378):**

  ```lm2
  image\gpu\sdl\glGetPointervKHR(input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:27370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27370) · [glGetPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21d6680662cd71d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L42696)

  **Форма вызова [`glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L42696):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIndexed64iv(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3107) · [Адаптер LMX: image.lm2:42679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42679) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8911345573e76a3a).

  **По теме:** [DevDocs: glGetVertexArrayIndexed64iv](https://devdocs.io/opengl~4/glgetvertexarrayindexed.xhtml#glGetVertexArrayIndexed64iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L42636)

  **Форма вызова [`glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L42636):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIndexediv(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3106) · [Адаптер LMX: image.lm2:42619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42619) · [glGetVertexArrayIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48339301eb0df9f4).

  **По теме:** [DevDocs: glGetVertexArrayIndexediv](https://devdocs.io/opengl~4/glgetvertexarrayindexed.xhtml#glGetVertexArrayIndexediv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L42644)

  **Форма вызова [`glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L42644):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIntegeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7569) · [Адаптер LMX: image.lm2:42619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42619) · [gl.xml:15976](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fce4243e08abbe08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35823)

  **Форма вызова [`glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35823):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayIntegervEXT(input_vaobj input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7567) · [Адаптер LMX: image.lm2:35814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35814) · [gl.xml:15983](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73a84ef26145aace).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L42807)

  **Форма вызова [`glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L42807):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayPointeri_vEXT(input_vaobj input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7570) · [Адаптер LMX: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [gl.xml:15989](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4614055ec825664d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L36637)

  **Форма вызова [`glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L36637):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayPointervEXT(input_vaobj input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7568) · [Адаптер LMX: image.lm2:36628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36628) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91bf98eb40edadc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L35830)

  **Форма вызова [`glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L35830):**

  ```lm2
  image\gpu\sdl\glGetVertexArrayiv(input_vaobj input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3105) · [Адаптер LMX: image.lm2:35814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35814) · [glGetVertexArrayiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayiv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ae33da01d4fb767).

  **По теме:** [DevDocs: glGetVertexArrayiv](https://devdocs.io/opengl~4/glgetvertexarrayiv.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L35258)

  **Форма вызова [`glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L35258):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribArrayObjectfvATI(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6656) · [Адаптер LMX: image.lm2:35249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35249) · [gl.xml:16008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c09ce6a47a17f81e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L35535)

  **Форма вызова [`glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L35535):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribArrayObjectivATI(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6657) · [Адаптер LMX: image.lm2:35526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35526) · [gl.xml:16014](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16014)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039dd27251d8381d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L35546)

  **Форма вызова [`glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L35546):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIiv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1518) · [Адаптер LMX: image.lm2:35526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35526) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ee1856685332013).

  **По теме:** [DevDocs: glGetVertexAttribIiv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribIiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35557)

  **Форма вызова [`glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35557):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIivEXT(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7937) · [Адаптер LMX: image.lm2:35526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35526) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41567e3c3f339d14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L36022)

  **Форма вызова [`glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L36022):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIuiv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1519) · [Адаптер LMX: image.lm2:36009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36009) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc5a74e2a635de7c).

  **По теме:** [DevDocs: glGetVertexAttribIuiv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribIuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36033)

  **Форма вызова [`glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36033):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribIuivEXT(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7938) · [Адаптер LMX: image.lm2:36009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36009) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b80c5292c4dce101).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L35147)

  **Форма вызова [`glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L35147):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLdv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2307) · [Адаптер LMX: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35134) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd445e47705fa621).

  **По теме:** [DevDocs: glGetVertexAttribLdv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribLdv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L35158)

  **Форма вызова [`glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L35158):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLdvEXT(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9126) · [Адаптер LMX: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35134) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd9487fc1871a248).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L35929)

  **Форма вызова [`glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L35929):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLi64vNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11871) · [Адаптер LMX: image.lm2:35920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35920) · [gl.xml:16059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80314c64c328520b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L36178)

  **Форма вызова [`glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L36178):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLui64vARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3245) · [Адаптер LMX: image.lm2:36169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36169) · [gl.xml:16065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14c5c70dc5d32036).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36185)

  **Форма вызова [`glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36185):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribLui64vNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11872) · [Адаптер LMX: image.lm2:36169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36169) · [gl.xml:16071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8c335a9f14681ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L36608)

  **Форма вызова [`glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L36608):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointerv(input_index input_pname input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1070) · [Адаптер LMX: image.lm2:36598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36598) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09516eb85794688c).

  **По теме:** [DevDocs: glGetVertexAttribPointerv](https://devdocs.io/opengl~4/glgetvertexattribpointerv.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L36616)

  **Форма вызова [`glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L36616):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointervARB(input_index input_pname input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:5158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5158) · [Адаптер LMX: image.lm2:36598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36598) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_534acaedfc18e241).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L36624)

  **Форма вызова [`glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L36624):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribPointervNV(input_index input_pname input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:12095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12095) · [Адаптер LMX: image.lm2:36598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36598) · [glGetVertexAttribPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e5a76fb4d79073e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L35169)

  **Форма вызова [`glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L35169):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35134) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93f1fc430122f5b9).

  **По теме:** [DevDocs: glGetVertexAttribdv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribdv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L35180)

  **Форма вызова [`glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L35180):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdvARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5155) · [Адаптер LMX: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35134) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43068869f4319ce1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L35191)

  **Форма вызова [`glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L35191):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribdvNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12092) · [Адаптер LMX: image.lm2:35134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35134) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08d53c9b7204aebb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L35269)

  **Форма вызова [`glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L35269):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:35249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35249) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4140388dd0efa2b6).

  **По теме:** [DevDocs: glGetVertexAttribfv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L35280)

  **Форма вызова [`glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L35280):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfvARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5156) · [Адаптер LMX: image.lm2:35249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35249) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_597d063b5a494442).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L35291)

  **Форма вызова [`glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L35291):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribfvNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12093) · [Адаптер LMX: image.lm2:35249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35249) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9bdcaaca602acee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L35568)

  **Форма вызова [`glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L35568):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribiv(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1069) · [Адаптер LMX: image.lm2:35526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35526) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e74e509493301d03).

  **По теме:** [DevDocs: glGetVertexAttribiv](https://devdocs.io/opengl~4/glgetvertexattrib.xhtml#glGetVertexAttribiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L35579)

  **Форма вызова [`glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L35579):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribivARB(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5157) · [Адаптер LMX: image.lm2:35526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35526) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f438a8387ba31c75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L35590)

  **Форма вызова [`glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L35590):**

  ```lm2
  image\gpu\sdl\glGetVertexAttribivNV(input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12094) · [Адаптер LMX: image.lm2:35526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35526) · [glGetVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6084730d1d72e0f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21915)

  **Форма вызова [`glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21915):**

  ```lm2
  image\gpu\sdl\glIndexFormatNV(input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11921) · [Адаптер LMX: image.lm2:21902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21902) · [gl.xml:16673](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16673)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbf7e49f8fb21387).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L23275)

  **Форма вызова [`glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L23275):**

  ```lm2
  image\gpu\sdl\glIndexPointer(input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1172) · [Адаптер LMX: image.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23264) · [glIndexPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_147e797f58c93fd5).

  **По теме:** [DevDocs: glIndexPointer](https://devdocs.io/opengl~2.1/glindexpointer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22904)

  **Форма вызова [`glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22904):**

  ```lm2
  image\gpu\sdl\glIndexPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9081) · [Адаптер LMX: image.lm2:22893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22893) · [gl.xml:16699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a912b8a63db4a48a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L21322)

  **Форма вызова [`glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L21322):**

  ```lm2
  image\gpu\sdl\glIndexPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9524) · [Адаптер LMX: image.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21303) · [gl.xml:16706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16706)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03666a5efafeab0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L23260)

  **Форма вызова [`glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L23260):**

  ```lm2
  image\gpu\sdl\glInterleavedArrays(input_format input_stride input_pointer)
  ```

  Источник: [SDL_opengl.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1189) · [Адаптер LMX: image.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23249) · [glInterleavedArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glInterleavedArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd3b0b4e23121d6f).

  **По теме:** [DevDocs: glInterleavedArrays](https://devdocs.io/opengl~2.1/glinterleavedarrays.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8275)

  **Форма вызова [`glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L8275):**

  ```lm2
  image\gpu\sdl\glIsVertexArray(input_array)
  ```

  <a id="worked-capi_41c0ae96e38e6b12"></a>
  **Пример на LMX · `glIsVertexArray`**

  Соберём входные данные для `glIsVertexArray` в одном описании метода.

  ```lm2
  ReadGlIsVertexArray:
      image\gpu\sdl\GLuint: array
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsVertexArray(array)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1585) · [Адаптер LMX: image.lm2:8270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8270) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41c0ae96e38e6b12).

  **По теме:** [DevDocs: glIsVertexArray](https://devdocs.io/opengl~4/glisvertexarray.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8280)

  **Форма вызова [`glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8280):**

  ```lm2
  image\gpu\sdl\glIsVertexArrayAPPLE(input_array)
  ```

  Источник: [SDL_opengl_glext.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6265) · [Адаптер LMX: image.lm2:8270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8270) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edca50ed76da2138).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8303)

  **Форма вызова [`glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L8303):**

  ```lm2
  image\gpu\sdl\glIsVertexArrayOES(input_array)
  ```

  Источник: [SDL_opengles2_gl2ext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-746) · [Адаптер LMX: image.lm2:8298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8298) · [glIsVertexArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsVertexArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d73ce5ca47ac802).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L32104)

  **Форма вызова [`glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L32104):**

  ```lm2
  image\gpu\sdl\glIsVertexAttribEnabledAPPLE(input_index input_pname)
  ```

  Источник: [SDL_opengl_glext.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6308) · [Адаптер LMX: image.lm2:32097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32097)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6baf8795d20effc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L28570)

  **Форма вызова [`glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L28570):**

  ```lm2
  image\gpu\sdl\glLockArraysEXT(input_first input_count)
  ```

  Источник: [SDL_opengl_glext.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6906) · [Адаптер LMX: image.lm2:28563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28563) · [gl.xml:17405](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_992b99ae4bb9f57b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L27851)

  **Форма вызова [`glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L27851):**

  ```lm2
  image\gpu\sdl\glMatrixIndexPointerARB(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3984) · [Адаптер LMX: image.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27840) · [gl.xml:17788](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1337f3ecdd5ba7d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21921)

  **Форма вызова [`glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21921):**

  ```lm2
  image\gpu\sdl\glNormalFormatNV(input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11919) · [Адаптер LMX: image.lm2:21902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21902) · [gl.xml:19800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88811f0a3bf36f24).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L23285)

  **Форма вызова [`glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L23285):**

  ```lm2
  image\gpu\sdl\glNormalPointer(input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1166) · [Адаптер LMX: image.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23264) · [glNormalPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormalPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26762b4d988fddd6).

  **По теме:** [DevDocs: glNormalPointer](https://devdocs.io/opengl~2.1/glnormalpointer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22912)

  **Форма вызова [`glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22912):**

  ```lm2
  image\gpu\sdl\glNormalPointerEXT(input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9082) · [Адаптер LMX: image.lm2:22893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22893) · [gl.xml:19821](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19821)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81634215e578e724).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L21330)

  **Форма вызова [`glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L21330):**

  ```lm2
  image\gpu\sdl\glNormalPointerListIBM(input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9525) · [Адаптер LMX: image.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21303) · [gl.xml:19828](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64d81578e84bb09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L25933)

  **Форма вызова [`glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L25933):**

  ```lm2
  image\gpu\sdl\glNormalPointervINTEL(input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9607) · [Адаптер LMX: image.lm2:25926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25926) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_506137fac60ccb52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L22981)

  **Форма вызова [`glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L22981):**

  ```lm2
  image\gpu\sdl\glReplacementCodePointerSUN(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:13108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13108) · [Адаптер LMX: image.lm2:22972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22972) · [gl.xml:22608](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8794bdbc4f2e19bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8421)

  **Форма вызова [`glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L8421):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13102) · [Адаптер LMX: image.lm2:8416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8416) · [gl.xml:22692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ec91e0446a4087e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L27863)

  **Форма вызова [`glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L27863):**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointer(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-741) · [Адаптер LMX: image.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27840) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_314423dc95e8251f).

  **По теме:** [DevDocs: glSecondaryColorPointer](https://devdocs.io/opengl~2.1/glsecondarycolorpointer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27875)

  **Форма вызова [`glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27875):**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:8373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8373) · [Адаптер LMX: image.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27840) · [glSecondaryColorPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColorPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bee7a3a049af0028).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L27746)

  **Форма вызова [`glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L27746):**

  ```lm2
  image\gpu\sdl\glSecondaryColorPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9521) · [Адаптер LMX: image.lm2:27724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27724) · [gl.xml:23342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26e6b29104a375a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3958)

  **Форма вызова [`glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3958):**

  ```lm2
  image\gpu\sdl\glTangent3bEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7002) · [Адаптер LMX: image.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3949) · [gl.xml:23772](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23772)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd040758ebbe4613).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49028)

  **Форма вызова [`glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49028):**

  ```lm2
  image\gpu\sdl\glTangent3bvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7003) · [Адаптер LMX: image.lm2:49008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49008) · [gl.xml:23779](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23779)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43b5e09f4dac1238).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4370)

  **Форма вызова [`glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4370):**

  ```lm2
  image\gpu\sdl\glTangent3dEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7004) · [Адаптер LMX: image.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4361) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e73fae24ec17d913).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L49177)

  **Форма вызова [`glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L49177):**

  ```lm2
  image\gpu\sdl\glTangent3dvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7005) · [Адаптер LMX: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49157) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_898e9ed68a86bd81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6593)

  **Форма вызова [`glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6593):**

  ```lm2
  image\gpu\sdl\glTangent3fEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7006) · [Адаптер LMX: image.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6584) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bd04c99cb076b24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L49644)

  **Форма вызова [`glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L49644):**

  ```lm2
  image\gpu\sdl\glTangent3fvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7007) · [Адаптер LMX: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49624) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1abec843f5235aed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7441)

  **Форма вызова [`glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7441):**

  ```lm2
  image\gpu\sdl\glTangent3iEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7008) · [Адаптер LMX: image.lm2:7432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7432) · [gl.xml:23805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_091fe49baded62d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L49900)

  **Форма вызова [`glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L49900):**

  ```lm2
  image\gpu\sdl\glTangent3ivEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7009) · [Адаптер LMX: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49880) · [gl.xml:23812](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0ecaa80131ad0d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7805)

  **Форма вызова [`glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7805):**

  ```lm2
  image\gpu\sdl\glTangent3sEXT(input_tx input_ty input_tz)
  ```

  Источник: [SDL_opengl_glext.h:7010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7010) · [Адаптер LMX: image.lm2:7796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7796) · [gl.xml:23816](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23816)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86faefecb7628446).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L50069)

  **Форма вызова [`glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L50069):**

  ```lm2
  image\gpu\sdl\glTangent3svEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7011) · [Адаптер LMX: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50049) · [gl.xml:23823](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85b60b52085e9f64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22967)

  **Форма вызова [`glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L22967):**

  ```lm2
  image\gpu\sdl\glTangentPointerEXT(input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7022) · [Адаптер LMX: image.lm2:22937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22937) · [gl.xml:23827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f3407664357eb1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L48363)

  **Форма вызова [`glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L48363):**

  ```lm2
  image\gpu\sdl\glUnlockArraysEXT()
  ```

  Источник: [SDL_opengl_glext.h:6907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6907) · [Адаптер LMX: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1c45948c20b1b55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9479)

  **Форма вызова [`glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L9479):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribBinding(input_vaobj input_attribindex input_bindingindex)
  ```

  Источник: [SDL_opengl_glext.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3100) · [Адаптер LMX: image.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9469) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e24088ee2899d6d9).

  **По теме:** [DevDocs: glVertexArrayAttribBinding](https://devdocs.io/opengl~4/glvertexattribbinding.xhtml#glVertexArrayAttribBinding) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L42989)

  **Форма вызова [`glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L42989):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribFormat(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3101) · [Адаптер LMX: image.lm2:42971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42971) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fea6f8831e627e6b).

  **По теме:** [DevDocs: glVertexArrayAttribFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexArrayAttribFormat) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L43068)

  **Форма вызова [`glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L43068):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribIFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:3102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3102) · [Адаптер LMX: image.lm2:43054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43054) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fa61031125043eb).

  **По теме:** [DevDocs: glVertexArrayAttribIFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexArrayAttribIFormat) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L43078)

  **Форма вызова [`glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L43078):**

  ```lm2
  image\gpu\sdl\glVertexArrayAttribLFormat(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3103) · [Адаптер LMX: image.lm2:43054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43054) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc0ca970f0adad39).

  **По теме:** [DevDocs: glVertexArrayAttribLFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexArrayAttribLFormat) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9499)

  **Форма вызова [`glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L9499):**

  ```lm2
  image\gpu\sdl\glVertexArrayBindingDivisor(input_vaobj input_bindingindex input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3104) · [Адаптер LMX: image.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9490) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1a1a3eb2011fb04).

  **По теме:** [DevDocs: glVertexArrayBindingDivisor](https://devdocs.io/opengl~4/glvertexbindingdivisor.xhtml#glVertexArrayBindingDivisor) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43019)

  **Форма вызова [`glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43019):**

  ```lm2
  image\gpu\sdl\glVertexArrayColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7553) · [Адаптер LMX: image.lm2:43004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43004) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b75d7fac88dfff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43243)

  **Форма вызова [`glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43243):**

  ```lm2
  image\gpu\sdl\glVertexArrayEdgeFlagOffsetEXT(input_vaobj input_buffer input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7554) · [Адаптер LMX: image.lm2:43232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43232) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d56cfc18a68e6e22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42503)

  **Форма вызова [`glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42503):**

  ```lm2
  image\gpu\sdl\glVertexArrayFogCoordOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7559) · [Адаптер LMX: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_193ffc2fca927a36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42512)

  **Форма вызова [`glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42512):**

  ```lm2
  image\gpu\sdl\glVertexArrayIndexOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7555) · [Адаптер LMX: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5aea8fb928ddbe1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42521)

  **Форма вызова [`glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42521):**

  ```lm2
  image\gpu\sdl\glVertexArrayNormalOffsetEXT(input_vaobj input_buffer input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7556) · [Адаптер LMX: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840a0718b91b970c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19183)

  **Форма вызова [`glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19183):**

  ```lm2
  image\gpu\sdl\glVertexArrayParameteriAPPLE(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6282) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a25bebd1c8676577).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30192)

  **Форма вызова [`glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30192):**

  ```lm2
  image\gpu\sdl\glVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6280) · [Адаптер LMX: image.lm2:30179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30179) · [gl.xml:27162](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2395091a3bb60e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L30160)

  **Форма вызова [`glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L30160):**

  ```lm2
  image\gpu\sdl\glVertexArrayRangeNV(input_length input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:11824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11824) · [Адаптер LMX: image.lm2:30153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30153) · [gl.xml:27167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3f135eeca126325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43029)

  **Форма вызова [`glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43029):**

  ```lm2
  image\gpu\sdl\glVertexArraySecondaryColorOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7560) · [Адаптер LMX: image.lm2:43004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43004) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_464de3e6431a5026).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9486)

  **Форма вызова [`glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L9486):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribBindingEXT(input_vaobj input_attribindex input_bindingindex)
  ```

  Источник: [SDL_opengl_glext.h:7605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7605) · [Адаптер LMX: image.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9469) · [gl.xml:27190](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27190)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07838133c312bdb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9530)

  **Форма вызова [`glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9530):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribDivisorEXT(input_vaobj input_index input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:7609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7609) · [Адаптер LMX: image.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9521) · [gl.xml:27196](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3fbbe09c96ab96a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L42999)

  **Форма вызова [`glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L42999):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribFormatEXT(input_vaobj input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:7602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7602) · [Адаптер LMX: image.lm2:42971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42971) · [gl.xml:27202](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27202)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1baa6405ba5c309b).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L43087)

  **Форма вызова [`glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L43087):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribIFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:7603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7603) · [Адаптер LMX: image.lm2:43054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43054) · [gl.xml:27211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fd254329acbaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43659)

  **Форма вызова [`glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43659):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribIOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7562) · [Адаптер LMX: image.lm2:43642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43642) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9ce814eebc5bc48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L43096)

  **Форма вызова [`glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L43096):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribLFormatEXT(input_vaobj input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7604) · [Адаптер LMX: image.lm2:43054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43054) · [gl.xml:27229](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dacfda274968cd24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43670)

  **Форма вызова [`glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43670):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribLOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7607) · [Адаптер LMX: image.lm2:43642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43642) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2289b502962ece19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43637)

  **Форма вызова [`glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43637):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexAttribOffsetEXT(input_vaobj input_buffer input_index input_size input_type input_normalized input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7561) · [Адаптер LMX: image.lm2:43618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43618) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_568e5a09698d2293).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9506)

  **Форма вызова [`glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9506):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexBindingDivisorEXT(input_vaobj input_bindingindex input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:7606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7606) · [Адаптер LMX: image.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9490) · [gl.xml:27258](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27258)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ca577d40080bce7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43049)

  **Форма вызова [`glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43049):**

  ```lm2
  image\gpu\sdl\glVertexArrayVertexOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7552) · [Адаптер LMX: image.lm2:43004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43004) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d32b59f482bb2636).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Контрольные точки evaluator: размер компоненты, шаги в элементах, число точек и параметрические границы. |

- [`image\gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42324)

  **Форма вызова [`glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42324):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib1dAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl_glext.h:6309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6309) · [Адаптер LMX: image.lm2:42307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42307) · [gl.xml:17678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b0e9bfa885ea6d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42920)

  **Форма вызова [`glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42920):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib1fAPPLE(input_index input_size input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl_glext.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6310) · [Адаптер LMX: image.lm2:42903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42903) · [gl.xml:17688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0431be5d4e1ed243).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42302)

  **Форма вызова [`glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42302):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib2dAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl_glext.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6311) · [Адаптер LMX: image.lm2:42277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42277) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8246809d500473ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42898)

  **Форма вызова [`glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L42898):**

  ```lm2
  image\gpu\sdl\glMapVertexAttrib2fAPPLE(input_index input_size input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl_glext.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6312) · [Адаптер LMX: image.lm2:42873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42873) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f7a0b2c953581e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L31686)

  **Форма вызова [`glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L31686):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1d(input_index input_x)
  ```

  <a id="worked-capi_8f71de77518eccec"></a>
  **Пример на LMX · `glVertexAttrib1d`**

  Посчитаем вызовы `glVertexAttrib1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexAttrib1d(index x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1096) · [Адаптер LMX: image.lm2:31679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31679) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f71de77518eccec).

  **По теме:** [DevDocs: glVertexAttrib1d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L31692)

  **Форма вызова [`glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L31692):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dARB(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5116) · [Адаптер LMX: image.lm2:31679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31679) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dbfeaeecd02ffe8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L31698)

  **Форма вызова [`glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L31698):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dNV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:12107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12107) · [Адаптер LMX: image.lm2:31679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31679) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c20178680d80c71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Нормаль и цвет в методах, передающих сразу несколько свойств вершины. |
| `mode`, `n` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L5233)

  **Форма вызова [`glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L5233):**

  ```lm2
  image\gpu\sdl\glClientActiveVertexStreamATI(input_stream)
  ```

  Источник: [SDL_opengl_glext.h:6761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6761) · [Адаптер LMX: image.lm2:5228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5228) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_accf8bf85d2ce529).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6349)

  **Форма вызова [`glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6349):**

  ```lm2
  image\gpu\sdl\glColor3fVertex3fSUN(input_r input_g input_b input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13159) · [Адаптер LMX: image.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6334) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9811abacd0ee505).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49484)

  **Форма вызова [`glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49484):**

  ```lm2
  image\gpu\sdl\glColor3fVertex3fvSUN(input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13160) · [Адаптер LMX: image.lm2:49477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49477) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bfb3303d2c52023).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6253)

  **Форма вызова [`glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6253):**

  ```lm2
  image\gpu\sdl\glColor4fNormal3fVertex3fSUN(input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13163) · [Адаптер LMX: image.lm2:6230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6230) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adaf3d799809e93a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49459)

  **Форма вызова [`glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49459):**

  ```lm2
  image\gpu\sdl\glColor4fNormal3fVertex3fvSUN(input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13164) · [Адаптер LMX: image.lm2:49450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49450) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7d6c8b07cd630d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L31339)

  **Форма вызова [`glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L31339):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex2fSUN(input_r input_g input_b input_a input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:13155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13155) · [Адаптер LMX: image.lm2:31324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31324) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_447bf5bab5af81ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47907)

  **Форма вызова [`glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47907):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex2fvSUN(input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13156) · [Адаптер LMX: image.lm2:47900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47900) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5789595ac38beecd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L31361)

  **Форма вызова [`glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L31361):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex3fSUN(input_r input_g input_b input_a input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13157) · [Адаптер LMX: image.lm2:31344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdcbce86a23175e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47913)

  **Форма вызова [`glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47913):**

  ```lm2
  image\gpu\sdl\glColor4ubVertex3fvSUN(input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13158) · [Адаптер LMX: image.lm2:47900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47900) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36559bd2096a4a7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6226)

  **Форма вызова [`glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6226):**

  ```lm2
  image\gpu\sdl\glNormal3fVertex3fSUN(input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13161) · [Адаптер LMX: image.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5fca7b7ee654cdd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49527)

  **Форма вызова [`glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49527):**

  ```lm2
  image\gpu\sdl\glNormal3fVertex3fvSUN(input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13162) · [Адаптер LMX: image.lm2:49520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49520) · [gl.xml:19738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9ff74c8dc6dcdbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L4913)

  **Форма вызова [`glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L4913):**

  ```lm2
  image\gpu\sdl\glProvokingVertex(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1773) · [Адаптер LMX: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4872) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_736b37e5097d07ac).

  **По теме:** [DevDocs: glProvokingVertex](https://devdocs.io/opengl~4/glprovokingvertex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L4918)

  **Форма вызова [`glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L4918):**

  ```lm2
  image\gpu\sdl\glProvokingVertexEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8307) · [Адаптер LMX: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4872) · [glProvokingVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProvokingVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c504707a6d72753a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36936)

  **Форма вызова [`glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36936):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor3fVertex3fSUN(input_rc input_r input_g input_b input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13183) · [Адаптер LMX: image.lm2:36919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36919) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc3cf8186bfdcd73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47958)

  **Форма вызова [`glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47958):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor3fVertex3fvSUN(input_rc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13184) · [Адаптер LMX: image.lm2:47949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47949) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b900ad2f5b808287).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L37000)

  **Форма вызова [`glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L37000):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fSUN(input_rc input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13187) · [Адаптер LMX: image.lm2:36975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36975) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfeee3a1962ee87e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48018)

  **Форма вызова [`glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48018):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4fNormal3fVertex3fvSUN(input_rc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13188) · [Адаптер LMX: image.lm2:48007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48007) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c3c6028eb58308d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L42068)

  **Форма вызова [`glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L42068):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4ubVertex3fSUN(input_rc input_r input_g input_b input_a input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13181) · [Адаптер LMX: image.lm2:42049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42049) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b7111bc26a07bd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48047)

  **Форма вызова [`glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48047):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiColor4ubVertex3fvSUN(input_rc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13182) · [Адаптер LMX: image.lm2:48038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48038) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4525aff478449b37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36915)

  **Форма вызова [`glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36915):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiNormal3fVertex3fSUN(input_rc input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13185) · [Адаптер LMX: image.lm2:36898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36898) · [gl.xml:22676](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb3789c39555ece9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47971)

  **Форма вызова [`glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47971):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiNormal3fVertex3fvSUN(input_rc input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13186) · [Адаптер LMX: image.lm2:47962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47962) · [gl.xml:22686](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22686)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c93efc599aed336c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36782)

  **Форма вызова [`glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36782):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiVertex3fSUN(input_rc input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13179) · [Адаптер LMX: image.lm2:36771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36771) · [gl.xml:22754](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c40dfe387f115ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47944)

  **Форма вызова [`glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47944):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiVertex3fvSUN(input_rc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13180) · [Адаптер LMX: image.lm2:47937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47937) · [gl.xml:22761](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7da00dccb0b96fa7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L3969)

  **Форма вызова [`glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L3969):**

  ```lm2
  image\gpu\sdl\glVertex2bOES(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5394) · [Адаптер LMX: image.lm2:3962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3962)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea58ae82cb352ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L48992)

  **Форма вызова [`glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L48992):**

  ```lm2
  image\gpu\sdl\glVertex2bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5395) · [Адаптер LMX: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48966) · [gl.xml:26825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26825)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdc44ed6b504b285).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L4450)

  **Форма вызова [`glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L4450):**

  ```lm2
  image\gpu\sdl\glVertex2d(input_x input_y)
  ```

  Источник: [SDL_opengl.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-973) · [Адаптер LMX: image.lm2:4435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4435) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86eee33f29c9ab74).

  **По теме:** [DevDocs: glVertex2d](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L49288)

  **Форма вызова [`glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L49288):**

  ```lm2
  image\gpu\sdl\glVertex2dv(input_v)
  ```

  Источник: [SDL_opengl.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-988) · [Адаптер LMX: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49222) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17570399836d4525).

  **По теме:** [DevDocs: glVertex2dv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L6726)

  **Форма вызова [`glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L6726):**

  ```lm2
  image\gpu\sdl\glVertex2f(input_x input_y)
  ```

  Источник: [SDL_opengl.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-974) · [Адаптер LMX: image.lm2:6711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6711) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d779d0c41bfed72f).

  **По теме:** [DevDocs: glVertex2f](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L49755)

  **Форма вызова [`glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L49755):**

  ```lm2
  image\gpu\sdl\glVertex2fv(input_v)
  ```

  Источник: [SDL_opengl.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-989) · [Адаптер LMX: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49689) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50006defa337b7d6).

  **По теме:** [DevDocs: glVertex2fv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L6968)

  **Форма вызова [`glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L6968):**

  ```lm2
  image\gpu\sdl\glVertex2hNV(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10585) · [Адаптер LMX: image.lm2:6961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6961)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e956dfb262302351).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L49835)

  **Форма вызова [`glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L49835):**

  ```lm2
  image\gpu\sdl\glVertex2hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10586) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2780e4509ef81b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L7498)

  **Форма вызова [`glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L7498):**

  ```lm2
  image\gpu\sdl\glVertex2i(input_x input_y)
  ```

  Источник: [SDL_opengl.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-975) · [Адаптер LMX: image.lm2:7483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7483) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a14aeeb9f79d1e66).

  **По теме:** [DevDocs: glVertex2i](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L50011)

  **Форма вызова [`glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L50011):**

  ```lm2
  image\gpu\sdl\glVertex2iv(input_v)
  ```

  Источник: [SDL_opengl.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-990) · [Адаптер LMX: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49945) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38d636274f5094c9).

  **По теме:** [DevDocs: glVertex2iv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L7862)

  **Форма вызова [`glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L7862):**

  ```lm2
  image\gpu\sdl\glVertex2s(input_x input_y)
  ```

  Источник: [SDL_opengl.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-976) · [Адаптер LMX: image.lm2:7847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7847) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b4bbcee0de94207).

  **По теме:** [DevDocs: glVertex2s](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L50180)

  **Форма вызова [`glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L50180):**

  ```lm2
  image\gpu\sdl\glVertex2sv(input_v)
  ```

  Источник: [SDL_opengl.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-991) · [Адаптер LMX: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50114) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b7ecfcd769239d6).

  **По теме:** [DevDocs: glVertex2sv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex2sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L5841)

  **Форма вызова [`glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L5841):**

  ```lm2
  image\gpu\sdl\glVertex2xOES(input_x)
  ```

  <a id="worked-capi_8621fba28d09bb72"></a>
  **Пример на LMX · `glVertex2xOES`**

  Посчитаем вызовы `glVertex2xOES` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertex2xOES(x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5622) · [Адаптер LMX: image.lm2:5836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5836)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8621fba28d09bb72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49388)

  **Форма вызова [`glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49388):**

  ```lm2
  image\gpu\sdl\glVertex2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5623) · [Адаптер LMX: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49328) · [gl.xml:26888](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26888)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a8fbf9d4a432792).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L3982)

  **Форма вызова [`glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L3982):**

  ```lm2
  image\gpu\sdl\glVertex3bOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5396) · [Адаптер LMX: image.lm2:3973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c2328c9c967c483).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L48998)

  **Форма вызова [`glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L48998):**

  ```lm2
  image\gpu\sdl\glVertex3bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5397) · [Адаптер LMX: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48966) · [gl.xml:26898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_686c9c41dd616a83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L4514)

  **Форма вызова [`glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L4514):**

  ```lm2
  image\gpu\sdl\glVertex3d(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-978) · [Адаптер LMX: image.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4481) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8023d23b9689d67).

  **По теме:** [DevDocs: glVertex3d](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L49294)

  **Форма вызова [`glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L49294):**

  ```lm2
  image\gpu\sdl\glVertex3dv(input_v)
  ```

  Источник: [SDL_opengl.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-993) · [Адаптер LMX: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49222) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c527b2539feb3891).

  **По теме:** [DevDocs: glVertex3dv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L6790)

  **Форма вызова [`glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L6790):**

  ```lm2
  image\gpu\sdl\glVertex3f(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-979) · [Адаптер LMX: image.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6757) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a7b2f6a1ca5740a).

  **По теме:** [DevDocs: glVertex3f](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L49761)

  **Форма вызова [`glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L49761):**

  ```lm2
  image\gpu\sdl\glVertex3fv(input_v)
  ```

  Источник: [SDL_opengl.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-994) · [Адаптер LMX: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49689) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90dbd1affde6f853).

  **По теме:** [DevDocs: glVertex3fv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L6981)

  **Форма вызова [`glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L6981):**

  ```lm2
  image\gpu\sdl\glVertex3hNV(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10587) · [Адаптер LMX: image.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6517e786b7304864).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49840)

  **Форма вызова [`glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49840):**

  ```lm2
  image\gpu\sdl\glVertex3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10588) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ff770ec9051240).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L7548)

  **Форма вызова [`glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L7548):**

  ```lm2
  image\gpu\sdl\glVertex3i(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-980) · [Адаптер LMX: image.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7529) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e6afe6aaf885d91).

  **По теме:** [DevDocs: glVertex3i](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L50017)

  **Форма вызова [`glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L50017):**

  ```lm2
  image\gpu\sdl\glVertex3iv(input_v)
  ```

  Источник: [SDL_opengl.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-995) · [Адаптер LMX: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49945) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_575523ba2ee8eb8c).

  **По теме:** [DevDocs: glVertex3iv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L7912)

  **Форма вызова [`glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L7912):**

  ```lm2
  image\gpu\sdl\glVertex3s(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-981) · [Адаптер LMX: image.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7893) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c48454505699824).

  **По теме:** [DevDocs: glVertex3s](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L50186)

  **Форма вызова [`glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L50186):**

  ```lm2
  image\gpu\sdl\glVertex3sv(input_v)
  ```

  Источник: [SDL_opengl.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-996) · [Адаптер LMX: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50114) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f587a7c3fd20854d).

  **По теме:** [DevDocs: glVertex3sv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L5869)

  **Форма вызова [`glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L5869):**

  ```lm2
  image\gpu\sdl\glVertex3xOES(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5624) · [Адаптер LMX: image.lm2:5856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5856)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9db4c6ef481af5c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49394)

  **Форма вызова [`glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49394):**

  ```lm2
  image\gpu\sdl\glVertex3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5625) · [Адаптер LMX: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49328) · [gl.xml:26967](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26967)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_765f992981e53ddc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L3997)

  **Форма вызова [`glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L3997):**

  ```lm2
  image\gpu\sdl\glVertex4bOES(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5398) · [Адаптер LMX: image.lm2:3986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_460b2218c3e824e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L49004)

  **Форма вызова [`glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L49004):**

  ```lm2
  image\gpu\sdl\glVertex4bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5399) · [Адаптер LMX: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48966) · [gl.xml:26978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18ada81599f7df24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L4556)

  **Форма вызова [`glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L4556):**

  ```lm2
  image\gpu\sdl\glVertex4d(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-983) · [Адаптер LMX: image.lm2:4533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4533) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_354d7b773bdec625).

  **По теме:** [DevDocs: glVertex4d](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L49300)

  **Форма вызова [`glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L49300):**

  ```lm2
  image\gpu\sdl\glVertex4dv(input_v)
  ```

  Источник: [SDL_opengl.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-998) · [Адаптер LMX: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49222) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bd97d294e68e940).

  **По теме:** [DevDocs: glVertex4dv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L6832)

  **Форма вызова [`glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L6832):**

  ```lm2
  image\gpu\sdl\glVertex4f(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-984) · [Адаптер LMX: image.lm2:6809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6809) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d148d56a7dd87859).

  **По теме:** [DevDocs: glVertex4f](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L49767)

  **Форма вызова [`glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L49767):**

  ```lm2
  image\gpu\sdl\glVertex4fv(input_v)
  ```

  Источник: [SDL_opengl.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-999) · [Адаптер LMX: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49689) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1b1677e1abede90).

  **По теме:** [DevDocs: glVertex4fv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L6996)

  **Форма вызова [`glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L6996):**

  ```lm2
  image\gpu\sdl\glVertex4hNV(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10589) · [Адаптер LMX: image.lm2:6985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de65cd3219ce1a3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49845)

  **Форма вызова [`glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49845):**

  ```lm2
  image\gpu\sdl\glVertex4hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10590) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c91aa1d4d0bfdec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L7590)

  **Форма вызова [`glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L7590):**

  ```lm2
  image\gpu\sdl\glVertex4i(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-985) · [Адаптер LMX: image.lm2:7567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7567) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3fad7b4f4e49712).

  **По теме:** [DevDocs: glVertex4i](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L50023)

  **Форма вызова [`glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L50023):**

  ```lm2
  image\gpu\sdl\glVertex4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1000) · [Адаптер LMX: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49945) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46ad88673a0b9a21).

  **По теме:** [DevDocs: glVertex4iv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L7954)

  **Форма вызова [`glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L7954):**

  ```lm2
  image\gpu\sdl\glVertex4s(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-986) · [Адаптер LMX: image.lm2:7931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7931) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84b03d064834acf3).

  **По теме:** [DevDocs: glVertex4s](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L50192)

  **Форма вызова [`glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L50192):**

  ```lm2
  image\gpu\sdl\glVertex4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1001) · [Адаптер LMX: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50114) · [glVertex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glVertex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e2254eba757fbd0).

  **По теме:** [DevDocs: glVertex4sv](https://devdocs.io/opengl~2.1/glvertex.xml#glVertex4sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L5903)

  **Форма вызова [`glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L5903):**

  ```lm2
  image\gpu\sdl\glVertex4xOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5626) · [Адаптер LMX: image.lm2:5873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5873)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de10bff65ea26cc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49400)

  **Форма вызова [`glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49400):**

  ```lm2
  image\gpu\sdl\glVertex4xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5627) · [Адаптер LMX: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49328) · [gl.xml:27053](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27053)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9affc282caf0530).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-directions"></a>
### Нормали и бинормали

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Компоненты нормали/бинормали либо массив из трёх компонентов. |
| `stream`, `type` | Номер вершинного потока и представление компонентов. |

- [`image\gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3823)

  **Форма вызова [`glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3823):**

  ```lm2
  image\gpu\sdl\glBinormal3bEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7012) · [Адаптер LMX: image.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3814)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfb5a4dcaef1e103).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49013)

  **Форма вызова [`glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49013):**

  ```lm2
  image\gpu\sdl\glBinormal3bvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7013) · [Адаптер LMX: image.lm2:49008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_050570eb1e1e0652).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4159)

  **Форма вызова [`glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4159):**

  ```lm2
  image\gpu\sdl\glBinormal3dEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7014) · [Адаптер LMX: image.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4150) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cb2ea0d2d0564a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L49162)

  **Форма вызова [`glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L49162):**

  ```lm2
  image\gpu\sdl\glBinormal3dvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7015) · [Адаптер LMX: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49157) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9585e37e08a7e254).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L5957)

  **Форма вызова [`glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L5957):**

  ```lm2
  image\gpu\sdl\glBinormal3fEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7016) · [Адаптер LMX: image.lm2:5948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5948) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d142182b9db01f7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L49629)

  **Форма вызова [`glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L49629):**

  ```lm2
  image\gpu\sdl\glBinormal3fvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7017) · [Адаптер LMX: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49624) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79fb38593a1a23d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7110)

  **Форма вызова [`glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7110):**

  ```lm2
  image\gpu\sdl\glBinormal3iEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7018) · [Адаптер LMX: image.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8232872c0504ec4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L49885)

  **Форма вызова [`glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L49885):**

  ```lm2
  image\gpu\sdl\glBinormal3ivEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7019) · [Адаптер LMX: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49880)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ea4a3e518f033ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7650)

  **Форма вызова [`glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7650):**

  ```lm2
  image\gpu\sdl\glBinormal3sEXT(input_bx input_by input_bz)
  ```

  Источник: [SDL_opengl_glext.h:7020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7020) · [Адаптер LMX: image.lm2:7641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_000fd408fafc5464).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L50054)

  **Форма вызова [`glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L50054):**

  ```lm2
  image\gpu\sdl\glBinormal3svEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:7021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7021) · [Адаптер LMX: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50049)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fc20f993138be84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L3848)

  **Форма вызова [`glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L3848):**

  ```lm2
  image\gpu\sdl\glNormal3b(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1004) · [Адаптер LMX: image.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3836) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a719012aa2d85eec).

  **По теме:** [DevDocs: glNormal3b](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3b) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L49050)

  **Форма вызова [`glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L49050):**

  ```lm2
  image\gpu\sdl\glNormal3bv(input_v)
  ```

  <a id="worked-capi_96a767b6a14e4d42"></a>
  **Пример на LMX · `glNormal3bv`**

  Посчитаем вызовы `glNormal3bv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glNormal3bv(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:49032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49032) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96a767b6a14e4d42).

  **По теме:** [DevDocs: glNormal3bv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3bv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L4250)

  **Форма вызова [`glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L4250):**

  ```lm2
  image\gpu\sdl\glNormal3d(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1005) · [Адаптер LMX: image.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4238) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_524e981e4912cc96).

  **По теме:** [DevDocs: glNormal3d](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L49240)

  **Форма вызова [`glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L49240):**

  ```lm2
  image\gpu\sdl\glNormal3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1011) · [Адаптер LMX: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49222) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c925ec49b34bfec2).

  **По теме:** [DevDocs: glNormal3dv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6207)

  **Форма вызова [`glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L6207):**

  ```lm2
  image\gpu\sdl\glNormal3f(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1006) · [Адаптер LMX: image.lm2:6195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6195) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c7ec99452e26bc1).

  **По теме:** [DevDocs: glNormal3f](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L49707)

  **Форма вызова [`glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L49707):**

  ```lm2
  image\gpu\sdl\glNormal3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1012) · [Адаптер LMX: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49689) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3fc28f037e078ba).

  **По теме:** [DevDocs: glNormal3fv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L6865)

  **Форма вызова [`glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L6865):**

  ```lm2
  image\gpu\sdl\glNormal3hNV(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10591) · [Адаптер LMX: image.lm2:6856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6856)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a677d489720076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49805)

  **Форма вызова [`glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49805):**

  ```lm2
  image\gpu\sdl\glNormal3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10592) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_022b4a038fa01691).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7301)

  **Форма вызова [`glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L7301):**

  ```lm2
  image\gpu\sdl\glNormal3i(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1007) · [Адаптер LMX: image.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7289) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_177ba768242f5baa).

  **По теме:** [DevDocs: glNormal3i](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L49963)

  **Форма вызова [`glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L49963):**

  ```lm2
  image\gpu\sdl\glNormal3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1013) · [Адаптер LMX: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49945) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5de6e68fc8e1f2bc).

  **По теме:** [DevDocs: glNormal3iv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L7685)

  **Форма вызова [`glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L7685):**

  ```lm2
  image\gpu\sdl\glNormal3s(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1008) · [Адаптер LMX: image.lm2:7673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7673) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14cedbbd7bd731c1).

  **По теме:** [DevDocs: glNormal3s](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L50132)

  **Форма вызова [`glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L50132):**

  ```lm2
  image\gpu\sdl\glNormal3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1014) · [Адаптер LMX: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50114) · [glNormal.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNormal.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19ecdb7f2b32d2e5).

  **По теме:** [DevDocs: glNormal3sv](https://devdocs.io/opengl~2.1/glnormal.xml#glNormal3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L5658)

  **Форма вызова [`glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L5658):**

  ```lm2
  image\gpu\sdl\glNormal3xOES(input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5548) · [Адаптер LMX: image.lm2:5649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77ad4339452bb23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49344)

  **Форма вызова [`glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49344):**

  ```lm2
  image\gpu\sdl\glNormal3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5597) · [Адаптер LMX: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49328) · [gl.xml:19796](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19796)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad7a4df8ec23368).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L23824)

  **Форма вызова [`glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L23824):**

  ```lm2
  image\gpu\sdl\glNormalP3ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1918) · [Адаптер LMX: image.lm2:23817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23817) · [gl.xml:19805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_064ddce4212ed897).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27289)

  **Форма вызова [`glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27289):**

  ```lm2
  image\gpu\sdl\glNormalP3uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1919) · [Адаптер LMX: image.lm2:27282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27282) · [gl.xml:19810](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_314dd3e8d700a6ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12905)

  **Форма вызова [`glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L12905):**

  ```lm2
  image\gpu\sdl\glNormalStream3bATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6751) · [Адаптер LMX: image.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12894) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1de302b658ad537e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L26225)

  **Форма вызова [`glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L26225):**

  ```lm2
  image\gpu\sdl\glNormalStream3bvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6752) · [Адаптер LMX: image.lm2:26218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26218) · [gl.xml:19847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19847)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d697390d08db013d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L13091)

  **Форма вызова [`glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L13091):**

  ```lm2
  image\gpu\sdl\glNormalStream3dATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6759) · [Адаптер LMX: image.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13080) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab3821812e871146).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L26320)

  **Форма вызова [`glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L26320):**

  ```lm2
  image\gpu\sdl\glNormalStream3dvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6760) · [Адаптер LMX: image.lm2:26313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26313) · [gl.xml:19859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_663e8a8790ab528d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L18818)

  **Форма вызова [`glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L18818):**

  ```lm2
  image\gpu\sdl\glNormalStream3fATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6757) · [Адаптер LMX: image.lm2:18807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18807) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81250e48ab042c21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L26688)

  **Форма вызова [`glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L26688):**

  ```lm2
  image\gpu\sdl\glNormalStream3fvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6758) · [Адаптер LMX: image.lm2:26681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26681) · [gl.xml:19871](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0284ef9d9e692e7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L20023)

  **Форма вызова [`glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L20023):**

  ```lm2
  image\gpu\sdl\glNormalStream3iATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6755) · [Адаптер LMX: image.lm2:20012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20012) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f14c4b1b20f72aae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L26907)

  **Форма вызова [`glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L26907):**

  ```lm2
  image\gpu\sdl\glNormalStream3ivATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6756) · [Адаптер LMX: image.lm2:26900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26900) · [gl.xml:19883](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c9d5bc5954c5cf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L21782)

  **Форма вызова [`glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L21782):**

  ```lm2
  image\gpu\sdl\glNormalStream3sATI(input_stream input_nx input_ny input_nz)
  ```

  Источник: [SDL_opengl_glext.h:6753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6753) · [Адаптер LMX: image.lm2:21771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21771) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dbbe327538d5a5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L27063)

  **Форма вызова [`glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L27063):**

  ```lm2
  image\gpu\sdl\glNormalStream3svATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6754) · [Адаптер LMX: image.lm2:27056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27056) · [gl.xml:19895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2715053ffa13a2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-indices"></a>
### Индексы цвета

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Индекс цвета текущей вершины. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Выбираемые компоненты/сторона, функция сравнения индекса, маска и опорное значение. |

- [`image\gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12950)

  **Форма вызова [`glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L12950):**

  ```lm2
  image\gpu\sdl\glIndexFuncEXT(input_func input_ref)
  ```

  Источник: [SDL_opengl_glext.h:8001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8001) · [Адаптер LMX: image.lm2:12943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12943) · [gl.xml:16678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e73f05391a5a46d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L8877)

  **Форма вызова [`glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L8877):**

  ```lm2
  image\gpu\sdl\glIndexMask(input_mask)
  ```

  Источник: [SDL_opengl.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:8871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8871) · [glIndexMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndexMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fdfc921b88f3583).

  **По теме:** [DevDocs: glIndexMask](https://devdocs.io/opengl~2.1/glindexmask.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L4681)

  **Форма вызова [`glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L4681):**

  ```lm2
  image\gpu\sdl\glIndexMaterialEXT(input_face input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8012) · [Адаптер LMX: image.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4668) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58142d4a37fefe0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L4169)

  **Форма вызова [`glIndexd`](../../docs/core_catalog/bindings/image.lm2#L4169):**

  ```lm2
  image\gpu\sdl\glIndexd(input_c)
  ```

  Источник: [SDL_opengl.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1017) · [Адаптер LMX: image.lm2:4163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4163) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f5b3fae20fd3b04).

  **По теме:** [DevDocs: glIndexd](https://devdocs.io/opengl~2.1/glindex.xml#glIndexd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L49071)

  **Форма вызова [`glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L49071):**

  ```lm2
  image\gpu\sdl\glIndexdv(input_c)
  ```

  Источник: [SDL_opengl.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1023) · [Адаптер LMX: image.lm2:49065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49065) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3281bb22f0bb9d86).

  **По теме:** [DevDocs: glIndexdv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexdv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L5973)

  **Форма вызова [`glIndexf`](../../docs/core_catalog/bindings/image.lm2#L5973):**

  ```lm2
  image\gpu\sdl\glIndexf(input_c)
  ```

  Источник: [SDL_opengl.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1018) · [Адаптер LMX: image.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5961) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b850335654305d22).

  **По теме:** [DevDocs: glIndexf](https://devdocs.io/opengl~2.1/glindex.xml#glIndexf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L49446)

  **Форма вызова [`glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L49446):**

  ```lm2
  image\gpu\sdl\glIndexfv(input_c)
  ```

  Источник: [SDL_opengl.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1024) · [Адаптер LMX: image.lm2:49440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49440) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ef03411a379211e).

  **По теме:** [DevDocs: glIndexfv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7119)

  **Форма вызова [`glIndexi`](../../docs/core_catalog/bindings/image.lm2#L7119):**

  ```lm2
  image\gpu\sdl\glIndexi(input_c)
  ```

  Источник: [SDL_opengl.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1019) · [Адаптер LMX: image.lm2:7114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7114) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecb1bbd873de2380).

  **По теме:** [DevDocs: glIndexi](https://devdocs.io/opengl~2.1/glindex.xml#glIndexi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L49865)

  **Форма вызова [`glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L49865):**

  ```lm2
  image\gpu\sdl\glIndexiv(input_c)
  ```

  Источник: [SDL_opengl.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1025) · [Адаптер LMX: image.lm2:49859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49859) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_733c3326f1446e65).

  **По теме:** [DevDocs: glIndexiv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L7660)

  **Форма вызова [`glIndexs`](../../docs/core_catalog/bindings/image.lm2#L7660):**

  ```lm2
  image\gpu\sdl\glIndexs(input_c)
  ```

  Источник: [SDL_opengl.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1020) · [Адаптер LMX: image.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7654) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_985a3c7838c6c83e).

  **По теме:** [DevDocs: glIndexs](https://devdocs.io/opengl~2.1/glindex.xml#glIndexs) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L50034)

  **Форма вызова [`glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L50034):**

  ```lm2
  image\gpu\sdl\glIndexsv(input_c)
  ```

  Источник: [SDL_opengl.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1026) · [Адаптер LMX: image.lm2:50028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50028) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b140cd54b4f394ad).

  **По теме:** [DevDocs: glIndexsv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexsv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L8086)

  1.1

  **Форма вызова [`glIndexub`](../../docs/core_catalog/bindings/image.lm2#L8086):**

  ```lm2
  image\gpu\sdl\glIndexub(input_c)
  ```

  <a id="worked-capi_83d6a596eb68b2f8"></a>
  **Пример на LMX · `glIndexub`**

  Посчитаем вызовы `glIndexub` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glIndexub(c)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1021) · [Адаптер LMX: image.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8079) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83d6a596eb68b2f8).

  **По теме:** [DevDocs: glIndexub](https://devdocs.io/opengl~2.1/glindex.xml#glIndexub) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L50204)

  1.1

  **Форма вызова [`glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L50204):**

  ```lm2
  image\gpu\sdl\glIndexubv(input_c)
  ```

  Источник: [SDL_opengl.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1027) · [Адаптер LMX: image.lm2:50197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50197) · [glIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a41174ee4442cf97).

  **По теме:** [DevDocs: glIndexubv](https://devdocs.io/opengl~2.1/glindex.xml#glIndexubv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L5585)

  **Форма вызова [`glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L5585):**

  ```lm2
  image\gpu\sdl\glIndexxOES(input_component)
  ```

  Источник: [SDL_opengl_glext.h:5582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5582) · [Адаптер LMX: image.lm2:5580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5580) · [gl.xml:16763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd0849eaeaffa038).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L49310)

  **Форма вызова [`glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L49310):**

  ```lm2
  image\gpu\sdl\glIndexxvOES(input_component)
  ```

  Источник: [SDL_opengl_glext.h:5583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5583) · [Адаптер LMX: image.lm2:49305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49305) · [gl.xml:16767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfc76f3a8cc45323).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-primitive"></a>
### Границы и перезапуск примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Значение индекса, разделяющее примитивы при primitive restart. |
| `flag`, `code` | Признак границы ребра или битовый код подсказки cull. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Нижние и верхние границы объёма примитива в однородных координатах. |

- [`image\gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L3747)

  **Форма вызова [`glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L3747):**

  ```lm2
  image\gpu\sdl\glEdgeFlag(input_flag)
  ```

  <a id="worked-capi_80764261bf4716e8"></a>
  **Пример на LMX · `glEdgeFlag`**

  Посчитаем вызовы `glEdgeFlag` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glEdgeFlag(flag)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-821) · [Адаптер LMX: image.lm2:3735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3735) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80764261bf4716e8).

  **По теме:** [DevDocs: glEdgeFlag](https://devdocs.io/opengl~2.1/gledgeflag.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L48961)

  **Форма вызова [`glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L48961):**

  ```lm2
  image\gpu\sdl\glEdgeFlagv(input_flag)
  ```

  Источник: [SDL_opengl.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-823) · [Адаптер LMX: image.lm2:48955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48955) · [glEdgeFlag.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEdgeFlag.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b78c99b8ce8315e).

  **По теме:** [DevDocs: glEdgeFlagv](https://devdocs.io/opengl~2.1/gledgeflag.xml#glEdgeFlagv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6129)

  **Форма вызова [`glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L6129):**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxARB(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Источник: [SDL_opengl_glext.h:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3193) · [Адаптер LMX: image.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6102) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2bf502a0631b4c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6160)

  **Форма вызова [`glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L6160):**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxEXT(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1712) · [Адаптер LMX: image.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6133) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a30d5b6ff0ff17cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6180)

  **Форма вызова [`glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L6180):**

  ```lm2
  image\gpu\sdl\glPrimitiveBoundingBoxOES(input_minX input_minY input_minZ input_minW input_maxX input_maxY input_maxZ input_maxW)
  ```

  Источник: [SDL_opengles2_gl2ext.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6133) · [glPrimitiveBoundingBox.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPrimitiveBoundingBox.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09d39216e729b4a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L8696)

  **Форма вызова [`glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L8696):**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartIndex(input_index)
  ```

  Источник: [SDL_opengl_glext.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1668) · [Адаптер LMX: image.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8671) · [glPrimitiveRestartIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPrimitiveRestartIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e18656d09f23a5ee).

  **По теме:** [DevDocs: glPrimitiveRestartIndex](https://devdocs.io/opengl~4/glprimitiverestartindex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L8701)

  **Форма вызова [`glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L8701):**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartIndexNV(input_index)
  ```

  Источник: [SDL_opengl_glext.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11179) · [Адаптер LMX: image.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8671) · [gl.xml:20630](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20630)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52693cc02d8d8ac6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L48313)

  **Форма вызова [`glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L48313):**

  ```lm2
  image\gpu\sdl\glPrimitiveRestartNV()
  ```

  Источник: [SDL_opengl_glext.h:11178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11178) · [Адаптер LMX: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4baf1757b3242be8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L8095)

  **Форма вызова [`glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L8095):**

  ```lm2
  image\gpu\sdl\glReplacementCodeubSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13104) · [Адаптер LMX: image.lm2:8090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8090) · [gl.xml:22614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eddd93aaefdce2f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L50213)

  **Форма вызова [`glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L50213):**

  ```lm2
  image\gpu\sdl\glReplacementCodeubvSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13107) · [Адаптер LMX: image.lm2:50208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50208) · [gl.xml:22618](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22618)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a30397f7483ad09c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L50263)

  **Форма вызова [`glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L50263):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuivSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13105) · [Адаптер LMX: image.lm2:50258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50258) · [gl.xml:22766](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e20f950b7c79234b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9619)

  **Форма вызова [`glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L9619):**

  ```lm2
  image\gpu\sdl\glReplacementCodeusSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13103) · [Адаптер LMX: image.lm2:9614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9614) · [gl.xml:22770](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94260e836963ae35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L50303)

  **Форма вызова [`glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L50303):**

  ```lm2
  image\gpu\sdl\glReplacementCodeusvSUN(input_code)
  ```

  Источник: [SDL_opengl_glext.h:13106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13106) · [Адаптер LMX: image.lm2:50298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50298) · [gl.xml:22774](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c97963a5d05325f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-saved-state"></a>
### Сохранение и восстановление атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска групп состояния, сохраняемых в стеке. Pop восстанавливает последнюю запись без аргументов. |

- [`image\gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3665)

  **Форма вызова [`glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3665):**

  ```lm2
  image\gpu\sdl\glClientAttribDefaultEXT(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:7370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7370) · [Адаптер LMX: image.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3660) · [gl.xml:8714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1fd76a95fbeeea0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L48406)

  **Форма вызова [`glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L48406):**

  ```lm2
  image\gpu\sdl\glPopAttrib()
  ```

  Источник: [SDL_opengl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-858) · [Адаптер LMX: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95a74a9e6d4bbfd5).

  **По теме:** [DevDocs: glPopAttrib](https://devdocs.io/opengl~2.1/glpushattrib.xml#glPopAttrib) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L48412)

  1.1

  **Форма вызова [`glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L48412):**

  ```lm2
  image\gpu\sdl\glPopClientAttrib()
  ```

  Источник: [SDL_opengl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-863) · [Адаптер LMX: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_823e3fc557dc5ac5).

  **По теме:** [DevDocs: glPopClientAttrib](https://devdocs.io/opengl~2.1/glpopclientattrib.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L3705)

  **Форма вызова [`glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L3705):**

  ```lm2
  image\gpu\sdl\glPushAttrib(input_mask)
  ```

  Источник: [SDL_opengl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-856) · [Адаптер LMX: image.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3694) · [glPushAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6667c1d214ff446f).

  **По теме:** [DevDocs: glPushAttrib](https://devdocs.io/opengl~2.1/glpushattrib.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L3711)

  1.1

  **Форма вызова [`glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L3711):**

  ```lm2
  image\gpu\sdl\glPushClientAttrib(input_mask)
  ```

  <a id="worked-capi_f030682d4ceed64e"></a>
  **Пример на LMX · `glPushClientAttrib`**

  Посчитаем вызовы `glPushClientAttrib` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPushClientAttrib(mask)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3694) · [glPushClientAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushClientAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f030682d4ceed64e).

  **По теме:** [DevDocs: glPushClientAttrib](https://devdocs.io/opengl~2.1/glpushclientattrib.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3680)

  **Форма вызова [`glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L3680):**

  ```lm2
  image\gpu\sdl\glPushClientAttribDefaultEXT(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7371) · [Адаптер LMX: image.lm2:3660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3660) · [gl.xml:22094](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e7a535b425f489f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-immediate"></a>
### Вершины с цветом и текстурными координатами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Положение вершины. |
| `u`, `v` | Текстурные координаты. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет отдельными компонентами либо упакованным RGBA. |

- [`image\gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L56617)

  **Форма вызова [`sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L56617):**

  ```lm2
  image\gpu\sokol\sgl_v2f(input_x input_y)
  ```

  <a id="worked-capi_ee0973f9dfade5ca"></a>
  **Пример на LMX · `sgl_v2f`**

  Посчитаем вызовы `sgl_v2f` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_v2f(x y)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4160) · [Адаптер LMX: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

  Источник: [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598) · [sokol_gl.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ee0973f9dfade5ca).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:913 (sokol: sgl_v2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

- [`image\gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57240)

  **Форма вызова [`sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57240):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4216) · [Адаптер LMX: image.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232)

  Источник: [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232) · [sokol_gl.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ee9cf01bcb40fc07).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:921 (sokol: sgl_v2f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232)

- [`image\gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57257)

  **Форма вызова [`sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57257):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4195) · [Адаптер LMX: image.lm2:57245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245)

  Источник: [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:57245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245) · [sokol_gl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:57245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7b3d96c9ab68e995).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:918 (sokol: sgl_v2f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:57245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245)

- [`image\gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56633)

  **Форма вызова [`sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56633):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4188) · [Адаптер LMX: image.lm2:56621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621)

  Источник: [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621) · [sokol_gl.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8d045a13c4692322).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:917 (sokol: sgl_v2f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621)

- [`image\gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57276)

  **Форма вызова [`sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57276):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4209) · [Адаптер LMX: image.lm2:57262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262)

  Источник: [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:57262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262) · [sokol_gl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:57262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ab8d458d16e9d1bc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:920 (sokol: sgl_v2f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:57262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262)

- [`image\gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56651)

  **Форма вызова [`sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56651):**

  ```lm2
  image\gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4202) · [Адаптер LMX: image.lm2:56637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637)

  Источник: [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [Адаптер LMX: image.lm2:56637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637) · [sokol_gl.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [Адаптер LMX: image.lm2:56637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_abea34de80cda221).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:919 (sokol: sgl_v2f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [Адаптер LMX: image.lm2:56637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637)

- [`image\gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L56665)

  **Форма вызова [`sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L56665):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4174) · [Адаптер LMX: image.lm2:56655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655)

  Источник: [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:56655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655) · [sokol_gl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:56655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b479e1e61293f51f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:915 (sokol: sgl_v2f_t2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:56655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655)

- [`image\gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57128)

  **Форма вызова [`sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57128):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4286) · [Адаптер LMX: image.lm2:57116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116)

  Источник: [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [Адаптер LMX: image.lm2:57116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116) · [sokol_gl.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [Адаптер LMX: image.lm2:57116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_11d2ce12ede08557).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:931 (sokol: sgl_v2f_t2f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [Адаптер LMX: image.lm2:57116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116)

- [`image\gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57149)

  **Форма вызова [`sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57149):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4265) · [Адаптер LMX: image.lm2:57133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133)

  Источник: [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:57133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133) · [sokol_gl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:57133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2fbd110cbb945a0b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:928 (sokol: sgl_v2f_t2f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:57133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133)

- [`image\gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56685)

  **Форма вызова [`sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56685):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4258) · [Адаптер LMX: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

  Источник: [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669) · [sokol_gl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_583e272cf9f70dba).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:927 (sokol: sgl_v2f_t2f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

- [`image\gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57172)

  **Форма вызова [`sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57172):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4279) · [Адаптер LMX: image.lm2:57154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154)

  Источник: [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:57154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154) · [sokol_gl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:57154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_78cb902f46d32a3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:930 (sokol: sgl_v2f_t2f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:57154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154)

- [`image\gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56707)

  **Форма вызова [`sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56707):**

  ```lm2
  image\gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4272) · [Адаптер LMX: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689)

  Источник: [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689) · [sokol_gl.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d331c9a0e1f74b92).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:929 (sokol: sgl_v2f_t2f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689)

- [`image\gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L56733)

  **Форма вызова [`sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L56733):**

  ```lm2
  image\gpu\sokol\sgl_v3f(input_x input_y input_z)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4167) · [Адаптер LMX: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

  Источник: [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [Адаптер LMX: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711) · [sokol_gl.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [Адаптер LMX: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_df8294107bc0a349).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:914 (sokol: sgl_v3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [Адаптер LMX: image.lm2:56711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

- [`image\gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57187)

  **Форма вызова [`sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57187):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4251) · [Адаптер LMX: image.lm2:57177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177)

  Источник: [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [Адаптер LMX: image.lm2:57177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177) · [sokol_gl.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [Адаптер LMX: image.lm2:57177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7c328b4e009137b6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:926 (sokol: sgl_v3f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [Адаптер LMX: image.lm2:57177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177)

- [`image\gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57206)

  **Форма вызова [`sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57206):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4230) · [Адаптер LMX: image.lm2:57192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192)

  Источник: [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [Адаптер LMX: image.lm2:57192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192) · [sokol_gl.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [Адаптер LMX: image.lm2:57192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9151ab5016ca9ec6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:923 (sokol: sgl_v3f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [Адаптер LMX: image.lm2:57192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192)

- [`image\gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56751)

  **Форма вызова [`sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56751):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4223) · [Адаптер LMX: image.lm2:56737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737)

  Источник: [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:56737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737) · [sokol_gl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:56737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e23b7a6f6bb414dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:922 (sokol: sgl_v3f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:56737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737)

- [`image\gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57227)

  **Форма вызова [`sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57227):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4244) · [Адаптер LMX: image.lm2:57211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211)

  Источник: [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:57211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211) · [sokol_gl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:57211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4502c67976148b31).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:925 (sokol: sgl_v3f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:57211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211)

- [`image\gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56771)

  **Форма вызова [`sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56771):**

  ```lm2
  image\gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4237) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_gl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_83a049ad7a835517).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:924 (sokol: sgl_v3f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

- [`image\gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L56787)

  **Форма вызова [`sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L56787):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4181) · [Адаптер LMX: image.lm2:56775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775)

  Источник: [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:56775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775) · [sokol_gl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:56775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_afb5342e99a5276d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:916 (sokol: sgl_v3f_t2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:56775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775)

- [`image\gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57012)

  **Форма вызова [`sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L57012):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4321) · [Адаптер LMX: image.lm2:56998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998)

  Источник: [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:56998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998) · [sokol_gl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:56998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a56160733d4fb787).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:936 (sokol: sgl_v3f_t2f_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:56998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998)

- [`image\gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57035)

  **Форма вызова [`sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L57035):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4300) · [Адаптер LMX: image.lm2:57017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017)

  Источник: [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:57017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017) · [sokol_gl.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:57017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a103bb96d11440e5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:933 (sokol: sgl_v3f_t2f_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:57017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017)

- [`image\gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56809)

  **Форма вызова [`sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L56809):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4293) · [Адаптер LMX: image.lm2:56791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791)

  Источник: [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:56791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791) · [sokol_gl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:56791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_91a8ec0d9f572b51).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:932 (sokol: sgl_v3f_t2f_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:56791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791)

- [`image\gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57060)

  **Форма вызова [`sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L57060):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4314) · [Адаптер LMX: image.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040)

  Источник: [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040) · [sokol_gl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d101696a3288d0a9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:935 (sokol: sgl_v3f_t2f_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040)

- [`image\gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56833)

  **Форма вызова [`sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L56833):**

  ```lm2
  image\gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4307) · [Адаптер LMX: image.lm2:56813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813)

  Источник: [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [Адаптер LMX: image.lm2:56813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813) · [sokol_gl.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [Адаптер LMX: image.lm2:56813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d6c4bdebb1fcffcc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:934 (sokol: sgl_v3f_t2f_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [Адаптер LMX: image.lm2:56813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
