# Цвет, глубина и raster state — 1

Цвет, глубина и raster state — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-raster-state"></a>
## Цвет, глубина и raster state

Состояние растеризации определяет, какие фрагменты проходят проверки и как их цвет записывается в результат. Настройки цвета, смешивания, глубины и stencil действуют вместе с выбранной геометрией и целью рисования.

<a id="family-raster-state-depth"></a>
### Глубина и stencil

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `face` | Функция сравнения depth/stencil и сторона примитива. frontfunc/backfunc задают отдельные проверки двух сторон. |
| `reference` | Опорное stencil-значение и маска сравниваемых либо записываемых битов. |
| `near_val`, `far_val`, `zNear`, `zFar`, `zmin`, `zmax`, `n`, `f`, `v` | Ближняя/дальняя границы отображаемого диапазона глубины или массив таких диапазонов. |
| `first`, `count`, `index` | Первый viewport, число диапазонов и индекс отдельного viewport. |
| `d`, `depth`, `s` | Значение очистки depth/stencil или тег и число его битов для расширения очистки. |
| `flag`, `render_pass` | Разрешение записи depth либо проход SDL, для которого задаётся stencil-reference. |

- [`image\gpu\SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L46468)

  Устанавливает текущее значение ссылки на трафарет в командном buffer.

  **Форма вызова [`SDL_SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L46468):**

  ```lm2
  image\gpu\sdl\SetGPUStencilReference(input_render_pass input_reference)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2012)

  Источник: [SDL_gpu.h:3343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3343) · [Адаптер LMX: image.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46461) · [SDL_gpu.h:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3351) · [Адаптер LMX: image.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78b409cca7aa9c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUStencilReference](https://wiki.libsdl.org/SDL3/SDL_SetGPUStencilReference) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L4767)

  **Форма вызова [`glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L4767):**

  ```lm2
  image\gpu\sdl\glActiveStencilFaceEXT(input_face)
  ```

  Источник: [SDL_opengl_glext.h:8565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8565) · [Адаптер LMX: image.lm2:4762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d3e8a71a9714967).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L4038)

  depth buffer

  **Форма вызова [`glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L4038):**

  ```lm2
  image\gpu\sdl\glClearDepth(input_depth)
  ```

  <a id="worked-capi_3de5b7a742d010ba"></a>
  **Пример на LMX · `glClearDepth`**

  Вызовем `glClearDepth` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glClearDepth(depth)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4032) · [SDL_opengl.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4032)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3de5b7a742d010ba).

  **По теме:** [DevDocs: glClearDepth](https://devdocs.io/opengl~4/glcleardepth.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L4192)

  **Форма вызова [`glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L4192):**

  ```lm2
  image\gpu\sdl\glClearDepthdNV(input_depth)
  ```

  Источник: [SDL_opengl_glext.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10154) · [Адаптер LMX: image.lm2:4187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4187) · [gl.xml:8551](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a0d122206aa248c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L5996)

  **Форма вызова [`glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L5996):**

  ```lm2
  image\gpu\sdl\glClearDepthf(input_d)
  ```

  Источник: [SDL_opengl_glext.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2234) · [Адаптер LMX: image.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5991) · [glClearDepth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearDepth.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8543e943cd7703f).

  **По теме:** [DevDocs: glClearDepthf](https://devdocs.io/opengl~4/glcleardepth.xhtml#glClearDepthf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L4082)

  **Форма вызова [`glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L4082):**

  ```lm2
  image\gpu\sdl\glClearDepthfOES(input_depth)
  ```

  Источник: [SDL_opengl_glext.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5654) · [Адаптер LMX: image.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4077) · [glClearDepth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearDepth.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e3c0b6d581ef3ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L5594)

  **Форма вызова [`glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L5594):**

  ```lm2
  image\gpu\sdl\glClearDepthxOES(input_depth)
  ```

  Источник: [SDL_opengl_glext.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5527) · [Адаптер LMX: image.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5589) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05bf58a8932bfcd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L7374)

  **Форма вызова [`glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L7374):**

  ```lm2
  image\gpu\sdl\glClearStencil(input_s)
  ```

  Источник: [SDL_opengl.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1277) · [Адаптер LMX: image.lm2:7369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7369) · [glClearStencil.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearStencil.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0923adc96b0d9b11).

  **По теме:** [DevDocs: glClearStencil](https://devdocs.io/opengl~4/glclearstencil.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L4062)

  **Форма вызова [`glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L4062):**

  ```lm2
  image\gpu\sdl\glDepthBoundsEXT(input_zmin input_zmax)
  ```

  Источник: [SDL_opengl_glext.h:7090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7090) · [Адаптер LMX: image.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4055) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_873e29bae078075d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L4578)

  **Форма вызова [`glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L4578):**

  ```lm2
  image\gpu\sdl\glDepthBoundsdNV(input_zmin input_zmax)
  ```

  Источник: [SDL_opengl_glext.h:10155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10155) · [Адаптер LMX: image.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4571) · [gl.xml:10957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14e6f840c0551fe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L4815)

  **Форма вызова [`glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L4815):**

  ```lm2
  image\gpu\sdl\glDepthFunc(input_func)
  ```

  Источник: [SDL_opengl.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-885) · [Адаптер LMX: image.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4809) · [glDepthFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae2d6f4667d2593c).

  **По теме:** [DevDocs: glDepthFunc](https://devdocs.io/opengl~4/gldepthfunc.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L3741)

  **Форма вызова [`glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L3741):**

  ```lm2
  image\gpu\sdl\glDepthMask(input_flag)
  ```

  Источник: [SDL_opengl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:3735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3735) · [glDepthMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1bccc29a9c295b2).

  **По теме:** [DevDocs: glDepthMask](https://devdocs.io/opengl~4/gldepthmask.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L4051)

  **Форма вызова [`glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L4051):**

  ```lm2
  image\gpu\sdl\glDepthRange(input_near_val input_far_val)
  ```

  Источник: [SDL_opengl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:4042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4042) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_431a4040f573a430).

  **По теме:** [DevDocs: glDepthRange](https://devdocs.io/opengl~4/gldepthrange.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L41348)

  **Форма вызова [`glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L41348):**

  ```lm2
  image\gpu\sdl\glDepthRangeArraydvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:5194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5194) · [Адаптер LMX: image.lm2:41339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41339) · [gl.xml:10979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef3c2fb73cdd79c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L41474)

  **Форма вызова [`glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L41474):**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayfvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3742) · [Адаптер LMX: image.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41465) · [gl.xml:10985](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03893a2c9553e9b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L41481)

  **Форма вызова [`glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L41481):**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayfvOES(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-782) · [Адаптер LMX: image.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41465) · [gl.xml:10991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50514acfa5c095a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L41356)

  **Форма вызова [`glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L41356):**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayv(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2314) · [Адаптер LMX: image.lm2:41339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41339) · [glDepthRangeArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRangeArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86505d17345af217).

  **По теме:** [DevDocs: glDepthRangeArrayv](https://devdocs.io/opengl~4/gldepthrangearray.xhtml#glDepthRangeArrayv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L31724)

  **Форма вызова [`glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L31724):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexed(input_index input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2315) · [Адаптер LMX: image.lm2:31715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31715) · [glDepthRangeIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRangeIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcb0097f645bec6a).

  **По теме:** [DevDocs: glDepthRangeIndexed](https://devdocs.io/opengl~4/gldepthrangeindexed.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L31731)

  **Форма вызова [`glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L31731):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexeddNV(input_index input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5195) · [Адаптер LMX: image.lm2:31715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31715) · [gl.xml:11009](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11009)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ac649bf61260ad2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L36675)

  **Форма вызова [`glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L36675):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexedfNV(input_index input_n input_f)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3743) · [Адаптер LMX: image.lm2:36666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36666) · [gl.xml:11015](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53713ceb0be96711).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L36682)

  **Форма вызова [`glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L36682):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexedfOES(input_index input_n input_f)
  ```

  Источник: [SDL_opengles2_gl2ext.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:36666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36666) · [gl.xml:11021](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2e7866d38f8acb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L4567)

  **Форма вызова [`glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L4567):**

  ```lm2
  image\gpu\sdl\glDepthRangedNV(input_zNear input_zFar)
  ```

  Источник: [SDL_opengl_glext.h:10153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10153) · [Адаптер LMX: image.lm2:4560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4560) · [gl.xml:11027](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e35b8774de0fdf73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L6191)

  **Форма вызова [`glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L6191):**

  ```lm2
  image\gpu\sdl\glDepthRangef(input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2233) · [Адаптер LMX: image.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6184) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05715a8c7ac17fec).

  **По теме:** [DevDocs: glDepthRangef](https://devdocs.io/opengl~4/gldepthrange.xhtml#glDepthRangef) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L4093)

  **Форма вызова [`glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L4093):**

  ```lm2
  image\gpu\sdl\glDepthRangefOES(input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5656) · [Адаптер LMX: image.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4086) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_568a7ce1dde3884d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L5645)

  **Форма вызова [`glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L5645):**

  ```lm2
  image\gpu\sdl\glDepthRangexOES(input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5530) · [Адаптер LMX: image.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5638) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2796db04f07b400).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L48328)

  **Форма вызова [`glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L48328):**

  ```lm2
  image\gpu\sdl\glResolveDepthValuesNV()
  ```

  Источник: [SDL_opengl_glext.h:11333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11333) · [Адаптер LMX: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4db42cc256ee5e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-blend"></a>
### Смешивание и alpha

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `ref` | Функция alpha-test и опорное значение alpha. |
| `mode`, `factor` | Режим смешивания/сочетания alpha и коэффициент выбранной операции. |

- [`image\gpu\glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L12964)

  **Форма вызова [`glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L12964):**

  ```lm2
  image\gpu\sdl\glAlphaFunc(input_func input_ref)
  ```

  Источник: [SDL_opengl.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-797) · [Адаптер LMX: image.lm2:12954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12954) · [glAlphaFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAlphaFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4c4adf41be3042).

  **По теме:** [DevDocs: glAlphaFunc](https://devdocs.io/opengl~2.1/glalphafunc.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L12975)

  **Форма вызова [`glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L12975):**

  ```lm2
  image\gpu\sdl\glAlphaFuncQCOM(input_func input_ref)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3810) · [Адаптер LMX: image.lm2:12968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12968) · [gl.xml:7304](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7629c75708fc740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L18422)

  **Форма вызова [`glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L18422):**

  ```lm2
  image\gpu\sdl\glAlphaFuncxOES(input_func input_ref)
  ```

  Источник: [SDL_opengl_glext.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5525) · [Адаптер LMX: image.lm2:18415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18415) · [gl.xml:7314](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_566335281fb6b6bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L4877)

  **Форма вызова [`glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L4877):**

  ```lm2
  image\gpu\sdl\glAlphaToCoverageDitherControlNV(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:9858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9858) · [Адаптер LMX: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4872) · [gl.xml:7319](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_587fd732c17e0cb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L3832)

  **Форма вызова [`glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L3832):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorbSUN(input_factor)
  ```

  <a id="worked-capi_3b250577348a46f3"></a>
  **Пример на LMX · `glGlobalAlphaFactorbSUN`**

  Посчитаем вызовы `glGlobalAlphaFactorbSUN` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGlobalAlphaFactorbSUN(factor)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:13049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13049) · [Адаптер LMX: image.lm2:3827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3827) · [gl.xml:16538](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b250577348a46f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L4201)

  **Форма вызова [`glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L4201):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactordSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13053) · [Адаптер LMX: image.lm2:4196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4196) · [gl.xml:16542](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87502bd702c1bda8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L6016)

  **Форма вызова [`glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L6016):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorfSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13052) · [Адаптер LMX: image.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6011) · [gl.xml:16546](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3943e5b50aefb63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L7142)

  **Форма вызова [`glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L7142):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactoriSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13051) · [Адаптер LMX: image.lm2:7132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7132) · [gl.xml:16550](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efc11e68ed89a344).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L7669)

  **Форма вызова [`glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L7669):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorsSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13050) · [Адаптер LMX: image.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7664) · [gl.xml:16554](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07b7730f07be69f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L8104)

  **Форма вызова [`glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L8104):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorubSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13054) · [Адаптер LMX: image.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8099) · [gl.xml:16558](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039900b5ba7e15a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L8467)

  **Форма вызова [`glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L8467):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactoruiSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13056) · [Адаптер LMX: image.lm2:8462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8462) · [gl.xml:16562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f6d05e58e70e859).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L9628)

  **Форма вызова [`glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L9628):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorusSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13055) · [Адаптер LMX: image.lm2:9623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9623) · [gl.xml:16566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33a9fb27d4263ee3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Номер источника света или сторона материала, свойство и его значение/массив компонентов. |
| `mode`, `coord`, `fog`, `value` | Модель освещения/тумана и координата или значение тумана. |
| `points`, `type`, `stride`, `n` | Массив координат тумана, тип компонентов и шаг в байтах; n задаёт число элементов таблицы функции тумана. |
| `device`, `allowed_frames_in_flight` | Устройство SDL и разрешённое число незавершённых кадров, ограничивающее задержку показа. |

- [`image\gpu\SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L45925)

  Настраивает максимально допустимое количество frame в полете.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L45925):**

  ```lm2
  image\gpu\sdl\SetGPUAllowedFramesInFlight(input_device input_allowed_frames_in_flight)
  ```

  <a id="worked-capi_347235a1e1c2b617"></a>
  **Пример на LMX · `SDL_SetGPUAllowedFramesInFlight`**

  Сохраним ответ `SetGPUAllowedFramesInFlight` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetGPUAllowedFramesInFlight(device allowed_frames_in_flight)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение по умолчанию при создании устройства — 2. Это означает, что после того, как вы отправили frame 2 для презентации, если GPU не завершил работу над первым frame, SDL_AcquireGPUSwapchainTexture() заполнит pointer texture цепочки обмена NULL, а SDL_WaitAndAcquireGPUSwapchainTexture() заблокируется.

  Более высокие значения увеличивают пропускную способность за счет визуальной задержки. Более низкие значения уменьшают задержку зрения за счет пропускной способности.

  Обратите внимание, что вызов этой function приостановит и очистит queue команд, чтобы предотвратить проблемы с синхронизацией.

  Минимальное значение разрешенных frame в полете — 1, максимальное — 3.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3295)

  Источник: [SDL_gpu.h:4198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4198) · [Адаптер LMX: image.lm2:45916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45916) · [SDL_gpu.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4223) · [Адаптер LMX: image.lm2:45916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45916)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_347235a1e1c2b617).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUAllowedFramesInFlight](https://wiki.libsdl.org/SDL3/SDL_SetGPUAllowedFramesInFlight) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4835)

  **Форма вызова [`glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4835):**

  ```lm2
  image\gpu\sdl\glBindLightParameterEXT(input_light input_value)
  ```

  Источник: [SDL_opengl_glext.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9311) · [Адаптер LMX: image.lm2:4828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4828) · [gl.xml:7691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8d866507a70c201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4778)

  **Форма вызова [`glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4778):**

  ```lm2
  image\gpu\sdl\glBindMaterialParameterEXT(input_face input_value)
  ```

  Источник: [SDL_opengl_glext.h:9312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9312) · [Адаптер LMX: image.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4771) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7f9f5506847451f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L4702)

  **Форма вызова [`glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L4702):**

  ```lm2
  image\gpu\sdl\glColorMaterial(input_face input_mode)
  ```

  Источник: [SDL_opengl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1223) · [Адаптер LMX: image.lm2:4691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4691) · [glColorMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f2ab086e8257eb7).

  **По теме:** [DevDocs: glColorMaterial](https://devdocs.io/opengl~2.1/glcolormaterial.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21909)

  **Форма вызова [`glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21909):**

  ```lm2
  image\gpu\sdl\glFogCoordFormatNV(input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11925) · [Адаптер LMX: image.lm2:21902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21902) · [gl.xml:12232](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21daf686c801b0df).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L4178)

  **Форма вызова [`glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L4178):**

  ```lm2
  image\gpu\sdl\glFogCoordd(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-722) · [Адаптер LMX: image.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4173) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_182f927015ab38ff).

  **По теме:** [DevDocs: glFogCoordd](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoordd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L4183)

  **Форма вызова [`glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L4183):**

  ```lm2
  image\gpu\sdl\glFogCoorddEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7670) · [Адаптер LMX: image.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4173) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be0df5537c2ca5c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L49080)

  **Форма вызова [`glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L49080):**

  ```lm2
  image\gpu\sdl\glFogCoorddv(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-723) · [Адаптер LMX: image.lm2:49075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf7233f2872e1d6e).

  **По теме:** [DevDocs: glFogCoorddv](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoorddv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L49085)

  **Форма вызова [`glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L49085):**

  ```lm2
  image\gpu\sdl\glFogCoorddvEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7671) · [Адаптер LMX: image.lm2:49075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a25dac4249f2142).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L5982)

  **Форма вызова [`glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L5982):**

  ```lm2
  image\gpu\sdl\glFogCoordf(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-720) · [Адаптер LMX: image.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5977) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_633c462096a87316).

  **По теме:** [DevDocs: glFogCoordf](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoordf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L5987)

  **Форма вызова [`glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L5987):**

  ```lm2
  image\gpu\sdl\glFogCoordfEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7668) · [Адаптер LMX: image.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5977) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8348d36a7d91cea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L49468)

  **Форма вызова [`glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L49468):**

  ```lm2
  image\gpu\sdl\glFogCoordfv(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-721) · [Адаптер LMX: image.lm2:49463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49463) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2f5f7917c866867).

  **По теме:** [DevDocs: glFogCoordfv](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoordfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L49473)

  **Форма вызова [`glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L49473):**

  ```lm2
  image\gpu\sdl\glFogCoordfvEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7669) · [Адаптер LMX: image.lm2:49463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49463) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d341040b3dc5066).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L6852)

  **Форма вызова [`glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L6852):**

  ```lm2
  image\gpu\sdl\glFogCoordhNV(input_fog)
  ```

  Источник: [SDL_opengl_glext.h:10613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10613) · [Адаптер LMX: image.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6847) · [gl.xml:12301](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fd852e1ce0e1eee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L49786)

  **Форма вызова [`glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L49786):**

  ```lm2
  image\gpu\sdl\glFogCoordhvNV(input_fog)
  ```

  Источник: [SDL_opengl_glext.h:10614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10614) · [Адаптер LMX: image.lm2:49781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49781) · [gl.xml:12306](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0250d633f7b3973b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L30661)

  **Форма вызова [`glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L30661):**

  ```lm2
  image\gpu\sdl\glFogFuncSGIS(input_n input_points)
  ```

  Источник: [SDL_opengl_glext.h:12387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12387) · [Адаптер LMX: image.lm2:30654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30654) · [gl.xml:12311](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5439de69acf8c93c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogf`](../../docs/core_catalog/bindings/image.lm2#L18665)

  Туман

  **Форма вызова [`glFogf`](../../docs/core_catalog/bindings/image.lm2#L18665):**

  ```lm2
  image\gpu\sdl\glFogf(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1453) · [Адаптер LMX: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18656) · [SDL_opengl.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1457) · [Адаптер LMX: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7901da728e022a2).

  **По теме:** [DevDocs: glFogf](https://devdocs.io/opengl~2.1/glfog.xml#glFogf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogfv`](../../docs/core_catalog/bindings/image.lm2#L26657)

  **Форма вызова [`glFogfv`](../../docs/core_catalog/bindings/image.lm2#L26657):**

  ```lm2
  image\gpu\sdl\glFogfv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1461) · [Адаптер LMX: image.lm2:26648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26648) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba8eda07e36d71e3).

  **По теме:** [DevDocs: glFogfv](https://devdocs.io/opengl~2.1/glfog.xml#glFogfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogi`](../../docs/core_catalog/bindings/image.lm2#L19201)

  **Форма вызова [`glFogi`](../../docs/core_catalog/bindings/image.lm2#L19201):**

  ```lm2
  image\gpu\sdl\glFogi(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1459) · [Адаптер LMX: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19193) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de9a88678df05954).

  **По теме:** [DevDocs: glFogi](https://devdocs.io/opengl~2.1/glfog.xml#glFogi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogiv`](../../docs/core_catalog/bindings/image.lm2#L26889)

  **Форма вызова [`glFogiv`](../../docs/core_catalog/bindings/image.lm2#L26889):**

  ```lm2
  image\gpu\sdl\glFogiv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1463) · [Адаптер LMX: image.lm2:26880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26880) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e56ec6d92a757bf).

  **По теме:** [DevDocs: glFogiv](https://devdocs.io/opengl~2.1/glfog.xml#glFogiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L18444)

  **Форма вызова [`glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L18444):**

  ```lm2
  image\gpu\sdl\glFogxOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5531) · [Адаптер LMX: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18437) · [gl.xml:12346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f707fdc7d96e6a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L26444)

  **Форма вызова [`glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L26444):**

  ```lm2
  image\gpu\sdl\glFogxvOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5532) · [Адаптер LMX: image.lm2:26437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26437) · [gl.xml:12356](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffc1ede21fa068dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L4675)

  **Форма вызова [`glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L4675):**

  ```lm2
  image\gpu\sdl\glFragmentColorMaterialSGIX(input_face input_mode)
  ```

  Источник: [SDL_opengl_glext.h:12704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12704) · [Адаптер LMX: image.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4668) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_164f2a6740695734).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18600)

  **Форма вызова [`glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18600):**

  ```lm2
  image\gpu\sdl\glFragmentLightModelfSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12709) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc73ddaa951e3339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L26600)

  **Форма вызова [`glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L26600):**

  ```lm2
  image\gpu\sdl\glFragmentLightModelfvSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12710) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_884eff02afa4ceac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L19139)

  **Форма вызова [`glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L19139):**

  ```lm2
  image\gpu\sdl\glFragmentLightModeliSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12711) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76077c1a16a75374).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26848)

  **Форма вызова [`glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26848):**

  ```lm2
  image\gpu\sdl\glFragmentLightModelivSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12712) · [Адаптер LMX: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3153d2f436dc263).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14599)

  **Форма вызова [`glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14599):**

  ```lm2
  image\gpu\sdl\glFragmentLightfSGIX(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12705) · [Адаптер LMX: image.lm2:14590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14590) · [gl.xml:12390](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d804b0dd7088885).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17913)

  **Форма вызова [`glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17913):**

  ```lm2
  image\gpu\sdl\glFragmentLightfvSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12706) · [Адаптер LMX: image.lm2:17904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17904) · [gl.xml:12396](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42e4e4bdf5b00c04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14763)

  **Форма вызова [`glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14763):**

  ```lm2
  image\gpu\sdl\glFragmentLightiSGIX(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12707) · [Адаптер LMX: image.lm2:14754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14754) · [gl.xml:12402](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a973d366e534a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18104)

  **Форма вызова [`glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18104):**

  ```lm2
  image\gpu\sdl\glFragmentLightivSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12708) · [Адаптер LMX: image.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18095) · [gl.xml:12408](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb3004c5d603e155).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14571)

  **Форма вызова [`glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14571):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialfSGIX(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12713) · [Адаптер LMX: image.lm2:14562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14562) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57d0aecc08e72b32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17885)

  **Форма вызова [`glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17885):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialfvSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12714) · [Адаптер LMX: image.lm2:17876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c4ce308a8e9c933).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14735)

  **Форма вызова [`glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14735):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialiSGIX(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12715) · [Адаптер LMX: image.lm2:14726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14726) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1f7c97e2f163ef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18076)

  **Форма вызова [`glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18076):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialivSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12716) · [Адаптер LMX: image.lm2:18067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18067) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_318cc9e8e911586e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L48504)

  **Форма вызова [`glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L48504):**

  ```lm2
  image\gpu\sdl\glGetFogFuncSGIS(input_points)
  ```

  Источник: [SDL_opengl_glext.h:12388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12388) · [Адаптер LMX: image.lm2:48499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48499) · [gl.xml:13695](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94eadc7d37c9dc2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17001)

  **Форма вызова [`glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17001):**

  ```lm2
  image\gpu\sdl\glGetFragmentLightfvSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12717) · [Адаптер LMX: image.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16992) · [gl.xml:13721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_481d7207759c3645).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17311)

  **Форма вызова [`glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17311):**

  ```lm2
  image\gpu\sdl\glGetFragmentLightivSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12718) · [Адаптер LMX: image.lm2:17302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17302) · [gl.xml:13727](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bfd3e42da5e7002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16973)

  **Форма вызова [`glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16973):**

  ```lm2
  image\gpu\sdl\glGetFragmentMaterialfvSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12719) · [Адаптер LMX: image.lm2:16964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16964) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5062ded9ea0bda0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17283)

  **Форма вызова [`glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17283):**

  ```lm2
  image\gpu\sdl\glGetFragmentMaterialivSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12720) · [Адаптер LMX: image.lm2:17274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17274) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5b063dce314714f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L17018)

  **Форма вызова [`glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L17018):**

  ```lm2
  image\gpu\sdl\glGetLightfv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1205) · [Адаптер LMX: image.lm2:17005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17005) · [glGetLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_114accdaa5067b38).

  **По теме:** [DevDocs: glGetLightfv](https://devdocs.io/opengl~2.1/glgetlight.xml#glGetLightfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L17328)

  **Форма вызова [`glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L17328):**

  ```lm2
  image\gpu\sdl\glGetLightiv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1207) · [Адаптер LMX: image.lm2:17315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17315) · [glGetLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9db952339d5138bb).

  **По теме:** [DevDocs: glGetLightiv](https://devdocs.io/opengl~2.1/glgetlight.xml#glGetLightiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L16872)

  **Форма вызова [`glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L16872):**

  ```lm2
  image\gpu\sdl\glGetLightxOES(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5576) · [Адаптер LMX: image.lm2:16863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16863) · [gl.xml:14028](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72723ceee78da0a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16988)

  **Форма вызова [`glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16988):**

  ```lm2
  image\gpu\sdl\glGetMaterialfv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1220) · [Адаптер LMX: image.lm2:16977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16977) · [glGetMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1544ee857b04ae00).

  **По теме:** [DevDocs: glGetMaterialfv](https://devdocs.io/opengl~2.1/glgetmaterial.xml#glGetMaterialfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L17298)

  **Форма вызова [`glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L17298):**

  ```lm2
  image\gpu\sdl\glGetMaterialiv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1221) · [Адаптер LMX: image.lm2:17287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17287) · [glGetMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f012fd47dbb8265d).

  **По теме:** [DevDocs: glGetMaterialiv](https://devdocs.io/opengl~2.1/glgetmaterial.xml#glGetMaterialiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14495)

  **Форма вызова [`glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14495):**

  ```lm2
  image\gpu\sdl\glGetMaterialxOES(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5578) · [Адаптер LMX: image.lm2:14486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca6ec4ceb63518a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L19145)

  **Форма вызова [`glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L19145):**

  ```lm2
  image\gpu\sdl\glLightEnviSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12721) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2138216ec12e8390).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L18672)

  **Форма вызова [`glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L18672):**

  ```lm2
  image\gpu\sdl\glLightModelf(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1210) · [Адаптер LMX: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18656) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_189270896166ab1a).

  **По теме:** [DevDocs: glLightModelf](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModelf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L26664)

  **Форма вызова [`glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L26664):**

  ```lm2
  image\gpu\sdl\glLightModelfv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1212) · [Адаптер LMX: image.lm2:26648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26648) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1cd0324ee6dff66f).

  **По теме:** [DevDocs: glLightModelfv](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModelfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L19208)

  **Форма вызова [`glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L19208):**

  ```lm2
  image\gpu\sdl\glLightModeli(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1211) · [Адаптер LMX: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19193) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de4dc32b91e913ca).

  **По теме:** [DevDocs: glLightModeli](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModeli) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L26896)

  **Форма вызова [`glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L26896):**

  ```lm2
  image\gpu\sdl\glLightModeliv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1213) · [Адаптер LMX: image.lm2:26880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26880) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_237b3fb13c68aa56).

  **По теме:** [DevDocs: glLightModeliv](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModeliv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L18450)

  **Форма вызова [`glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L18450):**

  ```lm2
  image\gpu\sdl\glLightModelxOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5538) · [Адаптер LMX: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecbb68aaae4723a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L26450)

  **Форма вызова [`glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L26450):**

  ```lm2
  image\gpu\sdl\glLightModelxvOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5539) · [Адаптер LMX: image.lm2:26437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa793fe76cd55dcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightf`](../../docs/core_catalog/bindings/image.lm2#L14616)

  **Форма вызова [`glLightf`](../../docs/core_catalog/bindings/image.lm2#L14616):**

  ```lm2
  image\gpu\sdl\glLightf(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1198) · [Адаптер LMX: image.lm2:14603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14603) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29afa7a06e0739a8).

  **По теме:** [DevDocs: glLightf](https://devdocs.io/opengl~2.1/gllight.xml#glLightf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightfv`](../../docs/core_catalog/bindings/image.lm2#L17931)

  **Форма вызова [`glLightfv`](../../docs/core_catalog/bindings/image.lm2#L17931):**

  ```lm2
  image\gpu\sdl\glLightfv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1200) · [Адаптер LMX: image.lm2:17917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17917) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e9b46075daeaf9ad).

  **По теме:** [DevDocs: glLightfv](https://devdocs.io/opengl~2.1/gllight.xml#glLightfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLighti`](../../docs/core_catalog/bindings/image.lm2#L14780)

  **Форма вызова [`glLighti`](../../docs/core_catalog/bindings/image.lm2#L14780):**

  ```lm2
  image\gpu\sdl\glLighti(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1199) · [Адаптер LMX: image.lm2:14767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14767) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6b5a65814c92fcf).

  **По теме:** [DevDocs: glLighti](https://devdocs.io/opengl~2.1/gllight.xml#glLighti) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightiv`](../../docs/core_catalog/bindings/image.lm2#L18122)

  **Форма вызова [`glLightiv`](../../docs/core_catalog/bindings/image.lm2#L18122):**

  ```lm2
  image\gpu\sdl\glLightiv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1202) · [Адаптер LMX: image.lm2:18108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18108) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8af5ed9af337f70).

  **По теме:** [DevDocs: glLightiv](https://devdocs.io/opengl~2.1/gllight.xml#glLightiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L14515)

  **Форма вызова [`glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L14515):**

  ```lm2
  image\gpu\sdl\glLightxOES(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5540) · [Адаптер LMX: image.lm2:14506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14506) · [gl.xml:17251](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c21fd1a98948aa6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L17827)

  **Форма вызова [`glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L17827):**

  ```lm2
  image\gpu\sdl\glLightxvOES(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5541) · [Адаптер LMX: image.lm2:17818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17818) · [gl.xml:17263](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d135fe5b355b13da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L14586)

  **Форма вызова [`glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L14586):**

  ```lm2
  image\gpu\sdl\glMaterialf(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1215) · [Адаптер LMX: image.lm2:14575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14575) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa1b486347122064).

  **По теме:** [DevDocs: glMaterialf](https://devdocs.io/opengl~2.1/glmaterial.xml#glMaterialf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L17900)

  **Форма вызова [`glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L17900):**

  ```lm2
  image\gpu\sdl\glMaterialfv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1217) · [Адаптер LMX: image.lm2:17889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17889) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_030eac80613da420).

  **По теме:** [DevDocs: glMaterialfv](https://devdocs.io/opengl~2.1/glmaterial.xml#glMaterialfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMateriali`](../../docs/core_catalog/bindings/image.lm2#L14750)

  **Форма вызова [`glMateriali`](../../docs/core_catalog/bindings/image.lm2#L14750):**

  ```lm2
  image\gpu\sdl\glMateriali(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1216) · [Адаптер LMX: image.lm2:14739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14739) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6da5831c8ac07732).

  **По теме:** [DevDocs: glMateriali](https://devdocs.io/opengl~2.1/glmaterial.xml#glMateriali) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L18091)

  **Форма вызова [`glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L18091):**

  ```lm2
  image\gpu\sdl\glMaterialiv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1218) · [Адаптер LMX: image.lm2:18080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18080) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_555032c428a68d87).

  **По теме:** [DevDocs: glMaterialiv](https://devdocs.io/opengl~2.1/glmaterial.xml#glMaterialiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14502)

  **Форма вызова [`glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14502):**

  ```lm2
  image\gpu\sdl\glMaterialxOES(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5544) · [Адаптер LMX: image.lm2:14486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce672b9fbdcd3735).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L17814)

  **Форма вызова [`glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L17814):**

  ```lm2
  image\gpu\sdl\glMaterialxvOES(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5545) · [Адаптер LMX: image.lm2:17805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17805) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd08367b3502eca3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `factor`, `units`, `clamp`, `bias` | В PolygonOffset — масштаб смещения глубины, постоянная часть и ограничение. В LineStipple factor задаёт число повторений каждого бита 16-битного шаблона линии. |
| `face`, `mode`, `width` | Сторона/режим отображения полигонов либо ширина линии. |
| `mask`, `maskNumber`, `invert`, `value`, `samples`, `fixedsamplelocations` | Маска отсчётов и её номер, инверсия/доля покрытия, число отсчётов и фиксированность их расположения. |
| `pname`, `param`, `params`, `target`, `index`, `val`, `v` | Выбранный параметр raster/sample state, его индекс и значение или выходной массив. |
| `plane`, `equation`, `color`, `depth`, `origin`, `interp`, `pattern` | Плоскость и её уравнение, режим цветовой/depth-интерполяции, начало координат или растровый шаблон. |
| `bufSize`, `internalformat`, `count`, `n`, `components`, `dst`, `swizzle`, `operation` | Ёмкость/формат массива, число компонентов и настройки перестановки/операции для выбранного расширения. |

- [`image\gpu\glClipControl`](../../docs/core_catalog/bindings/image.lm2#L5049)

  **Форма вызова [`glClipControl`](../../docs/core_catalog/bindings/image.lm2#L5049):**

  ```lm2
  image\gpu\sdl\glClipControl(input_origin input_depth)
  ```

  Источник: [SDL_opengl_glext.h:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3017) · [Адаптер LMX: image.lm2:5041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5041) · [glClipControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClipControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56db0392efd380b8).

  **По теме:** [DevDocs: glClipControl](https://devdocs.io/opengl~4/glclipcontrol.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L5061)

  **Форма вызова [`glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L5061):**

  ```lm2
  image\gpu\sdl\glClipControlEXT(input_origin input_depth)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1184) · [Адаптер LMX: image.lm2:5053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5053) · [glClipControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClipControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5c998228a92149b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L26309)

  **Форма вызова [`glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L26309):**

  ```lm2
  image\gpu\sdl\glClipPlane(input_plane input_equation)
  ```

  Источник: [SDL_opengl.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-827) · [Адаптер LMX: image.lm2:26300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26300) · [glClipPlane.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClipPlane.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2485526b433063fe).

  **По теме:** [DevDocs: glClipPlane](https://devdocs.io/opengl~2.1/glclipplane.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26572)

  **Форма вызова [`glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26572):**

  ```lm2
  image\gpu\sdl\glClipPlanefOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5655) · [Адаптер LMX: image.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26565) · [gl.xml:8764](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91f9b944ad4540eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L26433)

  **Форма вызова [`glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L26433):**

  ```lm2
  image\gpu\sdl\glClipPlanexOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5528) · [Адаптер LMX: image.lm2:26426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26426) · [gl.xml:8780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abc6be66a55e1b5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L3756)

  **Форма вызова [`glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L3756):**

  ```lm2
  image\gpu\sdl\glCoverageMaskNV(input_mask)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2747) · [Адаптер LMX: image.lm2:3751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3751) · [gl.xml:10418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10418)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_320250911ccc7ad0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L4664)

  **Форма вызова [`glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L4664):**

  ```lm2
  image\gpu\sdl\glCoverageModulationNV(input_components)
  ```

  Источник: [SDL_opengl_glext.h:10388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10388) · [Адаптер LMX: image.lm2:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4659) · [gl.xml:10422](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3305567a665bc9d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30672)

  **Форма вызова [`glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30672):**

  ```lm2
  image\gpu\sdl\glCoverageModulationTableNV(input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:10386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10386) · [Адаптер LMX: image.lm2:30665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30665) · [gl.xml:10426](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10426)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20928ded19d4064d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L5028)

  **Форма вызова [`glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L5028):**

  ```lm2
  image\gpu\sdl\glCoverageOperationNV(input_operation)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2748) · [Адаптер LMX: image.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5023) · [gl.xml:10431](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10431)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc4fc9e4f194d965).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCullFace`](../../docs/core_catalog/bindings/image.lm2#L4952)

  **Форма вызова [`glCullFace`](../../docs/core_catalog/bindings/image.lm2#L4952):**

  ```lm2
  image\gpu\sdl\glCullFace(input_mode)
  ```

  Источник: [SDL_opengl.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-803) · [Адаптер LMX: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932) · [glCullFace.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCullFace.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f6121489ae1d5f9).

  **По теме:** [DevDocs: glCullFace](https://devdocs.io/opengl~4/glcullface.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L25972)

  **Форма вызова [`glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L25972):**

  ```lm2
  image\gpu\sdl\glCullParameterdvEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7051) · [Адаптер LMX: image.lm2:25965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25965)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4642df6c3a4c15d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26054)

  **Форма вызова [`glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26054):**

  ```lm2
  image\gpu\sdl\glCullParameterfvEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7052) · [Адаптер LMX: image.lm2:26047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4d34afa946beec4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L8430)

  **Форма вызова [`glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L8430):**

  ```lm2
  image\gpu\sdl\glFragmentCoverageColorNV(input_color)
  ```

  Источник: [SDL_opengl_glext.h:10319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10319) · [Адаптер LMX: image.lm2:8425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8425) · [gl.xml:12366](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12366)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ca3d042fba7bdfe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L4967)

  **Форма вызова [`glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L4967):**

  ```lm2
  image\gpu\sdl\glFrontFace(input_mode)
  ```

  Источник: [SDL_opengl.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-805) · [Адаптер LMX: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932) · [glFrontFace.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFrontFace.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_812015f94d5b828d).

  **По теме:** [DevDocs: glFrontFace](https://devdocs.io/opengl~4/glfrontface.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L25961)

  **Форма вызова [`glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L25961):**

  ```lm2
  image\gpu\sdl\glGetClipPlane(input_plane input_equation)
  ```

  Источник: [SDL_opengl.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-829) · [Адаптер LMX: image.lm2:25951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25951) · [glGetClipPlane.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetClipPlane.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b55083be7641d3b).

  **По теме:** [DevDocs: glGetClipPlane](https://devdocs.io/opengl~2.1/glgetclipplane.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26032)

  **Форма вызова [`glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26032):**

  ```lm2
  image\gpu\sdl\glGetClipPlanefOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5658) · [Адаптер LMX: image.lm2:26025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26025) · [gl.xml:13292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932bc69ae29170ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L25996)

  **Форма вызова [`glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L25996):**

  ```lm2
  image\gpu\sdl\glGetClipPlanexOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5534) · [Адаптер LMX: image.lm2:25989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25989) · [gl.xml:13303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d63cdc154ba14a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30204)

  **Форма вызова [`glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30204):**

  ```lm2
  image\gpu\sdl\glGetCoverageModulationTableNV(input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:10387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10387) · [Адаптер LMX: image.lm2:30197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30197) · [gl.xml:13521](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dde15399840bee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L15872)

  **Форма вызова [`glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L15872):**

  ```lm2
  image\gpu\sdl\glGetInternalformatSampleivNV(input_target input_internalformat input_samples input_pname input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10642) · [Адаптер LMX: image.lm2:15857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15857) · [gl.xml:13971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea12fd5179aab86f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L25300)

  **Форма вызова [`glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L25300):**

  ```lm2
  image\gpu\sdl\glGetMultisamplefv(input_pname input_index input_val)
  ```

  Источник: [SDL_opengl_glext.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1786) · [Адаптер LMX: image.lm2:25291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25291) · [glGetMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32af1971fa7bb17d).

  **По теме:** [DevDocs: glGetMultisamplefv](https://devdocs.io/opengl~4/glgetmultisample.xhtml#glGetMultisamplefv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L25307)

  **Форма вызова [`glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L25307):**

  ```lm2
  image\gpu\sdl\glGetMultisamplefvNV(input_pname input_index input_val)
  ```

  Источник: [SDL_opengl_glext.h:10253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10253) · [Адаптер LMX: image.lm2:25291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25291) · [glGetMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b97989ca05f5476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L48524)

  **Форма вызова [`glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L48524):**

  ```lm2
  image\gpu\sdl\glGetPolygonStipple(input_mask)
  ```

  Источник: [SDL_opengl.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-819) · [Адаптер LMX: image.lm2:48519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48519) · [glGetPolygonStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPolygonStipple.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a11223ab5b061a4).

  **По теме:** [DevDocs: glGetPolygonStipple](https://devdocs.io/opengl~2.1/glgetpolygonstipple.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L30239)

  **Форма вызова [`glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L30239):**

  ```lm2
  image\gpu\sdl\glGetnPolygonStipple(input_bufSize input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3132) · [Адаптер LMX: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [gl.xml:16378](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_113a8b11d4cb1cee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L30245)

  **Форма вызова [`glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L30245):**

  ```lm2
  image\gpu\sdl\glGetnPolygonStippleARB(input_bufSize input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:4273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4273) · [Адаптер LMX: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [gl.xml:16383](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60e5f07dfbd2c27e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L6625)

  **Форма вызова [`glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L6625):**

  ```lm2
  image\gpu\sdl\glMinSampleShading(input_value)
  ```

  Источник: [SDL_opengl_glext.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2055) · [Адаптер LMX: image.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6620) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1adf07c75e2141fd).

  **По теме:** [DevDocs: glMinSampleShading](https://devdocs.io/opengl~4/glminsampleshading.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L6630)

  **Форма вызова [`glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L6630):**

  ```lm2
  image\gpu\sdl\glMinSampleShadingARB(input_value)
  ```

  Источник: [SDL_opengl_glext.h:4312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4312) · [Адаптер LMX: image.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6620) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e16a2acce1287148).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L6639)

  **Форма вызова [`glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L6639):**

  ```lm2
  image\gpu\sdl\glMinSampleShadingOES(input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:6634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6634) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fb43e9b6e5df181).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L4710)

  **Форма вызова [`glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L4710):**

  ```lm2
  image\gpu\sdl\glPolygonMode(input_face input_mode)
  ```

  Источник: [SDL_opengl.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-813) · [Адаптер LMX: image.lm2:4691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4691) · [glPolygonMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_908a641b94a1062d).

  **По теме:** [DevDocs: glPolygonMode](https://devdocs.io/opengl~4/glpolygonmode.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L4723)

  **Форма вызова [`glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L4723):**

  ```lm2
  image\gpu\sdl\glPolygonModeNV(input_face input_mode)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3524) · [Адаптер LMX: image.lm2:4714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4714) · [glPolygonMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a7522e6a5748e8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L6069)

  **Форма вызова [`glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L6069):**

  ```lm2
  image\gpu\sdl\glPolygonOffset(input_factor input_units)
  ```

  Источник: [SDL_opengl.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-815) · [Адаптер LMX: image.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6060) · [glPolygonOffset.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffset.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c242300853ff8e5).

  **По теме:** [DevDocs: glPolygonOffset](https://devdocs.io/opengl~4/glpolygonoffset.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L6036)

  **Форма вызова [`glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L6036):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetClamp(input_factor input_units input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:3174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3174) · [Адаптер LMX: image.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6025) · [glPolygonOffsetClamp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_355ddcf3ed431f69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L6045)

  **Форма вызова [`glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L6045):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetClampEXT(input_factor input_units input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:8291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8291) · [Адаптер LMX: image.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6025) · [glPolygonOffsetClamp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aca5835d4cb9f5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L6007)

  **Форма вызова [`glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L6007):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetEXT(input_factor input_bias)
  ```

  Источник: [SDL_opengl_glext.h:8282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8282) · [Адаптер LMX: image.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6000) · [gl.xml:20502](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8b3b1775d9c376a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L5605)

  **Форма вызова [`glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L5605):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetxOES(input_factor input_units)
  ```

  Источник: [SDL_opengl_glext.h:5552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5552) · [Адаптер LMX: image.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5598) · [gl.xml:20513](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20513)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c30ae2b0c567ab17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L50223)

  **Форма вызова [`glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L50223):**

  ```lm2
  image\gpu\sdl\glPolygonStipple(input_mask)
  ```

  Источник: [SDL_opengl.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-817) · [Адаптер LMX: image.lm2:50217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50217) · [glPolygonStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPolygonStipple.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28b71425305a957b).

  **По теме:** [DevDocs: glPolygonStipple](https://devdocs.io/opengl~2.1/glpolygonstipple.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L12708)

  **Форма вызова [`glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L12708):**

  ```lm2
  image\gpu\sdl\glSampleCoverage(input_value input_invert)
  ```

  Источник: [SDL_opengl.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2800) · [Адаптер LMX: image.lm2:12699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12699) · [glSampleCoverage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleCoverage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcc4db00ed961e96).

  **По теме:** [DevDocs: glSampleCoverage](https://devdocs.io/opengl~4/glsamplecoverage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L27416)

  **Форма вызова [`glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L27416):**

  ```lm2
  image\gpu\sdl\glSampleCoverageARB(input_value input_invert)
  ```

  Источник: [SDL_opengl_glext.h:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4009) · [Адаптер LMX: image.lm2:27407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27407) · [glSampleCoverage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleCoverage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25811555d38f8724).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L42351)

  **Форма вызова [`glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L42351):**

  ```lm2
  image\gpu\sdl\glSampleMapATI(input_dst input_interp input_swizzle)
  ```

  Источник: [SDL_opengl_glext.h:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6510) · [Адаптер LMX: image.lm2:42342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42342) · [gl.xml:22879](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bc63a322c57f019).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L12689)

  **Форма вызова [`glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L12689):**

  ```lm2
  image\gpu\sdl\glSampleMaskEXT(input_value input_invert)
  ```

  Источник: [SDL_opengl_glext.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8160) · [Адаптер LMX: image.lm2:12682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12682) · [gl.xml:22885](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddc05b5578d9fbf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L31421)

  **Форма вызова [`glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L31421):**

  ```lm2
  image\gpu\sdl\glSampleMaskIndexedNV(input_index input_mask)
  ```

  Источник: [SDL_opengl_glext.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10254) · [Адаптер LMX: image.lm2:31414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31414) · [gl.xml:22890](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_588c6119b85d91f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L12695)

  **Форма вызова [`glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L12695):**

  ```lm2
  image\gpu\sdl\glSampleMaskSGIS(input_value input_invert)
  ```

  Источник: [SDL_opengl_glext.h:12419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12419) · [Адаптер LMX: image.lm2:12682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12682) · [gl.xml:22895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_028d1a2fc672ed4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L31432)

  **Форма вызова [`glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L31432):**

  ```lm2
  image\gpu\sdl\glSampleMaski(input_maskNumber input_mask)
  ```

  Источник: [SDL_opengl_glext.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1787) · [Адаптер LMX: image.lm2:31425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31425) · [glSampleMaski.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleMaski.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c318bd28f95fcb69).

  **По теме:** [DevDocs: glSampleMaski](https://devdocs.io/opengl~4/glsamplemaski.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L5070)

  **Форма вызова [`glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L5070):**

  ```lm2
  image\gpu\sdl\glSamplePatternEXT(input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:8161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8161) · [Адаптер LMX: image.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5065) · [gl.xml:22907](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f65f89aec08f9c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L5075)

  **Форма вызова [`glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L5075):**

  ```lm2
  image\gpu\sdl\glSamplePatternSGIS(input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:12420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12420) · [Адаптер LMX: image.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5065) · [gl.xml:22911](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22911)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f5e48070d8134f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18703)

  **Форма вызова [`glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18703):**

  ```lm2
  image\gpu\sdl\glConservativeRasterParameterfNV(input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10099) · [Адаптер LMX: image.lm2:18696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18696) · [gl.xml:9780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_821719bfe9eafbc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19133)

  **Форма вызова [`glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19133):**

  ```lm2
  image\gpu\sdl\glConservativeRasterParameteriNV(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:10115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10115) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_762411638fcde026).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L29573)

  **Форма вызова [`glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L29573):**

  ```lm2
  image\gpu\sdl\glLineStipple(input_factor input_pattern)
  ```

  Источник: [SDL_opengl.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-811) · [Адаптер LMX: image.lm2:29563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29563) · [glLineStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLineStipple.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02a3183d82095834).

  **По теме:** [DevDocs: glLineStipple](https://devdocs.io/opengl~2.1/gllinestipple.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L6657)

  **Форма вызова [`glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L6657):**

  ```lm2
  image\gpu\sdl\glLineWidth(input_width)
  ```

  <a id="worked-capi_d2ad1de2e9bf2907"></a>
  **Пример на LMX · `glLineWidth`**

  Посчитаем вызовы `glLineWidth` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glLineWidth(width)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-809) · [Адаптер LMX: image.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6652) · [glLineWidth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLineWidth.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2ad1de2e9bf2907).

  **По теме:** [DevDocs: glLineWidth](https://devdocs.io/opengl~4/gllinewidth.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L5817)

  **Форма вызова [`glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L5817):**

  ```lm2
  image\gpu\sdl\glLineWidthxOES(input_width)
  ```

  Источник: [SDL_opengl_glext.h:5542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5542) · [Адаптер LMX: image.lm2:5812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5812) · [gl.xml:17284](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9c178f1f2f3e9d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L18619)

  **Форма вызова [`glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L18619):**

  ```lm2
  image\gpu\sdl\glPointParameterf(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-716) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28be38e17ee62bd2).

  **По теме:** [DevDocs: glPointParameterf](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameterf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L18626)

  **Форма вызова [`glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L18626):**

  ```lm2
  image\gpu\sdl\glPointParameterfARB(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4194) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3092a427d3fed988).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L18633)

  **Форма вызова [`glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L18633):**

  ```lm2
  image\gpu\sdl\glPointParameterfEXT(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:8270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8270) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a1afd1f12e5c0d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L18640)

  **Форма вызова [`glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L18640):**

  ```lm2
  image\gpu\sdl\glPointParameterfSGIS(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12467) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_222c257dd11bc433).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L26614)

  **Форма вызова [`glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L26614):**

  ```lm2
  image\gpu\sdl\glPointParameterfv(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-717) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83c5f3ae444c1c59).

  **По теме:** [DevDocs: glPointParameterfv](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26622)

  **Форма вызова [`glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26622):**

  ```lm2
  image\gpu\sdl\glPointParameterfvARB(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4195) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d8ea99a13dbb5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26630)

  **Форма вызова [`glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26630):**

  ```lm2
  image\gpu\sdl\glPointParameterfvEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8271) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1525ddc24fab2a0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26638)

  **Форма вызова [`glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26638):**

  ```lm2
  image\gpu\sdl\glPointParameterfvSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12468) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f6d7f4fa01311fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L19164)

  **Форма вызова [`glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L19164):**

  ```lm2
  image\gpu\sdl\glPointParameteri(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-718) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_609b7085c40c4a57).

  **По теме:** [DevDocs: glPointParameteri](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameteri) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19171)

  **Форма вызова [`glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19171):**

  ```lm2
  image\gpu\sdl\glPointParameteriNV(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:11142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11142) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a6841e959a331ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L26862)

  **Форма вызова [`glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L26862):**

  ```lm2
  image\gpu\sdl\glPointParameteriv(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-719) · [Адаптер LMX: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26835) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_706d522c31030c3a).

  **По теме:** [DevDocs: glPointParameteriv](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26870)

  **Форма вызова [`glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26870):**

  ```lm2
  image\gpu\sdl\glPointParameterivNV(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11143) · [Адаптер LMX: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26835) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e89e17a84d682c74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L26461)

  **Форма вызова [`glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L26461):**

  ```lm2
  image\gpu\sdl\glPointParameterxvOES(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5550) · [Адаптер LMX: image.lm2:26454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26454)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e93358131e35748).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L31587)

  **Форма вызова [`glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L31587):**

  ```lm2
  image\gpu\sdl\glRasterSamplesEXT(input_samples input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:8321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8321) · [Адаптер LMX: image.lm2:31580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31580) · [gl.xml:22336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_338cc919d69ac2a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-color"></a>
### Цвета и маски записи

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `color`, `v` | Цвет отдельными компонентами, вектором или упакованным значением. В ColorMask компоненты являются разрешениями записи соответствующих каналов. |
| `index`, `clamp` | Номер цветового буфера или режим ограничения диапазона цвета. |
| `target`, `table`, `pname`, `params`, `format`, `internalformat`, `internalFormat`, `type` | Цветовая таблица/её свойство и формат передаваемых компонентов. |
| `data`, `count`, `size`, `stride`, `bufSize`, `start`, `width`, `x`, `y` | Массив цветов, число/размер записей, шаг в байтах, ёмкость результата и область копирования. |
| `components`, `op`, `value` | Набор компонентов и операция накопления цвета с коэффициентом value. |

- [`image\gpu\glAccum`](../../docs/core_catalog/bindings/image.lm2#L18583)

  **Форма вызова [`glAccum`](../../docs/core_catalog/bindings/image.lm2#L18583):**

  ```lm2
  image\gpu\sdl\glAccum(input_op input_value)
  ```

  Источник: [SDL_opengl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18574) · [glAccum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAccum.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aa43c860d64dc2f).

  **По теме:** [DevDocs: glAccum](https://devdocs.io/opengl~2.1/glaccum.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L18433)

  **Форма вызова [`glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L18433):**

  ```lm2
  image\gpu\sdl\glAccumxOES(input_op input_value)
  ```

  Источник: [SDL_opengl_glext.h:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5560) · [Адаптер LMX: image.lm2:18426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18426) · [gl.xml:7217](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47f028d34c5cea76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClampColor`](../../docs/core_catalog/bindings/image.lm2#L5292)

  **Форма вызова [`glClampColor`](../../docs/core_catalog/bindings/image.lm2#L5292):**

  ```lm2
  image\gpu\sdl\glClampColor(input_target input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1514) · [Адаптер LMX: image.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5285) · [glClampColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClampColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1dc2d4e775c6f6b).

  **По теме:** [DevDocs: glClampColor](https://devdocs.io/opengl~4/glclampcolor.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L5298)

  **Форма вызова [`glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L5298):**

  ```lm2
  image\gpu\sdl\glClampColorARB(input_target input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3290) · [Адаптер LMX: image.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5285) · [glClampColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClampColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab47468aaf4eeb82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L6288)

  buffer накопления

  **Форма вызова [`glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L6288):**

  ```lm2
  image\gpu\sdl\glClearAccum(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6272) · [SDL_opengl.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-896) · [Адаптер LMX: image.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f246fdf7faae376).

  **По теме:** [DevDocs: glClearAccum](https://devdocs.io/opengl~2.1/glclearaccum.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L5689)

  **Форма вызова [`glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L5689):**

  ```lm2
  image\gpu\sdl\glClearAccumxOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5563) · [Адаптер LMX: image.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5662) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b00fa4435fbea0fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColor`](../../docs/core_catalog/bindings/image.lm2#L4120)

  **Форма вызова [`glClearColor`](../../docs/core_catalog/bindings/image.lm2#L4120):**

  ```lm2
  image\gpu\sdl\glClearColor(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4097) · [glClearColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d03808138e7a5b5d).

  **По теме:** [DevDocs: glClearColor](https://devdocs.io/opengl~4/glclearcolor.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L7316)

  **Форма вызова [`glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L7316):**

  ```lm2
  image\gpu\sdl\glClearColorIiEXT(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:8827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8827) · [Адаптер LMX: image.lm2:7305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7305) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_148f01c2b50a8bb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L9174)

  **Форма вызова [`glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L9174):**

  ```lm2
  image\gpu\sdl\glClearColorIuiEXT(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:8828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8828) · [Адаптер LMX: image.lm2:9163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9163) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c329ae29f6887114).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L5701)

  **Форма вызова [`glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L5701):**

  ```lm2
  image\gpu\sdl\glClearColorxOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5526) · [Адаптер LMX: image.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5662) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dccb8a2736fd048b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3b`](../../docs/core_catalog/bindings/image.lm2#L3897)

  **Форма вызова [`glColor3b`](../../docs/core_catalog/bindings/image.lm2#L3897):**

  ```lm2
  image\gpu\sdl\glColor3b(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1029) · [Адаптер LMX: image.lm2:3888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3888) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_337ddf9629e8513b).

  **По теме:** [DevDocs: glColor3b](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3b) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49038)

  **Форма вызова [`glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49038):**

  ```lm2
  image\gpu\sdl\glColor3bv(input_v)
  ```

  <a id="worked-capi_92ed648f877a3f9b"></a>
  **Пример на LMX · `glColor3bv`**

  Посчитаем вызовы `glColor3bv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glColor3bv(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1056) · [Адаптер LMX: image.lm2:49032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49032) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ed648f877a3f9b).

  **По теме:** [DevDocs: glColor3bv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3bv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3d`](../../docs/core_catalog/bindings/image.lm2#L4299)

  **Форма вызова [`glColor3d`](../../docs/core_catalog/bindings/image.lm2#L4299):**

  ```lm2
  image\gpu\sdl\glColor3d(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1030) · [Адаптер LMX: image.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4290) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b694add004abe01).

  **По теме:** [DevDocs: glColor3d](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L49228)

  **Форма вызова [`glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L49228):**

  ```lm2
  image\gpu\sdl\glColor3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1057) · [Адаптер LMX: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49222) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1f52ae079eecb0e).

  **По теме:** [DevDocs: glColor3dv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3f`](../../docs/core_catalog/bindings/image.lm2#L6330)

  **Форма вызова [`glColor3f`](../../docs/core_catalog/bindings/image.lm2#L6330):**

  ```lm2
  image\gpu\sdl\glColor3f(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1031) · [Адаптер LMX: image.lm2:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6321) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_917766fea51aec52).

  **По теме:** [DevDocs: glColor3f](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L49695)

  **Форма вызова [`glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L49695):**

  ```lm2
  image\gpu\sdl\glColor3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49689) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3a1321d935cc1bf).

  **По теме:** [DevDocs: glColor3fv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6893)

  **Форма вызова [`glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6893):**

  ```lm2
  image\gpu\sdl\glColor3hNV(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10593) · [Адаптер LMX: image.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d70aa675057ae63d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49795)

  **Форма вызова [`glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49795):**

  ```lm2
  image\gpu\sdl\glColor3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10594) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b06edec0f9fbe93d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3i`](../../docs/core_catalog/bindings/image.lm2#L7365)

  **Форма вызова [`glColor3i`](../../docs/core_catalog/bindings/image.lm2#L7365):**

  ```lm2
  image\gpu\sdl\glColor3i(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1032) · [Адаптер LMX: image.lm2:7356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7356) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bdc10921ef7575c).

  **По теме:** [DevDocs: glColor3i](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L49951)

  **Форма вызова [`glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L49951):**

  ```lm2
  image\gpu\sdl\glColor3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1059) · [Адаптер LMX: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49945) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_089f82d08f6b0fa9).

  **По теме:** [DevDocs: glColor3iv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3s`](../../docs/core_catalog/bindings/image.lm2#L7734)

  **Форма вызова [`glColor3s`](../../docs/core_catalog/bindings/image.lm2#L7734):**

  ```lm2
  image\gpu\sdl\glColor3s(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1033) · [Адаптер LMX: image.lm2:7725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7725) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d6955b9bef1d83b).

  **По теме:** [DevDocs: glColor3s](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L50120)

  **Форма вызова [`glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L50120):**

  ```lm2
  image\gpu\sdl\glColor3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1060) · [Адаптер LMX: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50114) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d9e841602777f42).

  **По теме:** [DevDocs: glColor3sv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8153)

  **Форма вызова [`glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8153):**

  ```lm2
  image\gpu\sdl\glColor3ub(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1034) · [Адаптер LMX: image.lm2:8144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8144) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19a68644d8b6fdc2).

  **По теме:** [DevDocs: glColor3ub](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3ub) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L50247)

  **Форма вызова [`glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L50247):**

  ```lm2
  image\gpu\sdl\glColor3ubv(input_v)
  ```

  Источник: [SDL_opengl.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1061) · [Адаптер LMX: image.lm2:50241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50241) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a50d895c86c13633).

  **По теме:** [DevDocs: glColor3ubv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3ubv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9223)

  **Форма вызова [`glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9223):**

  ```lm2
  image\gpu\sdl\glColor3ui(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1035) · [Адаптер LMX: image.lm2:9214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9214) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7500938d6f7fe841).

  **По теме:** [DevDocs: glColor3ui](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3ui) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L50287)

  **Форма вызова [`glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L50287):**

  ```lm2
  image\gpu\sdl\glColor3uiv(input_v)
  ```

  Источник: [SDL_opengl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1062) · [Адаптер LMX: image.lm2:50281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50281) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b12c95cc87617f0).

  **По теме:** [DevDocs: glColor3uiv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3uiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3us`](../../docs/core_catalog/bindings/image.lm2#L9677)

  **Форма вызова [`glColor3us`](../../docs/core_catalog/bindings/image.lm2#L9677):**

  ```lm2
  image\gpu\sdl\glColor3us(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1036) · [Адаптер LMX: image.lm2:9668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9668) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_218ed8b0d7b8d4d8).

  **По теме:** [DevDocs: glColor3us](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3us) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L50327)

  **Форма вызова [`glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L50327):**

  ```lm2
  image\gpu\sdl\glColor3usv(input_v)
  ```

  Источник: [SDL_opengl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1063) · [Адаптер LMX: image.lm2:50321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50321) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e610db77a7df2c0f).

  **По теме:** [DevDocs: glColor3usv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3usv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L5722)

  **Форма вызова [`glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L5722):**

  ```lm2
  image\gpu\sdl\glColor3xOES(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5564) · [Адаптер LMX: image.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5713) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1b1f26294b7ba95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49319)

  **Форма вызова [`glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49319):**

  ```lm2
  image\gpu\sdl\glColor3xvOES(input_components)
  ```

  Источник: [SDL_opengl_glext.h:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5565) · [Адаптер LMX: image.lm2:49314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49314) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b2499e1ba9621a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4b`](../../docs/core_catalog/bindings/image.lm2#L3864)

  **Форма вызова [`glColor4b`](../../docs/core_catalog/bindings/image.lm2#L3864):**

  ```lm2
  image\gpu\sdl\glColor4b(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1038) · [Адаптер LMX: image.lm2:3852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3852) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0526b41494c20d63).

  **По теме:** [DevDocs: glColor4b](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4b) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L49044)

  **Форма вызова [`glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L49044):**

  ```lm2
  image\gpu\sdl\glColor4bv(input_v)
  ```

  Источник: [SDL_opengl.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1065) · [Адаптер LMX: image.lm2:49032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49032) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aafba2a4eeffa18).

  **По теме:** [DevDocs: glColor4bv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4bv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4d`](../../docs/core_catalog/bindings/image.lm2#L4266)

  **Форма вызова [`glColor4d`](../../docs/core_catalog/bindings/image.lm2#L4266):**

  ```lm2
  image\gpu\sdl\glColor4d(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1040) · [Адаптер LMX: image.lm2:4254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4254) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_963e7692fd4085d7).

  **По теме:** [DevDocs: glColor4d](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L49234)

  **Форма вызова [`glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L49234):**

  ```lm2
  image\gpu\sdl\glColor4dv(input_v)
  ```

  Источник: [SDL_opengl.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1066) · [Адаптер LMX: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49222) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c7d6417709d49a8).

  **По теме:** [DevDocs: glColor4dv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4f`](../../docs/core_catalog/bindings/image.lm2#L6297)

  **Форма вызова [`glColor4f`](../../docs/core_catalog/bindings/image.lm2#L6297):**

  ```lm2
  image\gpu\sdl\glColor4f(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1042) · [Адаптер LMX: image.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6272) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc0ae1adc903864).

  **По теме:** [DevDocs: glColor4f](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L49701)

  **Форма вызова [`glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L49701):**

  ```lm2
  image\gpu\sdl\glColor4fv(input_v)
  ```

  Источник: [SDL_opengl.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49689) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3b0854479c61e57).

  **По теме:** [DevDocs: glColor4fv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L6880)

  **Форма вызова [`glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L6880):**

  ```lm2
  image\gpu\sdl\glColor4hNV(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:10595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10595) · [Адаптер LMX: image.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6869) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51343c3f9f726ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49800)

  **Форма вызова [`glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49800):**

  ```lm2
  image\gpu\sdl\glColor4hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10596) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c20c0f9cadd95a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4i`](../../docs/core_catalog/bindings/image.lm2#L7332)

  **Форма вызова [`glColor4i`](../../docs/core_catalog/bindings/image.lm2#L7332):**

  ```lm2
  image\gpu\sdl\glColor4i(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1044) · [Адаптер LMX: image.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7320) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ee2e61191583d09).

  **По теме:** [DevDocs: glColor4i](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L49957)

  **Форма вызова [`glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L49957):**

  ```lm2
  image\gpu\sdl\glColor4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49945) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b740c7ca8e18acc).

  **По теме:** [DevDocs: glColor4iv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4s`](../../docs/core_catalog/bindings/image.lm2#L7701)

  **Форма вызова [`glColor4s`](../../docs/core_catalog/bindings/image.lm2#L7701):**

  ```lm2
  image\gpu\sdl\glColor4s(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1046) · [Адаптер LMX: image.lm2:7689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7689) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c9932cb0919508a).

  **По теме:** [DevDocs: glColor4s](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L50126)

  **Форма вызова [`glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L50126):**

  ```lm2
  image\gpu\sdl\glColor4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1069) · [Адаптер LMX: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50114) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65f91ef09c70b55b).

  **По теме:** [DevDocs: glColor4sv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L8120)

  **Форма вызова [`glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L8120):**

  ```lm2
  image\gpu\sdl\glColor4ub(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1048) · [Адаптер LMX: image.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8108) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d42371f4485d735).

  **По теме:** [DevDocs: glColor4ub](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4ub) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L50253)

  **Форма вызова [`glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L50253):**

  ```lm2
  image\gpu\sdl\glColor4ubv(input_v)
  ```

  Источник: [SDL_opengl.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1070) · [Адаптер LMX: image.lm2:50241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50241) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_159d986dd11da50d).

  **По теме:** [DevDocs: glColor4ubv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4ubv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L9190)

  **Форма вызова [`glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L9190):**

  ```lm2
  image\gpu\sdl\glColor4ui(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1050) · [Адаптер LMX: image.lm2:9178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9178) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7793030a1a25b2e).

  **По теме:** [DevDocs: glColor4ui](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4ui) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L50293)

  **Форма вызова [`glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L50293):**

  ```lm2
  image\gpu\sdl\glColor4uiv(input_v)
  ```

  Источник: [SDL_opengl.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1071) · [Адаптер LMX: image.lm2:50281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50281) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ff4505377c4c707).

  **По теме:** [DevDocs: glColor4uiv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4uiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4us`](../../docs/core_catalog/bindings/image.lm2#L9644)

  **Форма вызова [`glColor4us`](../../docs/core_catalog/bindings/image.lm2#L9644):**

  ```lm2
  image\gpu\sdl\glColor4us(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1052) · [Адаптер LMX: image.lm2:9632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9632) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_052126233ddec51e).

  **По теме:** [DevDocs: glColor4us](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4us) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L50333)

  **Форма вызова [`glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L50333):**

  ```lm2
  image\gpu\sdl\glColor4usv(input_v)
  ```

  Источник: [SDL_opengl.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1072) · [Адаптер LMX: image.lm2:50321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50321) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6e49f8a6a7f89a1).

  **По теме:** [DevDocs: glColor4usv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4usv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L5709)

  **Форма вызова [`glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L5709):**

  ```lm2
  image\gpu\sdl\glColor4xOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5529) · [Адаптер LMX: image.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5662) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a347f8338c5fb479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49324)

  **Форма вызова [`glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49324):**

  ```lm2
  image\gpu\sdl\glColor4xvOES(input_components)
  ```

  Источник: [SDL_opengl_glext.h:5566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5566) · [Адаптер LMX: image.lm2:49314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49314) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b05076d5388ab5ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27778)

  **Форма вызова [`glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27778):**

  ```lm2
  image\gpu\sdl\glColorFormatNV(input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11920) · [Адаптер LMX: image.lm2:27769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27769) · [gl.xml:9100](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69c160029f0da13c).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMask`](../../docs/core_catalog/bindings/image.lm2#L3790)

  **Форма вызова [`glColorMask`](../../docs/core_catalog/bindings/image.lm2#L3790):**

  ```lm2
  image\gpu\sdl\glColorMask(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-795) · [Адаптер LMX: image.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3775) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d48b7d750e180bb2).

  **По теме:** [DevDocs: glColorMask](https://devdocs.io/opengl~4/glcolormask.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31609)

  **Форма вызова [`glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31609):**

  ```lm2
  image\gpu\sdl\glColorMaskIndexedEXT(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengl_glext.h:7617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7617) · [Адаптер LMX: image.lm2:31592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31592) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e85777bab0b4856).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L31622)

  **Форма вызова [`glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L31622):**

  ```lm2
  image\gpu\sdl\glColorMaski(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengl_glext.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1502) · [Адаптер LMX: image.lm2:31592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31592) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd69ac61eef30b65).

  **По теме:** [DevDocs: glColorMaski](https://devdocs.io/opengl~4/glcolormask.xhtml#glColorMaski) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L31643)

  **Форма вызова [`glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L31643):**

  ```lm2
  image\gpu\sdl\glColorMaskiEXT(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1370) · [Адаптер LMX: image.lm2:31626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31626) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15e8566269f9641f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L31656)

  **Форма вызова [`glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L31656):**

  ```lm2
  image\gpu\sdl\glColorMaskiOES(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengles2_gl2ext.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-324) · [Адаптер LMX: image.lm2:31626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31626) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5846896d1c9d49a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23801)

  **Форма вызова [`glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23801):**

  ```lm2
  image\gpu\sdl\glColorP3ui(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1920) · [Адаптер LMX: image.lm2:23794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec2138c19e8ccdca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27266)

  **Форма вызова [`glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27266):**

  ```lm2
  image\gpu\sdl\glColorP3uiv(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1921) · [Адаптер LMX: image.lm2:27259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2f4493f5606b72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L23807)

  **Форма вызова [`glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L23807):**

  ```lm2
  image\gpu\sdl\glColorP4ui(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1922) · [Адаптер LMX: image.lm2:23794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_447ddc4842a4f76a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L27272)

  **Форма вызова [`glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L27272):**

  ```lm2
  image\gpu\sdl\glColorP4uiv(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1923) · [Адаптер LMX: image.lm2:27259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a7020cae7a960d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22801)

  **Форма вызова [`glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22801):**

  ```lm2
  image\gpu\sdl\glColorSubTable(input_target input_start input_count input_format input_type input_data)
  ```

  Источник: [SDL_opengl.h:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2378) · [Адаптер LMX: image.lm2:22778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22778) · [glColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35485bdcbcd3297b).

  **По теме:** [DevDocs: glColorSubTable](https://devdocs.io/opengl~2.1/glcolorsubtable.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22773)

  **Форма вызова [`glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22773):**

  ```lm2
  image\gpu\sdl\glColorSubTableEXT(input_target input_start input_count input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6894) · [Адаптер LMX: image.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22750) · [glColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_916f41e1630c8354).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTable`](../../docs/core_catalog/bindings/image.lm2#L15852)

  GL_ARB_imaging

  **Форма вызова [`glColorTable`](../../docs/core_catalog/bindings/image.lm2#L15852):**

  ```lm2
  image\gpu\sdl\glColorTable(input_target input_internalformat input_width input_format input_type input_table)
  ```

  Источник: [SDL_opengl.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2291) · [Адаптер LMX: image.lm2:15822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15822) · [SDL_opengl.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2374) · [Адаптер LMX: image.lm2:15822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b9482d31bab161b).

  **По теме:** [DevDocs: glColorTable](https://devdocs.io/opengl~2.1/glcolortable.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L15720)

  **Форма вызова [`glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L15720):**

  ```lm2
  image\gpu\sdl\glColorTableEXT(input_target input_internalFormat input_width input_format input_type input_table)
  ```

  Источник: [SDL_opengl_glext.h:8215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8215) · [Адаптер LMX: image.lm2:15691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15691) · [glColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e7e835c181de833).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18008)

  **Форма вызова [`glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18008):**

  ```lm2
  image\gpu\sdl\glColorTableParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2386) · [Адаптер LMX: image.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17997) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6b9452d44bb4399).

  **По теме:** [DevDocs: glColorTableParameterfv](https://devdocs.io/opengl~2.1/glcolortableparameter.xml#glColorTableParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17959)

  **Форма вызова [`glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17959):**

  ```lm2
  image\gpu\sdl\glColorTableParameterfvSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13006) · [Адаптер LMX: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17948) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_255e9f2f61191a81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18216)

  **Форма вызова [`glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18216):**

  ```lm2
  image\gpu\sdl\glColorTableParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2383) · [Адаптер LMX: image.lm2:18205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18205) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4ffa1d07ebdb257).

  **По теме:** [DevDocs: glColorTableParameteriv](https://devdocs.io/opengl~2.1/glcolortableparameter.xml#glColorTableParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L18137)

  **Форма вызова [`glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L18137):**

  ```lm2
  image\gpu\sdl\glColorTableParameterivSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13007) · [Адаптер LMX: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18126) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf55600f7bb681ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15785)

  **Форма вызова [`glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15785):**

  ```lm2
  image\gpu\sdl\glColorTableSGI(input_target input_internalformat input_width input_format input_type input_table)
  ```

  Источник: [SDL_opengl_glext.h:13005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13005) · [Адаптер LMX: image.lm2:15756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15756) · [glColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8b34b4cdfac6caa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22745)

  **Форма вызова [`glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22745):**

  ```lm2
  image\gpu\sdl\glCopyColorSubTable(input_target input_start input_x input_y input_width)
  ```

  Источник: [SDL_opengl.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2389) · [Адаптер LMX: image.lm2:22731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22731) · [glCopyColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb61109d9bc3d45a).

  **По теме:** [DevDocs: glCopyColorSubTable](https://devdocs.io/opengl~2.1/glcopycolorsubtable.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22727)

  **Форма вызова [`glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22727):**

  ```lm2
  image\gpu\sdl\glCopyColorSubTableEXT(input_target input_start input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:6895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6895) · [Адаптер LMX: image.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22713) · [glCopyColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f86a85faf001d4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L15352)

  **Форма вызова [`glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L15352):**

  ```lm2
  image\gpu\sdl\glCopyColorTable(input_target input_internalformat input_x input_y input_width)
  ```

  Источник: [SDL_opengl.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2392) · [Адаптер LMX: image.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15330) · [glCopyColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b23fb8f43c5d51b5).

  **По теме:** [DevDocs: glCopyColorTable](https://devdocs.io/opengl~2.1/glcopycolortable.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15311)

  **Форма вызова [`glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15311):**

  ```lm2
  image\gpu\sdl\glCopyColorTableSGI(input_target input_internalformat input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:13008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13008) · [Адаптер LMX: image.lm2:15289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15289) · [glCopyColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55a2331d5418ab6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L14288)

  **Форма вызова [`glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L14288):**

  ```lm2
  image\gpu\sdl\glGetColorTable(input_target input_format input_type input_table)
  ```

  Источник: [SDL_opengl.h:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2395) · [Адаптер LMX: image.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14271) · [glGetColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_739db359eaee3d98).

  **По теме:** [DevDocs: glGetColorTable](https://devdocs.io/opengl~2.1/glgetcolortable.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14042)

  **Форма вызова [`glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14042):**

  ```lm2
  image\gpu\sdl\glGetColorTableEXT(input_target input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8216) · [Адаптер LMX: image.lm2:14025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14025) · [glGetColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d5c34a51eaa0735).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17129)

  **Форма вызова [`glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17129):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2398) · [Адаптер LMX: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17115) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_290b4b8307f9235f).

  **По теме:** [DevDocs: glGetColorTableParameterfv](https://devdocs.io/opengl~2.1/glgetcolortableparameter.xml#glGetColorTableParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17062)

  **Форма вызова [`glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17062):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8218) · [Адаптер LMX: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17048) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33cbebb5d45c3346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17069)

  **Форма вызова [`glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17069):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfvSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13010) · [Адаптер LMX: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f76a759c430657e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17523)

  **Форма вызова [`glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17523):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2401) · [Адаптер LMX: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17509) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_856f940f090c5b03).

  **По теме:** [DevDocs: glGetColorTableParameteriv](https://devdocs.io/opengl~2.1/glgetcolortableparameter.xml#glGetColorTableParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17362)

  **Форма вызова [`glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17362):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8217) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e86619355ad1366a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L17369)

  **Форма вызова [`glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L17369):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterivSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13011) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb9659d7fb6e163b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14072)

  **Форма вызова [`glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14072):**

  ```lm2
  image\gpu\sdl\glGetColorTableSGI(input_target input_format input_type input_table)
  ```

  Источник: [SDL_opengl_glext.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13009) · [Адаптер LMX: image.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a89feba70cf0baa7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L13659)

  **Форма вызова [`glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L13659):**

  ```lm2
  image\gpu\sdl\glGetnColorTable(input_target input_format input_type input_bufSize input_table)
  ```

  Источник: [SDL_opengl_glext.h:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3133) · [Адаптер LMX: image.lm2:13646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13646) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4edcf2d5802d79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L13668)

  **Форма вызова [`glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L13668):**

  ```lm2
  image\gpu\sdl\glGetnColorTableARB(input_target input_format input_type input_bufSize input_table)
  ```

  Источник: [SDL_opengl_glext.h:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4274) · [Адаптер LMX: image.lm2:13646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13646) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30cc372977d03073).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L3877)

  **Форма вызова [`glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L3877):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3b(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-725) · [Адаптер LMX: image.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3868) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f4e2e3bb282099e).

  **По теме:** [DevDocs: glSecondaryColor3b](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3b) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3884)

  **Форма вызова [`glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3884):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8357) · [Адаптер LMX: image.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3868) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a81c3b78907925e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49018)

  **Форма вызова [`glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49018):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-726) · [Адаптер LMX: image.lm2:49008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49008) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cfca901391ee1849).

  **По теме:** [DevDocs: glSecondaryColor3bv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3bv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49023)

  **Форма вызова [`glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49023):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8358) · [Адаптер LMX: image.lm2:49008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49008) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4482c518b271b595).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L4279)

  **Форма вызова [`glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L4279):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3d(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-727) · [Адаптер LMX: image.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4270) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae54b1c1e36c8900).

  **По теме:** [DevDocs: glSecondaryColor3d](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-enable"></a>
### Включение и проверка режимов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cap`, `target`, `array` | Выбираемый режим GPU или вид клиентского массива. |
| `index` | Индекс буфера/слота для режима с отдельным состоянием по индексам. |

- [`image\gpu\glDisable`](../../docs/core_catalog/bindings/image.lm2#L4627)

  **Форма вызова [`glDisable`](../../docs/core_catalog/bindings/image.lm2#L4627):**

  ```lm2
  image\gpu\sdl\glDisable(input_cap)
  ```

  Источник: [SDL_opengl.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c11df8e33a1999b).

  **По теме:** [DevDocs: glDisable](https://devdocs.io/opengl~4/glenable.xhtml#glDisable) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L4633)

  1.1

  **Форма вызова [`glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L4633):**

  ```lm2
  image\gpu\sdl\glDisableClientState(input_cap)
  ```

  Источник: [SDL_opengl.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-844) · [Адаптер LMX: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4622) · [glEnableClientState.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEnableClientState.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f7dcff799067091).

  **По теме:** [DevDocs: glDisableClientState](https://devdocs.io/opengl~2.1/glenableclientstate.xml#glDisableClientState) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23406)

  **Форма вызова [`glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23406):**

  ```lm2
  image\gpu\sdl\glDisableClientStateIndexedEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7430) · [Адаптер LMX: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8818f97b96998c9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23412)

  **Форма вызова [`glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23412):**

  ```lm2
  image\gpu\sdl\glDisableClientStateiEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7517) · [Адаптер LMX: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6c45f0a08ea7076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23629)

  **Форма вызова [`glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23629):**

  ```lm2
  image\gpu\sdl\glDisableIndexedEXT(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7435) · [Адаптер LMX: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3ff46128f153412).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisablei`](../../docs/core_catalog/bindings/image.lm2#L23635)

  **Форма вызова [`glDisablei`](../../docs/core_catalog/bindings/image.lm2#L23635):**

  ```lm2
  image\gpu\sdl\glDisablei(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1506) · [Адаптер LMX: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1aada61d9391d64).

  **По теме:** [DevDocs: glDisablei](https://devdocs.io/opengl~4/glenable.xhtml#glDisablei) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23687)

  **Форма вызова [`glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23687):**

  ```lm2
  image\gpu\sdl\glDisableiEXT(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1365) · [Адаптер LMX: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7420c61e36be5966).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L23693)

  **Форма вызова [`glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L23693):**

  ```lm2
  image\gpu\sdl\glDisableiNV(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3746) · [Адаптер LMX: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37df9e44dce1bcc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L23699)

  **Форма вызова [`glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L23699):**

  ```lm2
  image\gpu\sdl\glDisableiOES(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-319) · [Адаптер LMX: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b75ae896c9c99e46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnable`](../../docs/core_catalog/bindings/image.lm2#L4638)

  **Форма вызова [`glEnable`](../../docs/core_catalog/bindings/image.lm2#L4638):**

  ```lm2
  image\gpu\sdl\glEnable(input_cap)
  ```

  Источник: [SDL_opengl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8df119f41fcb55a1).

  **По теме:** [DevDocs: glEnable](https://devdocs.io/opengl~4/glenable.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L4644)

  1.1

  **Форма вызова [`glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L4644):**

  ```lm2
  image\gpu\sdl\glEnableClientState(input_cap)
  ```

  <a id="worked-capi_dfc473768f2f64ea"></a>
  **Пример на LMX · `glEnableClientState`**

  Вызовем `glEnableClientState` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glEnableClientState(cap)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4622) · [glEnableClientState.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEnableClientState.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfc473768f2f64ea).

  **По теме:** [DevDocs: glEnableClientState](https://devdocs.io/opengl~2.1/glenableclientstate.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23418)

  **Форма вызова [`glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23418):**

  ```lm2
  image\gpu\sdl\glEnableClientStateIndexedEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7429) · [Адаптер LMX: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_befad0a2b4298ffd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23424)

  **Форма вызова [`glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23424):**

  ```lm2
  image\gpu\sdl\glEnableClientStateiEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7516) · [Адаптер LMX: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2ea3b12be7fbd41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23641)

  **Форма вызова [`glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23641):**

  ```lm2
  image\gpu\sdl\glEnableIndexedEXT(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:7434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7434) · [Адаптер LMX: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e05aae3b765765f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnablei`](../../docs/core_catalog/bindings/image.lm2#L23647)

  **Форма вызова [`glEnablei`](../../docs/core_catalog/bindings/image.lm2#L23647):**

  ```lm2
  image\gpu\sdl\glEnablei(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1505) · [Адаптер LMX: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6535bcc7c1c552c5).

  **По теме:** [DevDocs: glEnablei](https://devdocs.io/opengl~4/glenable.xhtml#glEnablei) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23705)

  **Форма вызова [`glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23705):**

  ```lm2
  image\gpu\sdl\glEnableiEXT(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1364) · [Адаптер LMX: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5eb54f81ce19bfaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L23711)

  **Форма вызова [`glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L23711):**

  ```lm2
  image\gpu\sdl\glEnableiNV(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3745) · [Адаптер LMX: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f164902ac081713).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L23717)

  **Форма вызова [`glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L23717):**

  ```lm2
  image\gpu\sdl\glEnableiOES(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-318) · [Адаптер LMX: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54b4e9e96e123445).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L4618)

  **Форма вызова [`glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L4618):**

  ```lm2
  image\gpu\sdl\glIsEnabled(input_cap)
  ```

  Источник: [SDL_opengl.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-839) · [Адаптер LMX: image.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4613) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5438b9409dc0f5a6).

  **По теме:** [DevDocs: glIsEnabled](https://devdocs.io/opengl~4/glisenabled.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23612)

  **Форма вызова [`glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23612):**

  ```lm2
  image\gpu\sdl\glIsEnabledIndexedEXT(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:7436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7436) · [Адаптер LMX: image.lm2:23605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23605) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d411471754b078e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L23618)

  **Форма вызова [`glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L23618):**

  ```lm2
  image\gpu\sdl\glIsEnabledi(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1507) · [Адаптер LMX: image.lm2:23605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23605) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58bd219cda15f690).

  **По теме:** [DevDocs: glIsEnabledi](https://devdocs.io/opengl~4/glisenabled.xhtml#glIsEnabledi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L23664)

  **Форма вызова [`glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L23664):**

  ```lm2
  image\gpu\sdl\glIsEnablediEXT(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1371) · [Адаптер LMX: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23657) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a0a8027b93bf880).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L23670)

  **Форма вызова [`glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L23670):**

  ```lm2
  image\gpu\sdl\glIsEnablediNV(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3747) · [Адаптер LMX: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23657) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe55765309b662df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L23676)

  **Форма вызова [`glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L23676):**

  ```lm2
  image\gpu\sdl\glIsEnablediOES(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-325) · [Адаптер LMX: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23657) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d693d7b59291f913).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-logic"></a>
### Логические операции и рекомендации

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `opcode` | Логическая операция, объединяющая исходный цвет и содержимое цели. |
| `target`, `mode` | Категория рекомендации драйверу и предпочитаемый режим качества/скорости. |

- [`image\gpu\glHint`](../../docs/core_catalog/bindings/image.lm2#L5322)

  **Форма вызова [`glHint`](../../docs/core_catalog/bindings/image.lm2#L5322):**

  ```lm2
  image\gpu\sdl\glHint(input_target input_mode)
  ```

  Источник: [SDL_opengl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:5313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5313) · [glHint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glHint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d12abf6198d0b42a).

  **По теме:** [DevDocs: glHint](https://devdocs.io/opengl~4/glhint.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L19309)

  **Форма вызова [`glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L19309):**

  ```lm2
  image\gpu\sdl\glHintPGI(input_target input_mode)
  ```

  Источник: [SDL_opengl_glext.h:12315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12315) · [Адаптер LMX: image.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19302) · [gl.xml:16576](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff1613ec7bb6ae69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L5019)

  **Форма вызова [`glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L5019):**

  ```lm2
  image\gpu\sdl\glLogicOp(input_opcode)
  ```

  <a id="worked-capi_89f391518e0b091d"></a>
  **Пример на LMX · `glLogicOp`**

  Посчитаем вызовы `glLogicOp` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glLogicOp(opcode)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-801) · [Адаптер LMX: image.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5011) · [glLogicOp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLogicOp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89f391518e0b091d).

  **По теме:** [DevDocs: glLogicOp](https://devdocs.io/opengl~4/gllogicop.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Значение очистки индексного цветового буфера. |

- [`image\gpu\glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L5967)

  Разное

  **Форма вызова [`glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L5967):**

  ```lm2
  image\gpu\sdl\glClearIndex(input_c)
  ```

  <a id="worked-capi_ce0b300749791127"></a>
  **Пример на LMX · `glClearIndex`**

  Вызовем `glClearIndex` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glClearIndex(c)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-782) · [Адаптер LMX: image.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5961) · [SDL_opengl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-787) · [Адаптер LMX: image.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5961)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce0b300749791127).

  **По теме:** [DevDocs: glClearIndex](https://devdocs.io/opengl~2.1/glclearindex.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
