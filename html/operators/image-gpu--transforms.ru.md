# Координаты и преобразования

Координаты и преобразования — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L54962) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2661) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-transforms"></a>
## Координаты и преобразования

Преобразования меняют систему координат; viewport задаёт область вывода, scissor ограничивает запись прямоугольником. Матрицу, размер области и единицы координат выбирайте согласованно.

Значения для viewport 800 × 600 и вложенной области scissor. Эти структуры содержат параметры, которые затем получает графический метод.

```lmx
Viewport:
    int:
        x := 0
        y := 0
        width := 800
        height := 600

Scissor:
    int:
        x := 100
        y := 50
        width := 200
        height := 150
```

<a id="family-transforms-viewport"></a>
### Viewport и scissor

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `width`, `height`, `w`, `h`, `left`, `bottom`, `v`, `viewport`, `scissor` | Начало и размеры viewport/scissor, отдельно или в структуре/массиве. Они задаются в координатах цели рисования. |
| `first`, `count`, `index`, `gpu` | Первый viewport, число последовательных областей, индекс одной области или GPU. |
| `render_pass`, `cb`, `origin_top_left` | Графический проход/командный буфер и выбор начала координат в левом верхнем углу. |
| `xcoeff`, `ycoeff` | Коэффициенты коррекции viewport по двум осям. |

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L44911)

  Устанавливает текущее состояние ножниц в командном buffer.

  **Форма вызова [`SDL_SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L44911):**

  ```lm2
  image\gpu\sdl\SetGPUScissor(input_render_pass input_scissor)
  ```

  <a id="worked-capi_351edea5ef675107"></a>
  **Пример на LMX · `SDL_SetGPUScissor`**

  Вызовем `SetGPUScissor` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\SetGPUScissor(render_pass scissor)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1966)

  Источник: [SDL_gpu.h:3316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3316) · [Адаптер LMX: image.lm2:44904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44904) · [SDL_gpu.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3324) · [Адаптер LMX: image.lm2:44904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_351edea5ef675107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUScissor](https://wiki.libsdl.org/SDL3/SDL_SetGPUScissor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L44899)

  Устанавливает текущее состояние viewport в command buffer.

  **Форма вызова [`SDL_SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L44899):**

  ```lm2
  image\gpu\sdl\SetGPUViewport(input_render_pass input_viewport)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1938)

  Источник: [SDL_gpu.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3304) · [Адаптер LMX: image.lm2:44892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44892) · [SDL_gpu.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3312) · [Адаптер LMX: image.lm2:44892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44892)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_990fc23d2f0fa137).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUViewport](https://wiki.libsdl.org/SDL3/SDL_SetGPUViewport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41935)

  **Форма вызова [`glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41935):**

  ```lm2
  image\gpu\sdl\glMulticastScissorArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:9816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9816) · [Адаптер LMX: image.lm2:41925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41925) · [gl.xml:19269](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be8af08240e28906).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41920)

  **Форма вызова [`glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L41920):**

  ```lm2
  image\gpu\sdl\glMulticastViewportArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:9814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9814) · [Адаптер LMX: image.lm2:41910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41910) · [gl.xml:19276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f6cc2075399c7de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L41328)

  **Форма вызова [`glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L41328):**

  ```lm2
  image\gpu\sdl\glMulticastViewportPositionWScaleNVX(input_gpu input_index input_xcoeff input_ycoeff)
  ```

  Источник: [SDL_opengl_glext.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9815) · [Адаптер LMX: image.lm2:41319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41319) · [gl.xml:19283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_744ff04aff94a034).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L27456)

  **Форма вызова [`glScissor`](../../docs/core_catalog/bindings/image.lm2#L27456):**

  ```lm2
  image\gpu\sdl\glScissor(input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-825) · [Адаптер LMX: image.lm2:27445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27445) · [glScissor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76b1bb012cfefc12).

  **По теме:** [DevDocs: glScissor](https://devdocs.io/opengl~4/glscissor.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L40162)

  **Форма вызова [`glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L40162):**

  ```lm2
  image\gpu\sdl\glScissorArrayv(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2311) · [Адаптер LMX: image.lm2:40152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40152) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59ad89ba04c3e047).

  **По теме:** [DevDocs: glScissorArrayv](https://devdocs.io/opengl~4/glscissorarray.xhtml#glScissorArrayv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L40183)

  **Форма вызова [`glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L40183):**

  ```lm2
  image\gpu\sdl\glScissorArrayvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3739) · [Адаптер LMX: image.lm2:40173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40173) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09c69453404b3d1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L40191)

  **Форма вызова [`glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L40191):**

  ```lm2
  image\gpu\sdl\glScissorArrayvOES(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-779) · [Адаптер LMX: image.lm2:40173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40173) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d857a4fbd25c24fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L40169)

  **Форма вызова [`glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L40169):**

  ```lm2
  image\gpu\sdl\glScissorExclusiveArrayvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:11349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11349) · [Адаптер LMX: image.lm2:40152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40152) · [gl.xml:23035](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23035)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74e10a321ac06215).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L27441)

  **Форма вызова [`glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L27441):**

  ```lm2
  image\gpu\sdl\glScissorExclusiveNV(input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:11348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11348) · [Адаптер LMX: image.lm2:27432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27432) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ae57719af57dbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L37296)

  **Форма вызова [`glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L37296):**

  ```lm2
  image\gpu\sdl\glScissorIndexed(input_index input_left input_bottom input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2312) · [Адаптер LMX: image.lm2:37285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37285) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09f0ae7c91b1d2b2).

  **По теме:** [DevDocs: glScissorIndexed](https://devdocs.io/opengl~4/glscissorindexed.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L37311)

  **Форма вызова [`glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L37311):**

  ```lm2
  image\gpu\sdl\glScissorIndexedNV(input_index input_left input_bottom input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3740) · [Адаптер LMX: image.lm2:37300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37300) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a56ddfaf95a65b0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L37320)

  **Форма вызова [`glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L37320):**

  ```lm2
  image\gpu\sdl\glScissorIndexedOES(input_index input_left input_bottom input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:37300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37300) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71aefafcdde57300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L42984)

  **Форма вызова [`glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L42984):**

  ```lm2
  image\gpu\sdl\glScissorIndexedv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2313) · [Адаптер LMX: image.lm2:42976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42976) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efef9609c2e2c68d).

  **По теме:** [DevDocs: glScissorIndexedv](https://devdocs.io/opengl~4/glscissorindexed.xhtml#glScissorIndexedv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L43080)

  **Форма вызова [`glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L43080):**

  ```lm2
  image\gpu\sdl\glScissorIndexedvNV(input_index input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3741) · [Адаптер LMX: image.lm2:43072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43072) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7e46c86e270cc1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L43087)

  **Форма вызова [`glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L43087):**

  ```lm2
  image\gpu\sdl\glScissorIndexedvOES(input_index input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:43072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43072) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8aad921febdd29a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L27466)

  **Форма вызова [`glViewport`](../../docs/core_catalog/bindings/image.lm2#L27466):**

  ```lm2
  image\gpu\sdl\glViewport(input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:27445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27445) · [glViewport.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewport.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea06f3e35a61e3f5).

  **По теме:** [DevDocs: glViewport](https://devdocs.io/opengl~4/glviewport.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L40031)

  **Форма вызова [`glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L40031):**

  ```lm2
  image\gpu\sdl\glViewportArrayv(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2308) · [Адаптер LMX: image.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40022) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32f4ea19a7d44d17).

  **По теме:** [DevDocs: glViewportArrayv](https://devdocs.io/opengl~4/glviewportarray.xhtml#glViewportArrayv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L40058)

  **Форма вызова [`glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L40058):**

  ```lm2
  image\gpu\sdl\glViewportArrayvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3736) · [Адаптер LMX: image.lm2:40035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40035) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54646a04d2e1c014).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L40065)

  **Форма вызова [`glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L40065):**

  ```lm2
  image\gpu\sdl\glViewportArrayvOES(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-776) · [Адаптер LMX: image.lm2:40035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40035) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85747f09a58eb85a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L35616)

  **Форма вызова [`glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L35616):**

  ```lm2
  image\gpu\sdl\glViewportIndexedf(input_index input_x input_y input_w input_h)
  ```

  Источник: [SDL_opengl_glext.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2309) · [Адаптер LMX: image.lm2:35602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35602) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_306402e52fc437c1).

  **По теме:** [DevDocs: glViewportIndexedf](https://devdocs.io/opengl~4/glviewportindexed.xhtml#glViewportIndexedf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L35634)

  **Форма вызова [`glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L35634):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfNV(input_index input_x input_y input_w input_h)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3737) · [Адаптер LMX: image.lm2:35620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35620) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c478ee3a85295a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L35647)

  **Форма вызова [`glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L35647):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfOES(input_index input_x input_y input_w input_h)
  ```

  Источник: [SDL_opengles2_gl2ext.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-777) · [Адаптер LMX: image.lm2:35620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35620) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db7ac86be835a5f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L42911)

  **Форма вызова [`glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L42911):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:2310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2310) · [Адаптер LMX: image.lm2:42819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42819) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86dcef32980d62e3).

  **По теме:** [DevDocs: glViewportIndexedfv](https://devdocs.io/opengl~4/glviewportindexed.xhtml#glViewportIndexedfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L42923)

  **Форма вызова [`glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L42923):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvNV(input_index input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3738) · [Адаптер LMX: image.lm2:42915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42915) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73c3083a2e9ae903).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L42930)

  **Форма вызова [`glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L42930):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvOES(input_index input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-778) · [Адаптер LMX: image.lm2:42915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42915) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0da1d044b089a2d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L35542)

  **Форма вызова [`glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L35542):**

  ```lm2
  image\gpu\sdl\glViewportPositionWScaleNV(input_index input_xcoeff input_ycoeff)
  ```

  Источник: [SDL_opengl_glext.h:9993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9993) · [Адаптер LMX: image.lm2:35534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35534) · [gl.xml:29221](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbb46f0171d8c85e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L56146)

  записать команду apply-viewport (integer вариант)

  **Форма вызова [`scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L56146):**

  ```lm2
  image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1321) · [Адаптер LMX: image.lm2:56123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56123)

  Источник: [sokol_cmdbuf.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-417) · [Адаптер LMX: image.lm2:56123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56123) · [sokol_cmdbuf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-418) · [Адаптер LMX: image.lm2:56123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56123)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5d0e3812176532b4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L56075)

  записать команду apply-viewport (вариант float)

  **Форма вызова [`scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L56075):**

  ```lm2
  image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1331) · [Адаптер LMX: image.lm2:56052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56052)

  Источник: [sokol_cmdbuf.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-419) · [Адаптер LMX: image.lm2:56052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56052) · [sokol_cmdbuf.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-420) · [Адаптер LMX: image.lm2:56052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8f6b065fa88c7568).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L55915)

  **Форма вызова [`sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L55915):**

  ```lm2
  image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29566) · [Адаптер LMX: image.lm2:55897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55897)

  Источник: [sokol_gfx.h:6312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6312) · [Адаптер LMX: image.lm2:55897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55897)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fbde6b549d6a895c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6312 (sokol: sg_apply_viewport)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6312) · [Адаптер LMX: image.lm2:55897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55897)

- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L55725)

  **Форма вызова [`sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L55725):**

  ```lm2
  image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29581) · [Адаптер LMX: image.lm2:55707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55707)

  Источник: [sokol_gfx.h:6313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6313) · [Адаптер LMX: image.lm2:55707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55707)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b8ac36f1eb9b01b3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6313 (sokol: sg_apply_viewportf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6313) · [Адаптер LMX: image.lm2:55707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55707)

- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L55893)

  **Форма вызова [`sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L55893):**

  ```lm2
  image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3901) · [Адаптер LMX: image.lm2:55875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55875)

  Источник: [sokol_gl.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-863) · [Адаптер LMX: image.lm2:55875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6d7c8c06e2cf9134).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:863 (sokol: sgl_viewport)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-863) · [Адаптер LMX: image.lm2:55875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55875)

- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L55703)

  **Форма вызова [`sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L55703):**

  ```lm2
  image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3920) · [Адаптер LMX: image.lm2:55685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55685)

  Источник: [sokol_gl.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:55685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55685)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ca2b1b2fbbae3085).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:864 (sokol: sgl_viewportf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:55685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55685)

<a id="family-transforms-matrix"></a>
### Матрицы и стек преобразований

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `matrix`, `transform` | Матрица преобразования; варианты Load заменяют текущую матрицу, Mult умножают её на переданную. |
| `mode`, `matrixMode`, `target`, `index`, `indices`, `size`, `address` | Выбор матричного стека/палитры, индекс или массив индексов и адрес матрицы для запроса. |
| `x`, `y`, `z`, `angle` | Перенос/масштаб по осям либо ось и угол поворота. В glRotate угол задаётся в градусах. |
| `left`, `right`, `bottom`, `top`, `zNear`, `zFar` | Границы проекционного объёма. |
| `pname`, `params`, `mantissa`, `exponent` | Выбранная матрица/свойство и выходные компоненты; запрос fixed-point матрицы возвращает мантиссы и показатели отдельно. |

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L7110)

  **Форма вызова [`glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L7110):**

  ```lm2
  image\gpu\sdl\glCurrentPaletteMatrixARB(input_index)
  ```

  Источник: [SDL_opengl_glext.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3980) · [Адаптер LMX: image.lm2:7105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7105) · [gl.xml:10564](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4aaacbd352152e81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L23325)

  **Форма вызова [`glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L23325):**

  ```lm2
  image\gpu\sdl\glGetTrackMatrixivNV(input_target input_address input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12091) · [Адаптер LMX: image.lm2:23314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23314) · [gl.xml:15737](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15737)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cada34454d83f9f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L46705)

  **Форма вызова [`glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L46705):**

  ```lm2
  image\gpu\sdl\glLoadIdentity()
  ```

  Источник: [SDL_opengl.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf2c5410693e72f6).

  **По теме:** [DevDocs: glLoadIdentity](https://devdocs.io/opengl~2.1/glloadidentity.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L47424)

  **Форма вызова [`glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L47424):**

  ```lm2
  image\gpu\sdl\glLoadMatrixd(input_m)
  ```

  Источник: [SDL_opengl.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:47418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47418) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92791e268cf7d482).

  **По теме:** [DevDocs: glLoadMatrixd](https://devdocs.io/opengl~2.1/glloadmatrix.xml#glLoadMatrixd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47809)

  **Форма вызова [`glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47809):**

  ```lm2
  image\gpu\sdl\glLoadMatrixf(input_m)
  ```

  Источник: [SDL_opengl.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47803) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a67a5ce60d961614).

  **По теме:** [DevDocs: glLoadMatrixf](https://devdocs.io/opengl~2.1/glloadmatrix.xml#glLoadMatrixf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47712)

  **Форма вызова [`glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47712):**

  ```lm2
  image\gpu\sdl\glLoadMatrixxOES(input_m)
  ```

  Источник: [SDL_opengl_glext.h:5543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5543) · [Адаптер LMX: image.lm2:47707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47707) · [gl.xml:17363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df71ba893e9b1959).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10575)

  **Форма вызова [`glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10575):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixd(input_m)
  ```

  Источник: [SDL_opengl.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2792) · [Адаптер LMX: image.lm2:10569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10569) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_990ff1934328b521).

  **По теме:** [DevDocs: glLoadTransposeMatrixd](https://devdocs.io/opengl~2.1/glloadtransposematrix.xml#glLoadTransposeMatrixd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L47408)

  **Форма вызова [`glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L47408):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixdARB(input_m)
  ```

  Источник: [SDL_opengl_glext.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4899) · [Адаптер LMX: image.lm2:47402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47402) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67fab33c3c73495e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10592)

  **Форма вызова [`glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10592):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixf(input_m)
  ```

  Источник: [SDL_opengl.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2794) · [Адаптер LMX: image.lm2:10586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10586) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_020df8f2f183ce73).

  **По теме:** [DevDocs: glLoadTransposeMatrixf](https://devdocs.io/opengl~2.1/glloadtransposematrix.xml#glLoadTransposeMatrixf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47793)

  **Форма вызова [`glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47793):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixfARB(input_m)
  ```

  Источник: [SDL_opengl_glext.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4898) · [Адаптер LMX: image.lm2:47787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47787) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_685fa3510c08c6d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47717)

  **Форма вызова [`glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47717):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixxOES(input_m)
  ```

  Источник: [SDL_opengl_glext.h:5584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5584) · [Адаптер LMX: image.lm2:47707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47707) · [gl.xml:17401](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_322066f797d704d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L13135)

  **Форма вызова [`glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L13135):**

  ```lm2
  image\gpu\sdl\glMatrixFrustumEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Источник: [SDL_opengl_glext.h:7366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7366) · [Адаптер LMX: image.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13123) · [gl.xml:17778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a93d994a2172bab8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L28782)

  **Форма вызова [`glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L28782):**

  ```lm2
  image\gpu\sdl\glMatrixIndexubvARB(input_size input_indices)
  ```

  Источник: [SDL_opengl_glext.h:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3981) · [Адаптер LMX: image.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28775) · [gl.xml:17802](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01526a460b616017).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L28805)

  **Форма вызова [`glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L28805):**

  ```lm2
  image\gpu\sdl\glMatrixIndexuivARB(input_size input_indices)
  ```

  Источник: [SDL_opengl_glext.h:3983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3983) · [Адаптер LMX: image.lm2:28798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28798) · [gl.xml:17808](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932059093bb0b027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L28828)

  **Форма вызова [`glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L28828):**

  ```lm2
  image\gpu\sdl\glMatrixIndexusvARB(input_size input_indices)
  ```

  Источник: [SDL_opengl_glext.h:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3982) · [Адаптер LMX: image.lm2:28821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28821) · [gl.xml:17814](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17814)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50fa55e57783c998).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25645)

  **Форма вызова [`glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25645):**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x2fNV(input_matrixMode input_m)
  ```

  Источник: [SDL_opengl_glext.h:11088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11088) · [Адаптер LMX: image.lm2:25638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25638) · [gl.xml:17820](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17820)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78b6f6f7978eac17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25651)

  **Форма вызова [`glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25651):**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x3fNV(input_matrixMode input_m)
  ```

  Источник: [SDL_opengl_glext.h:11089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11089) · [Адаптер LMX: image.lm2:25638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25638) · [gl.xml:17825](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17825)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6f7c2a39167ff95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L5022)

  **Форма вызова [`glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L5022):**

  ```lm2
  image\gpu\sdl\glMatrixLoadIdentityEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7359) · [Адаптер LMX: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5001) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_669d30ebefd91f79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25657)

  **Форма вызова [`glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25657):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTranspose3x3fNV(input_matrixMode input_m)
  ```

  Источник: [SDL_opengl_glext.h:11090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11090) · [Адаптер LMX: image.lm2:25638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25638) · [gl.xml:17834](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17834)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd701296980d4978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L25421)

  **Форма вызова [`glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L25421):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposedEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7454) · [Адаптер LMX: image.lm2:25414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25414) · [gl.xml:17839](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17839)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e1ec3fb2f8385c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25686)

  **Форма вызова [`glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25686):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposefEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7453) · [Адаптер LMX: image.lm2:25679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25679) · [gl.xml:17844](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17844)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2f22b038094880b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L25427)

  **Форма вызова [`glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L25427):**

  ```lm2
  image\gpu\sdl\glMatrixLoaddEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7356) · [Адаптер LMX: image.lm2:25414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25414) · [gl.xml:17849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17849)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09757bcd16b48d84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L25692)

  **Форма вызова [`glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L25692):**

  ```lm2
  image\gpu\sdl\glMatrixLoadfEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7355) · [Адаптер LMX: image.lm2:25679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25679) · [gl.xml:17854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_157d9d7af896c94a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L5104)

  Трансформация

  **Форма вызова [`glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L5104):**

  ```lm2
  image\gpu\sdl\glMatrixMode(input_mode)
  ```

  <a id="worked-capi_507b59813c4fb107"></a>
  **Пример на LMX · `glMatrixMode`**

  Вызовем `glMatrixMode` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glMatrixMode(mode)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5061) · [SDL_opengl.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-905) · [Адаптер LMX: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_507b59813c4fb107).

  **По теме:** [DevDocs: glMatrixMode](https://devdocs.io/opengl~2.1/glmatrixmode.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25663)

  **Форма вызова [`glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L25663):**

  ```lm2
  image\gpu\sdl\glMatrixMult3x2fNV(input_matrixMode input_m)
  ```

  Источник: [SDL_opengl_glext.h:11091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11091) · [Адаптер LMX: image.lm2:25638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25638) · [gl.xml:17864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b86b99784b4e7f27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25669)

  **Форма вызова [`glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25669):**

  ```lm2
  image\gpu\sdl\glMatrixMult3x3fNV(input_matrixMode input_m)
  ```

  Источник: [SDL_opengl_glext.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11092) · [Адаптер LMX: image.lm2:25638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25638) · [gl.xml:17869](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17869)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b30e3b9b759da3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25675)

  **Форма вызова [`glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L25675):**

  ```lm2
  image\gpu\sdl\glMatrixMultTranspose3x3fNV(input_matrixMode input_m)
  ```

  Источник: [SDL_opengl_glext.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11093) · [Адаптер LMX: image.lm2:25638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25638) · [gl.xml:17874](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f934e64ea2295729).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L25433)

  **Форма вызова [`glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L25433):**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposedEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7456) · [Адаптер LMX: image.lm2:25414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25414) · [gl.xml:17879](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1743660f19348c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25698)

  **Форма вызова [`glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L25698):**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposefEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7455) · [Адаптер LMX: image.lm2:25679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25679) · [gl.xml:17884](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1af185071ad5ac20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L25439)

  **Форма вызова [`glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L25439):**

  ```lm2
  image\gpu\sdl\glMatrixMultdEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7358) · [Адаптер LMX: image.lm2:25414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25414) · [gl.xml:17889](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17889)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_173af8ad726e9e85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L25704)

  **Форма вызова [`glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L25704):**

  ```lm2
  image\gpu\sdl\glMatrixMultfEXT(input_mode input_m)
  ```

  Источник: [SDL_opengl_glext.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7357) · [Адаптер LMX: image.lm2:25679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25679) · [gl.xml:17894](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17894)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5049ff2d685e65cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L13146)

  **Форма вызова [`glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L13146):**

  ```lm2
  image\gpu\sdl\glMatrixOrthoEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Источник: [SDL_opengl_glext.h:7367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7367) · [Адаптер LMX: image.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13123) · [gl.xml:17899](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17899)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7586cd2476c0ba02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L5027)

  **Форма вызова [`glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L5027):**

  ```lm2
  image\gpu\sdl\glMatrixPopEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7368) · [Адаптер LMX: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5001) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_654c1277979658b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L5032)

  **Форма вызова [`glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L5032):**

  ```lm2
  image\gpu\sdl\glMatrixPushEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7369) · [Адаптер LMX: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5001) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef3b38e471f53ed4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L13069)

  **Форма вызова [`glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L13069):**

  ```lm2
  image\gpu\sdl\glMatrixRotatedEXT(input_mode input_angle input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7361) · [Адаптер LMX: image.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13059) · [gl.xml:17917](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_450a6c12ccdac47f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18375)

  **Форма вызова [`glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18375):**

  ```lm2
  image\gpu\sdl\glMatrixRotatefEXT(input_mode input_angle input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7360) · [Адаптер LMX: image.lm2:18365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18365) · [gl.xml:17925](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa144613950d2b74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L12989)

  **Форма вызова [`glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L12989):**

  ```lm2
  image\gpu\sdl\glMatrixScaledEXT(input_mode input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7363) · [Адаптер LMX: image.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12980) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c905a455e4054eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L18295)

  **Форма вызова [`glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L18295):**

  ```lm2
  image\gpu\sdl\glMatrixScalefEXT(input_mode input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7362) · [Адаптер LMX: image.lm2:18286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18286) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2b40cd1ad74f76b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L12997)

  **Форма вызова [`glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L12997):**

  ```lm2
  image\gpu\sdl\glMatrixTranslatedEXT(input_mode input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7365) · [Адаптер LMX: image.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12980) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40518710624739d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18303)

  **Форма вызова [`glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L18303):**

  ```lm2
  image\gpu\sdl\glMatrixTranslatefEXT(input_mode input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7364) · [Адаптер LMX: image.lm2:18286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18286) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7099ebf98e674113).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L47430)

  **Форма вызова [`glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L47430):**

  ```lm2
  image\gpu\sdl\glMultMatrixd(input_m)
  ```

  Источник: [SDL_opengl.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:47418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47418) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab110b82618623d8).

  **По теме:** [DevDocs: glMultMatrixd](https://devdocs.io/opengl~2.1/glmultmatrix.xml#glMultMatrixd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47815)

  **Форма вызова [`glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L47815):**

  ```lm2
  image\gpu\sdl\glMultMatrixf(input_m)
  ```

  Источник: [SDL_opengl.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47803) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b220b16a5021bee4).

  **По теме:** [DevDocs: glMultMatrixf](https://devdocs.io/opengl~2.1/glmultmatrix.xml#glMultMatrixf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47722)

  **Форма вызова [`glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47722):**

  ```lm2
  image\gpu\sdl\glMultMatrixxOES(input_m)
  ```

  Источник: [SDL_opengl_glext.h:5546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5546) · [Адаптер LMX: image.lm2:47707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47707) · [gl.xml:18036](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18036)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51bf0aecbb7b77fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10581)

  **Форма вызова [`glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L10581):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixd(input_m)
  ```

  Источник: [SDL_opengl.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2796) · [Адаптер LMX: image.lm2:10569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10569) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c59bf0e175e4e42).

  **По теме:** [DevDocs: glMultTransposeMatrixd](https://devdocs.io/opengl~2.1/glmulttransposematrix.xml#glMultTransposeMatrixd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L47414)

  **Форма вызова [`glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L47414):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixdARB(input_m)
  ```

  Источник: [SDL_opengl_glext.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4901) · [Адаптер LMX: image.lm2:47402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47402) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40bc02e251781a05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10598)

  **Форма вызова [`glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L10598):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixf(input_m)
  ```

  Источник: [SDL_opengl.h:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2798) · [Адаптер LMX: image.lm2:10586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10586) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21797f4b6f035bc8).

  **По теме:** [DevDocs: glMultTransposeMatrixf](https://devdocs.io/opengl~2.1/glmulttransposematrix.xml#glMultTransposeMatrixf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47799)

  **Форма вызова [`glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L47799):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixfARB(input_m)
  ```

  Источник: [SDL_opengl_glext.h:4900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4900) · [Адаптер LMX: image.lm2:47787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47787) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dcca8edbc01055a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47727)

  **Форма вызова [`glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L47727):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixxOES(input_m)
  ```

  Источник: [SDL_opengl_glext.h:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5589) · [Адаптер LMX: image.lm2:47707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47707) · [gl.xml:18058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbf5c53d0e13982a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L46721)

  **Форма вызова [`glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L46721):**

  ```lm2
  image\gpu\sdl\glPopMatrix()
  ```

  Источник: [SDL_opengl.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2adb746e2a86885).

  **По теме:** [DevDocs: glPopMatrix](https://devdocs.io/opengl~2.1/glpushmatrix.xml#glPopMatrix) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L46731)

  **Форма вызова [`glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L46731):**

  ```lm2
  image\gpu\sdl\glPushMatrix()
  ```

  Источник: [SDL_opengl.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c56b506bf5f4d16e).

  **По теме:** [DevDocs: glPushMatrix](https://devdocs.io/opengl~2.1/glpushmatrix.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L23191)

  **Форма вызова [`glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L23191):**

  ```lm2
  image\gpu\sdl\glTrackMatrixNV(input_target input_address input_matrix input_transform)
  ```

  Источник: [SDL_opengl_glext.h:12105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12105) · [Адаптер LMX: image.lm2:23181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23181) · [gl.xml:25680](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f40730b0ef504cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L57297)

  **Форма вызова [`sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L57297):**

  ```lm2
  image\gpu\sokol\sgl_load_identity()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4352) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e6ea5810975c532d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:882 (sokol: sgl_load_identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L55081)

  **Форма вызова [`sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L55081):**

  ```lm2
  image\gpu\sokol\sgl_load_matrix(input_m)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4362) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  Источник: [sokol_gl.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_114204db07b44085).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:883 (sokol: sgl_load_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L55086)

  **Форма вызова [`sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L55086):**

  ```lm2
  image\gpu\sokol\sgl_load_transpose_matrix(input_m)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4372) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  Источник: [sokol_gl.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_52ab74fe47b08481).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:884 (sokol: sgl_load_transpose_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L57303)

  function матричного stack

  **Форма вызова [`sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L57303):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_modelview()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4328) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-878) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_gl.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2c03cdfe2596e14).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:879 (sokol: sgl_matrix_mode_modelview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L57308)

  **Форма вызова [`sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L57308):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_projection()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4336) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80f250092446b22c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:880 (sokol: sgl_matrix_mode_projection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L55091)

  **Форма вызова [`sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L55091):**

  ```lm2
  image\gpu\sokol\sgl_mult_matrix(input_m)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4382) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  Источник: [sokol_gl.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-885) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1390ad21c9340cb8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:885 (sokol: sgl_mult_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-885) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L55096)

  **Форма вызова [`sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L55096):**

  ```lm2
  image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4393) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  Источник: [sokol_gl.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-886) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e4783de7923e0a49).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:886 (sokol: sgl_mult_transpose_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-886) · [Адаптер LMX: image.lm2:55077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55077)

- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L57318)

  **Форма вызова [`sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L57318):**

  ```lm2
  image\gpu\sokol\sgl_pop_matrix()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4494) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ab7cd9c4a2056b1a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:895 (sokol: sgl_pop_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L57328)

  **Форма вызова [`sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L57328):**

  ```lm2
  image\gpu\sokol\sgl_push_matrix()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4475) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5107f3af15bbc6e2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:894 (sokol: sgl_push_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L43806)

  **Форма вызова [`glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L43806):**

  ```lm2
  image\gpu\sdl\glQueryMatrixxOES(input_mantissa input_exponent)
  ```

  Источник: [SDL_opengl_glext.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5635) · [Адаптер LMX: image.lm2:43799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43799) · [gl.xml:22138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5b41173fa916076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-transforms-projection"></a>
### Проекция и преобразование координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Границы левой/правой, нижней/верхней плоскостей проекционного объёма. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Ближняя и дальняя плоскости отсечения. |
| `fov_y`, `aspect` | Вертикальный угол обзора и отношение ширины viewport к высоте. В sgl_perspective угол задаётся в радианах. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Угол и ось поворота либо компоненты переноса/масштаба. angle_rad — радианы; glRotate принимает градусы. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L4392)

  **Форма вызова [`glFrustum`](../../docs/core_catalog/bindings/image.lm2#L4392):**

  ```lm2
  image\gpu\sdl\glFrustum(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Источник: [SDL_opengl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-911) · [Адаптер LMX: image.lm2:4380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4380) · [glFrustum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFrustum.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9347509ba1b2c7f0).

  **По теме:** [DevDocs: glFrustum](https://devdocs.io/opengl~2.1/glfrustum.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L6148)

  **Форма вызова [`glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L6148):**

  ```lm2
  image\gpu\sdl\glFrustumfOES(input_l input_r input_b input_t input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5657) · [Адаптер LMX: image.lm2:6138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6138) · [gl.xml:12789](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9556ab7f07f056f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L5722)

  **Форма вызова [`glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L5722):**

  ```lm2
  image\gpu\sdl\glFrustumxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5533) · [Адаптер LMX: image.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5712) · [gl.xml:12808](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be6fa2e16c517a55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L4404)

  **Форма вызова [`glOrtho`](../../docs/core_catalog/bindings/image.lm2#L4404):**

  ```lm2
  image\gpu\sdl\glOrtho(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Источник: [SDL_opengl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-907) · [Адаптер LMX: image.lm2:4380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4380) · [glOrtho.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glOrtho.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7ae7f750ef3665c).

  **По теме:** [DevDocs: glOrtho](https://devdocs.io/opengl~2.1/glortho.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L6158)

  **Форма вызова [`glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L6158):**

  ```lm2
  image\gpu\sdl\glOrthofOES(input_l input_r input_b input_t input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5659) · [Адаптер LMX: image.lm2:6138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6138) · [gl.xml:19959](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19959)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_582d2da20de94d6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L5732)

  **Форма вызова [`glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L5732):**

  ```lm2
  image\gpu\sdl\glOrthoxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5549) · [Адаптер LMX: image.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5712) · [gl.xml:19978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fcbad0b99a280a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L4323)

  **Форма вызова [`glRotated`](../../docs/core_catalog/bindings/image.lm2#L4323):**

  ```lm2
  image\gpu\sdl\glRotated(input_angle input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:4315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4315) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_037d79f0f329f1e3).

  **По теме:** [DevDocs: glRotated](https://devdocs.io/opengl~2.1/glrotate.xml#glRotated) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L6016)

  **Форма вызова [`glRotatef`](../../docs/core_catalog/bindings/image.lm2#L6016):**

  ```lm2
  image\gpu\sdl\glRotatef(input_angle input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6008) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66b57e5494625f3a).

  **По теме:** [DevDocs: glRotatef](https://devdocs.io/opengl~2.1/glrotate.xml#glRotatef) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L5680)

  **Форма вызова [`glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L5680):**

  ```lm2
  image\gpu\sdl\glRotatexOES(input_angle input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5553) · [Адаптер LMX: image.lm2:5672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5672) · [gl.xml:22850](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22850)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41abffb3c5d96898).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L4640)

  **Форма вызова [`glScaled`](../../docs/core_catalog/bindings/image.lm2#L4640):**

  ```lm2
  image\gpu\sdl\glScaled(input_x input_y input_z)
  ```

  <a id="worked-capi_91dcff622fea147c"></a>
  **Пример на LMX · `glScaled`**

  Посчитаем вызовы `glScaled` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glScaled(x y z)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:4626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4626) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91dcff622fea147c).

  **По теме:** [DevDocs: glScaled](https://devdocs.io/opengl~2.1/glscale.xml#glScaled) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L6718)

  **Форма вызова [`glScalef`](../../docs/core_catalog/bindings/image.lm2#L6718):**

  ```lm2
  image\gpu\sdl\glScalef(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6704) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d539f82c917a6273).

  **По теме:** [DevDocs: glScalef](https://devdocs.io/opengl~2.1/glscale.xml#glScalef) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L5965)

  **Форма вызова [`glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L5965):**

  ```lm2
  image\gpu\sdl\glScalexOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5554) · [Адаптер LMX: image.lm2:5951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bb30aaf0543ef61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L4647)

  **Форма вызова [`glTranslated`](../../docs/core_catalog/bindings/image.lm2#L4647):**

  ```lm2
  image\gpu\sdl\glTranslated(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-938) · [Адаптер LMX: image.lm2:4626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4626) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed20c1ae7c563253).

  **По теме:** [DevDocs: glTranslated](https://devdocs.io/opengl~2.1/gltranslate.xml#glTranslated) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L6725)

  **Форма вызова [`glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L6725):**

  ```lm2
  image\gpu\sdl\glTranslatef(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-939) · [Адаптер LMX: image.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6704) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37e42a9992b101c3).

  **По теме:** [DevDocs: glTranslatef](https://devdocs.io/opengl~2.1/gltranslate.xml#glTranslatef) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L5972)

  **Форма вызова [`glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L5972):**

  ```lm2
  image\gpu\sdl\glTranslatexOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5559) · [Адаптер LMX: image.lm2:5951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57b028184627d62e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L55182)

  **Форма вызова [`sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L55182):**

  ```lm2
  image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4435) · [Адаптер LMX: image.lm2:55173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55173)

  Источник: [sokol_gl.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:55173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55173)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6e054836e5104b3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:890 (sokol: sgl_frustum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:55173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55173)

- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L55192)

  **Форма вызова [`sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L55192):**

  ```lm2
  image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4445) · [Адаптер LMX: image.lm2:55173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55173)

  Источник: [sokol_gl.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:55173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55173)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_051856950e7a1a62).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:891 (sokol: sgl_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:55173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55173)

- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L55108)

  **Форма вызова [`sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L55108):**

  ```lm2
  image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4405) · [Адаптер LMX: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101)

  Источник: [sokol_gl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101) · [sokol_gl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b373d66068341da0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:887 (sokol: sgl_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101)

- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L55395)

  **Форма вызова [`sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L55395):**

  ```lm2
  image\gpu\sokol\sgl_scale(input_x input_y input_z)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4415) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389)

  Источник: [sokol_gl.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-888) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389) · [sokol_gl.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-888) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f57fcb274e8f8044).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:888 (sokol: sgl_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-888) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389)

- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L55402)

  **Форма вызова [`sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L55402):**

  ```lm2
  image\gpu\sokol\sgl_translate(input_x input_y input_z)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4425) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389)

  Источник: [sokol_gl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389) · [sokol_gl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_76b55558e06d95e2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:889 (sokol: sgl_translate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:55389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55389)

- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L55169)

  **Форма вызова [`sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L55169):**

  ```lm2
  image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4455) · [Адаптер LMX: image.lm2:55162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55162)

  Источник: [sokol_gl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:55162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55162) · [sokol_gl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:55162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55162)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c46cb4ddf352ce7a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:892 (sokol: sgl_perspective)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:55162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55162)

<a id="family-transforms-raster-position"></a>
### Положение растровых данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Растровая позиция отдельными компонентами или массивом. RasterPos преобразует координаты текущими матрицами; WindowPos задаёт оконные координаты непосредственно. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L4589)

  **Форма вызова [`glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L4589):**

  ```lm2
  image\gpu\sdl\glRasterPos2d(input_x input_y)
  ```

  Источник: [SDL_opengl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1116) · [Адаптер LMX: image.lm2:4583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4583) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57135c5021e73743).

  **По теме:** [DevDocs: glRasterPos2d](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47549)

  **Форма вызова [`glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47549):**

  ```lm2
  image\gpu\sdl\glRasterPos2dv(input_v)
  ```

  <a id="worked-capi_db2d3fecf672ce7c"></a>
  **Пример на LMX · `glRasterPos2dv`**

  Посчитаем вызовы `glRasterPos2dv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glRasterPos2dv(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1131) · [Адаптер LMX: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47525) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db2d3fecf672ce7c).

  **По теме:** [DevDocs: glRasterPos2dv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L6667)

  **Форма вызова [`glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L6667):**

  ```lm2
  image\gpu\sdl\glRasterPos2f(input_x input_y)
  ```

  Источник: [SDL_opengl.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1117) · [Адаптер LMX: image.lm2:6661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6661) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0068f932eb6330e8).

  **По теме:** [DevDocs: glRasterPos2f](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L48002)

  **Форма вызова [`glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L48002):**

  ```lm2
  image\gpu\sdl\glRasterPos2fv(input_v)
  ```

  Источник: [SDL_opengl.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1132) · [Адаптер LMX: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47978) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c7854fc84cfef5b).

  **По теме:** [DevDocs: glRasterPos2fv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L7380)

  **Форма вызова [`glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L7380):**

  ```lm2
  image\gpu\sdl\glRasterPos2i(input_x input_y)
  ```

  Источник: [SDL_opengl.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1118) · [Адаптер LMX: image.lm2:7374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7374) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90ba56476e154b1e).

  **По теме:** [DevDocs: glRasterPos2i](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L48257)

  **Форма вызова [`glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L48257):**

  ```lm2
  image\gpu\sdl\glRasterPos2iv(input_v)
  ```

  Источник: [SDL_opengl.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1133) · [Адаптер LMX: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48233) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66d5ad4f62d128c5).

  **По теме:** [DevDocs: glRasterPos2iv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L7716)

  **Форма вызова [`glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L7716):**

  ```lm2
  image\gpu\sdl\glRasterPos2s(input_x input_y)
  ```

  Источник: [SDL_opengl.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1119) · [Адаптер LMX: image.lm2:7710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7710) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_929eb8fc947c617a).

  **По теме:** [DevDocs: glRasterPos2s](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L48425)

  **Форма вызова [`glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L48425):**

  ```lm2
  image\gpu\sdl\glRasterPos2sv(input_v)
  ```

  Источник: [SDL_opengl.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1134) · [Адаптер LMX: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48401) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7142213d24d27030).

  **По теме:** [DevDocs: glRasterPos2sv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos2sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L5941)

  **Форма вызова [`glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L5941):**

  ```lm2
  image\gpu\sdl\glRasterPos2xOES(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5604) · [Адаптер LMX: image.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5935)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0efa136192d18fa1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47653)

  **Форма вызова [`glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47653):**

  ```lm2
  image\gpu\sdl\glRasterPos2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5605) · [Адаптер LMX: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47631) · [gl.xml:22211](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d40fa24979b19c88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L4633)

  **Форма вызова [`glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L4633):**

  ```lm2
  image\gpu\sdl\glRasterPos3d(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1121) · [Адаптер LMX: image.lm2:4626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4626) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7f8cab4b09448bf).

  **По теме:** [DevDocs: glRasterPos3d](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47555)

  **Форма вызова [`glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47555):**

  ```lm2
  image\gpu\sdl\glRasterPos3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1136) · [Адаптер LMX: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47525) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_601984ca69d1b677).

  **По теме:** [DevDocs: glRasterPos3dv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L6711)

  **Форма вызова [`glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L6711):**

  ```lm2
  image\gpu\sdl\glRasterPos3f(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1122) · [Адаптер LMX: image.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6704) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fef497fc9e2f6483).

  **По теме:** [DevDocs: glRasterPos3f](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L48008)

  **Форма вызова [`glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L48008):**

  ```lm2
  image\gpu\sdl\glRasterPos3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1137) · [Адаптер LMX: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47978) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b26866dc3eb243ef).

  **По теме:** [DevDocs: glRasterPos3fv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L7424)

  **Форма вызова [`glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L7424):**

  ```lm2
  image\gpu\sdl\glRasterPos3i(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1123) · [Адаптер LMX: image.lm2:7417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7417) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11b741d489d00fe3).

  **По теме:** [DevDocs: glRasterPos3i](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L48263)

  **Форма вызова [`glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L48263):**

  ```lm2
  image\gpu\sdl\glRasterPos3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1138) · [Адаптер LMX: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48233) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df92b39f5106b15a).

  **По теме:** [DevDocs: glRasterPos3iv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L7760)

  **Форма вызова [`glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L7760):**

  ```lm2
  image\gpu\sdl\glRasterPos3s(input_x input_y input_z)
  ```

  Источник: [SDL_opengl.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1124) · [Адаптер LMX: image.lm2:7753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7753) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55811f7fde16d376).

  **По теме:** [DevDocs: glRasterPos3s](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L48431)

  **Форма вызова [`glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L48431):**

  ```lm2
  image\gpu\sdl\glRasterPos3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1139) · [Адаптер LMX: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48401) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ee09ce7e3ce85d5).

  **По теме:** [DevDocs: glRasterPos3sv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L5958)

  **Форма вызова [`glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L5958):**

  ```lm2
  image\gpu\sdl\glRasterPos3xOES(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5606) · [Адаптер LMX: image.lm2:5951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5517e3b722dd1ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47659)

  **Форма вызова [`glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47659):**

  ```lm2
  image\gpu\sdl\glRasterPos3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5607) · [Адаптер LMX: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47631) · [gl.xml:22269](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5b602ff09e0ab2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L4681)

  **Форма вызова [`glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L4681):**

  ```lm2
  image\gpu\sdl\glRasterPos4d(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1126) · [Адаптер LMX: image.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4673) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ea488cfc1bc8d9).

  **По теме:** [DevDocs: glRasterPos4d](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L47561)

  **Форма вызова [`glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L47561):**

  ```lm2
  image\gpu\sdl\glRasterPos4dv(input_v)
  ```

  Источник: [SDL_opengl.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1141) · [Адаптер LMX: image.lm2:47525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47525) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68ac8419540a2598).

  **По теме:** [DevDocs: glRasterPos4dv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L6759)

  **Форма вызова [`glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L6759):**

  ```lm2
  image\gpu\sdl\glRasterPos4f(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1127) · [Адаптер LMX: image.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6751) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_776996f869b3aa00).

  **По теме:** [DevDocs: glRasterPos4f](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L48014)

  **Форма вызова [`glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L48014):**

  ```lm2
  image\gpu\sdl\glRasterPos4fv(input_v)
  ```

  Источник: [SDL_opengl.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1142) · [Адаптер LMX: image.lm2:47978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47978) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d48c6d4b36423661).

  **По теме:** [DevDocs: glRasterPos4fv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L7458)

  **Форма вызова [`glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L7458):**

  ```lm2
  image\gpu\sdl\glRasterPos4i(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1128) · [Адаптер LMX: image.lm2:7450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7450) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b71febdf54a592f5).

  **По теме:** [DevDocs: glRasterPos4i](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L48269)

  **Форма вызова [`glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L48269):**

  ```lm2
  image\gpu\sdl\glRasterPos4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1143) · [Адаптер LMX: image.lm2:48233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48233) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_134675e96679f259).

  **По теме:** [DevDocs: glRasterPos4iv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L7794)

  **Форма вызова [`glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L7794):**

  ```lm2
  image\gpu\sdl\glRasterPos4s(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1129) · [Адаптер LMX: image.lm2:7786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7786) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4244e1895fde2cad).

  **По теме:** [DevDocs: glRasterPos4s](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L48437)

  **Форма вызова [`glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L48437):**

  ```lm2
  image\gpu\sdl\glRasterPos4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1144) · [Адаптер LMX: image.lm2:48401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48401) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2eab46f86171edf0).

  **По теме:** [DevDocs: glRasterPos4sv](https://devdocs.io/opengl~2.1/glrasterpos.xml#glRasterPos4sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L5991)

  **Форма вызова [`glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L5991):**

  ```lm2
  image\gpu\sdl\glRasterPos4xOES(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5608) · [Адаптер LMX: image.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5983) · [gl.xml:22325](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc8b78847603067).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47665)

  **Форма вызова [`glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47665):**

  ```lm2
  image\gpu\sdl\glRasterPos4xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5609) · [Адаптер LMX: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47631) · [gl.xml:22332](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aadf8e95f34db28c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-transforms-camera"></a>
### Камера, углы и вписывание области

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Положение камеры, точка взгляда и вектор «вверх» для построения матрицы вида. |
| `deg`, `rad` | Угол для перевода градусов в радианы или обратно. |
| `width`, `height`, `desc` | Размеры исходной области и настройки вписывания в цель рисования. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L55201)

  **Форма вызова [`sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L55201):**

  ```lm2
  image\gpu\sokol\sgl_deg(input_rad)
  ```

  <a id="worked-capi_1b1e43f67d853d6d"></a>
  **Пример на LMX · `sgl_deg`**

  Камера повернулась на пол-оборота. Выведем угол в градусах.

  ```lm2
  float: radians := 3.14159265, degrees := image\gpu\sokol\sgl_deg(radians)
  ```

  Пол-оборота соответствует 180°.

  **Реализация в заголовке:** [sokol_gl.h:3735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3735) · [Адаптер LMX: image.lm2:55196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55196)

  Источник: [sokol_gl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:55196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55196) · [sokol_gl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:55196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55196)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b1e43f67d853d6d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:835 (sokol: sgl_deg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:55196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55196)

- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L55158)

  **Форма вызова [`sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L55158):**

  ```lm2
  image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4465) · [Адаптер LMX: image.lm2:55146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55146)

  Источник: [sokol_gl.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:55146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55146) · [sokol_gl.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:55146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55146)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_60f40314cb1fe33a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:893 (sokol: sgl_lookat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:55146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55146)

- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L55117)

  **Форма вызова [`sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L55117):**

  ```lm2
  image\gpu\sokol\sgl_rad(input_deg)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3731) · [Адаптер LMX: image.lm2:55112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55112)

  Источник: [sokol_gl.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-834) · [Адаптер LMX: image.lm2:55112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55112) · [sokol_gl.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-834) · [Адаптер LMX: image.lm2:55112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4faca2e3f5517be9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:834 (sokol: sgl_rad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-834) · [Адаптер LMX: image.lm2:55112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55112)

- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L55930)

  вычислить viewport для содержимого с фиксированным соотношением сторон 'letterboxing' во фреймбуфере с переменным соотношением сторон

  **Форма вызова [`slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L55930):**

  ```lm2
  image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
  ```

  **Реализация в заголовке:** [sokol_letterbox.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:55920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55920)

  Источник: [sokol_letterbox.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:55920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55920) · [sokol_letterbox.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:55920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55920)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ae8f8b92a0a336f2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
