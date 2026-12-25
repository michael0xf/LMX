# Цвет, глубина и raster state — 1

Цвет, глубина и raster state — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image.gpu\SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L44351)

  Устанавливает текущее значение ссылки на трафарет в командном buffer.

  **Форма вызова [`SDL_SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L44351):**

  ```lm2
  image.gpu\sdl\SetGPUStencilReference(input_render_pass input_reference)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2012)

  Источник: [SDL_gpu.h:3343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3343) · [LMX adapter: image.lm2:44344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44344) · [SDL_gpu.h:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3351) · [LMX adapter: image.lm2:44344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78b409cca7aa9c5).

  <a id="reading-method-capi_b78b409cca7aa9c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L5627)

  **Форма вызова [`glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L5627):**

  ```lm2
  image.gpu\sdl\glActiveStencilFaceEXT(input_face)
  ```

  Источник: [SDL_opengl_glext.h:8565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8565) · [LMX adapter: image.lm2:5622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5622) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d3e8a71a9714967).

  <a id="reading-method-capi_2d3e8a71a9714967"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L5006)

  depth buffer

  **Форма вызова [`glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L5006):**

  ```lm2
  image.gpu\sdl\glClearDepth(input_depth)
  ```

  <a id="worked-capi_3de5b7a742d010ba"></a>
  **Пример на LMX · `glClearDepth`**

  Вызовем `glClearDepth` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glClearDepth(depth)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-879) · [LMX adapter: image.lm2:5000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5000) · [SDL_opengl.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-883) · [LMX adapter: image.lm2:5000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3de5b7a742d010ba).

  <a id="reading-method-capi_3de5b7a742d010ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L5129)

  **Форма вызова [`glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L5129):**

  ```lm2
  image.gpu\sdl\glClearDepthdNV(input_depth)
  ```

  Источник: [SDL_opengl_glext.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10154) · [LMX adapter: image.lm2:5124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5124) · [gl.xml:8551](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a0d122206aa248c).

  <a id="reading-method-capi_0a0d122206aa248c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L6768)

  **Форма вызова [`glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L6768):**

  ```lm2
  image.gpu\sdl\glClearDepthf(input_d)
  ```

  Источник: [SDL_opengl_glext.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2234) · [LMX adapter: image.lm2:6763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6763) · [glClearDepth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearDepth.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8543e943cd7703f).

  <a id="reading-method-capi_f8543e943cd7703f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L5038)

  **Форма вызова [`glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L5038):**

  ```lm2
  image.gpu\sdl\glClearDepthfOES(input_depth)
  ```

  Источник: [SDL_opengl_glext.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5654) · [LMX adapter: image.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5033) · [glClearDepth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearDepth.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e3c0b6d581ef3ff).

  <a id="reading-method-capi_7e3c0b6d581ef3ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L6412)

  **Форма вызова [`glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L6412):**

  ```lm2
  image.gpu\sdl\glClearDepthxOES(input_depth)
  ```

  Источник: [SDL_opengl_glext.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5527) · [LMX adapter: image.lm2:6407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6407) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05bf58a8932bfcd8).

  <a id="reading-method-capi_05bf58a8932bfcd8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L7919)

  **Форма вызова [`glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L7919):**

  ```lm2
  image.gpu\sdl\glClearStencil(input_s)
  ```

  Источник: [SDL_opengl.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1277) · [LMX adapter: image.lm2:7914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7914) · [glClearStencil.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearStencil.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0923adc96b0d9b11).

  <a id="reading-method-capi_0923adc96b0d9b11"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L5028)

  **Форма вызова [`glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L5028):**

  ```lm2
  image.gpu\sdl\glDepthBoundsEXT(input_zmin input_zmax)
  ```

  Источник: [SDL_opengl_glext.h:7090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7090) · [LMX adapter: image.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5022) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_873e29bae078075d).

  <a id="reading-method-capi_873e29bae078075d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L5475)

  **Форма вызова [`glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L5475):**

  ```lm2
  image.gpu\sdl\glDepthBoundsdNV(input_zmin input_zmax)
  ```

  Источник: [SDL_opengl_glext.h:10155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10155) · [LMX adapter: image.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5469) · [gl.xml:10957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14e6f840c0551fe9).

  <a id="reading-method-capi_14e6f840c0551fe9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L5672)

  **Форма вызова [`glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L5672):**

  ```lm2
  image.gpu\sdl\glDepthFunc(input_func)
  ```

  Источник: [SDL_opengl.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-885) · [LMX adapter: image.lm2:5666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5666) · [glDepthFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae2d6f4667d2593c).

  <a id="reading-method-capi_ae2d6f4667d2593c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L4780)

  **Форма вызова [`glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L4780):**

  ```lm2
  image.gpu\sdl\glDepthMask(input_flag)
  ```

  Источник: [SDL_opengl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-887) · [LMX adapter: image.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4774) · [glDepthMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1bccc29a9c295b2).

  <a id="reading-method-capi_c1bccc29a9c295b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L5018)

  **Форма вызова [`glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L5018):**

  ```lm2
  image.gpu\sdl\glDepthRange(input_near_val input_far_val)
  ```

  Источник: [SDL_opengl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-889) · [LMX adapter: image.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5010) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_431a4040f573a430).

  <a id="reading-method-capi_431a4040f573a430"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L39434)

  **Форма вызова [`glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L39434):**

  ```lm2
  image.gpu\sdl\glDepthRangeArraydvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:5194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5194) · [LMX adapter: image.lm2:39425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39425) · [gl.xml:10979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef3c2fb73cdd79c1).

  <a id="reading-method-capi_ef3c2fb73cdd79c1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L39558)

  **Форма вызова [`glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L39558):**

  ```lm2
  image.gpu\sdl\glDepthRangeArrayfvNV(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3742) · [LMX adapter: image.lm2:39549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39549) · [gl.xml:10985](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03893a2c9553e9b3).

  <a id="reading-method-capi_03893a2c9553e9b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L39565)

  **Форма вызова [`glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L39565):**

  ```lm2
  image.gpu\sdl\glDepthRangeArrayfvOES(input_first input_count input_v)
  ```

  Источник: [SDL_opengles2_gl2ext.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-782) · [LMX adapter: image.lm2:39549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39549) · [gl.xml:10991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50514acfa5c095a1).

  <a id="reading-method-capi_50514acfa5c095a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L39442)

  **Форма вызова [`glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L39442):**

  ```lm2
  image.gpu\sdl\glDepthRangeArrayv(input_first input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2314) · [LMX adapter: image.lm2:39425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39425) · [glDepthRangeArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRangeArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86505d17345af217).

  <a id="reading-method-capi_86505d17345af217"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L30221)

  **Форма вызова [`glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L30221):**

  ```lm2
  image.gpu\sdl\glDepthRangeIndexed(input_index input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2315) · [LMX adapter: image.lm2:30213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30213) · [glDepthRangeIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRangeIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcb0097f645bec6a).

  <a id="reading-method-capi_dcb0097f645bec6a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L30228)

  **Форма вызова [`glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L30228):**

  ```lm2
  image.gpu\sdl\glDepthRangeIndexeddNV(input_index input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5195) · [LMX adapter: image.lm2:30213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30213) · [gl.xml:11009](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11009)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ac649bf61260ad2).

  <a id="reading-method-capi_0ac649bf61260ad2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L35011)

  **Форма вызова [`glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L35011):**

  ```lm2
  image.gpu\sdl\glDepthRangeIndexedfNV(input_index input_n input_f)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3743) · [LMX adapter: image.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35003) · [gl.xml:11015](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53713ceb0be96711).

  <a id="reading-method-capi_53713ceb0be96711"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L35018)

  **Форма вызова [`glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L35018):**

  ```lm2
  image.gpu\sdl\glDepthRangeIndexedfOES(input_index input_n input_f)
  ```

  Источник: [SDL_opengles2_gl2ext.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-783) · [LMX adapter: image.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35003) · [gl.xml:11021](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2e7866d38f8acb8).

  <a id="reading-method-capi_e2e7866d38f8acb8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L5465)

  **Форма вызова [`glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L5465):**

  ```lm2
  image.gpu\sdl\glDepthRangedNV(input_zNear input_zFar)
  ```

  Источник: [SDL_opengl_glext.h:10153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10153) · [LMX adapter: image.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5459) · [gl.xml:11027](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e35b8774de0fdf73).

  <a id="reading-method-capi_e35b8774de0fdf73"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L6938)

  **Форма вызова [`glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L6938):**

  ```lm2
  image.gpu\sdl\glDepthRangef(input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2233) · [LMX adapter: image.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6932) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05715a8c7ac17fec).

  <a id="reading-method-capi_05715a8c7ac17fec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L5048)

  **Форма вызова [`glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L5048):**

  ```lm2
  image.gpu\sdl\glDepthRangefOES(input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5656) · [LMX adapter: image.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5042) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_568a7ce1dde3884d).

  <a id="reading-method-capi_568a7ce1dde3884d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L6456)

  **Форма вызова [`glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L6456):**

  ```lm2
  image.gpu\sdl\glDepthRangexOES(input_n input_f)
  ```

  Источник: [SDL_opengl_glext.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5530) · [LMX adapter: image.lm2:6450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6450) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2796db04f07b400).

  <a id="reading-method-capi_b2796db04f07b400"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L46146)

  **Форма вызова [`glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L46146):**

  ```lm2
  image.gpu\sdl\glResolveDepthValuesNV()
  ```

  Источник: [SDL_opengl_glext.h:11333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11333) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4db42cc256ee5e9).

  <a id="reading-method-capi_b4db42cc256ee5e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-raster-state-blend"></a>
### Смешивание и alpha

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `ref` | Функция alpha-test и опорное значение alpha. |
| `mode`, `factor` | Режим смешивания/сочетания alpha и коэффициент выбранной операции. |

- [`image.gpu\glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L12403)

  **Форма вызова [`glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L12403):**

  ```lm2
  image.gpu\sdl\glAlphaFunc(input_func input_ref)
  ```

  Источник: [SDL_opengl.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-797) · [LMX adapter: image.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12393) · [glAlphaFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAlphaFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4c4adf41be3042).

  <a id="reading-method-capi_bb4c4adf41be3042"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L12414)

  **Форма вызова [`glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L12414):**

  ```lm2
  image.gpu\sdl\glAlphaFuncQCOM(input_func input_ref)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3810) · [LMX adapter: image.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12407) · [gl.xml:7304](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7629c75708fc740).

  <a id="reading-method-capi_a7629c75708fc740"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L17452)

  **Форма вызова [`glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L17452):**

  ```lm2
  image.gpu\sdl\glAlphaFuncxOES(input_func input_ref)
  ```

  Источник: [SDL_opengl_glext.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5525) · [LMX adapter: image.lm2:17445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17445) · [gl.xml:7314](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_566335281fb6b6bd).

  <a id="reading-method-capi_566335281fb6b6bd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L5732)

  **Форма вызова [`glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L5732):**

  ```lm2
  image.gpu\sdl\glAlphaToCoverageDitherControlNV(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:9858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9858) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5727) · [gl.xml:7319](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_587fd732c17e0cb8).

  <a id="reading-method-capi_587fd732c17e0cb8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L4853)

  **Форма вызова [`glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L4853):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactorbSUN(input_factor)
  ```

  <a id="worked-capi_3b250577348a46f3"></a>
  **Пример на LMX · `glGlobalAlphaFactorbSUN`**

  Посчитаем вызовы `glGlobalAlphaFactorbSUN` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glGlobalAlphaFactorbSUN(factor)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:13049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13049) · [LMX adapter: image.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4848) · [gl.xml:16538](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b250577348a46f3).

  <a id="reading-method-capi_3b250577348a46f3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L5138)

  **Форма вызова [`glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L5138):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactordSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13053) · [LMX adapter: image.lm2:5133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5133) · [gl.xml:16542](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87502bd702c1bda8).

  <a id="reading-method-capi_87502bd702c1bda8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L6787)

  **Форма вызова [`glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L6787):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactorfSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13052) · [LMX adapter: image.lm2:6782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6782) · [gl.xml:16546](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3943e5b50aefb63).

  <a id="reading-method-capi_f3943e5b50aefb63"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L7710)

  **Форма вызова [`glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L7710):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactoriSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13051) · [LMX adapter: image.lm2:7700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7700) · [gl.xml:16550](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efc11e68ed89a344).

  <a id="reading-method-capi_efc11e68ed89a344"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L8159)

  **Форма вызова [`glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L8159):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactorsSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13050) · [LMX adapter: image.lm2:8154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8154) · [gl.xml:16554](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07b7730f07be69f8).

  <a id="reading-method-capi_07b7730f07be69f8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L8512)

  **Форма вызова [`glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L8512):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactorubSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13054) · [LMX adapter: image.lm2:8507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8507) · [gl.xml:16558](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039900b5ba7e15a9).

  <a id="reading-method-capi_039900b5ba7e15a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L8836)

  **Форма вызова [`glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L8836):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactoruiSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13056) · [LMX adapter: image.lm2:8831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8831) · [gl.xml:16562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f6d05e58e70e859).

  <a id="reading-method-capi_5f6d05e58e70e859"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L9926)

  **Форма вызова [`glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L9926):**

  ```lm2
  image.gpu\sdl\glGlobalAlphaFactorusSUN(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:13055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13055) · [LMX adapter: image.lm2:9921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9921) · [gl.xml:16566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33a9fb27d4263ee3).

  <a id="reading-method-capi_33a9fb27d4263ee3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Номер источника света или сторона материала, свойство и его значение/массив компонентов. |
| `mode`, `coord`, `fog`, `value` | Модель освещения/тумана и координата или значение тумана. |
| `points`, `type`, `stride`, `n` | Массив координат тумана, тип компонентов и шаг в байтах; n задаёт число элементов таблицы функции тумана. |
| `device`, `allowed_frames_in_flight` | Устройство SDL и разрешённое число незавершённых кадров, ограничивающее задержку показа. |

- [`image.gpu\SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L43813)

  Настраивает максимально допустимое количество frame в полете.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L43813):**

  ```lm2
  image.gpu\sdl\SetGPUAllowedFramesInFlight(input_device input_allowed_frames_in_flight)
  ```

  <a id="worked-capi_347235a1e1c2b617"></a>
  **Пример на LMX · `SDL_SetGPUAllowedFramesInFlight`**

  Сохраним ответ `SetGPUAllowedFramesInFlight` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\SetGPUAllowedFramesInFlight(device allowed_frames_in_flight)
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

  Источник: [SDL_gpu.h:4198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4198) · [LMX adapter: image.lm2:43804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43804) · [SDL_gpu.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4223) · [LMX adapter: image.lm2:43804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_347235a1e1c2b617).

  <a id="reading-method-capi_347235a1e1c2b617"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5691)

  **Форма вызова [`glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5691):**

  ```lm2
  image.gpu\sdl\glBindLightParameterEXT(input_light input_value)
  ```

  Источник: [SDL_opengl_glext.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9311) · [LMX adapter: image.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5685) · [gl.xml:7691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8d866507a70c201).

  <a id="reading-method-capi_a8d866507a70c201"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5637)

  **Форма вызова [`glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5637):**

  ```lm2
  image.gpu\sdl\glBindMaterialParameterEXT(input_face input_value)
  ```

  Источник: [SDL_opengl_glext.h:9312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9312) · [LMX adapter: image.lm2:5631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5631) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7f9f5506847451f).

  <a id="reading-method-capi_f7f9f5506847451f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L5566)

  **Форма вызова [`glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L5566):**

  ```lm2
  image.gpu\sdl\glColorMaterial(input_face input_mode)
  ```

  Источник: [SDL_opengl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1223) · [LMX adapter: image.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5556) · [glColorMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f2ab086e8257eb7).

  <a id="reading-method-capi_8f2ab086e8257eb7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20697)

  **Форма вызова [`glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L20697):**

  ```lm2
  image.gpu\sdl\glFogCoordFormatNV(input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11925) · [LMX adapter: image.lm2:20690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20690) · [gl.xml:12232](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21daf686c801b0df).

  <a id="reading-method-capi_21daf686c801b0df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L5115)

  **Форма вызова [`glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L5115):**

  ```lm2
  image.gpu\sdl\glFogCoordd(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-722) · [LMX adapter: image.lm2:5110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5110) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_182f927015ab38ff).

  <a id="reading-method-capi_182f927015ab38ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L5120)

  **Форма вызова [`glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L5120):**

  ```lm2
  image.gpu\sdl\glFogCoorddEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7670) · [LMX adapter: image.lm2:5110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5110) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be0df5537c2ca5c9).

  <a id="reading-method-capi_be0df5537c2ca5c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L46898)

  **Форма вызова [`glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L46898):**

  ```lm2
  image.gpu\sdl\glFogCoorddv(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-723) · [LMX adapter: image.lm2:46893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46893) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf7233f2872e1d6e).

  <a id="reading-method-capi_cf7233f2872e1d6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L46903)

  **Форма вызова [`glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L46903):**

  ```lm2
  image.gpu\sdl\glFogCoorddvEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7671) · [LMX adapter: image.lm2:46893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46893) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a25dac4249f2142).

  <a id="reading-method-capi_5a25dac4249f2142"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L6754)

  **Форма вызова [`glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L6754):**

  ```lm2
  image.gpu\sdl\glFogCoordf(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-720) · [LMX adapter: image.lm2:6749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6749) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_633c462096a87316).

  <a id="reading-method-capi_633c462096a87316"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L6759)

  **Форма вызова [`glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L6759):**

  ```lm2
  image.gpu\sdl\glFogCoordfEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7668) · [LMX adapter: image.lm2:6749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6749) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8348d36a7d91cea1).

  <a id="reading-method-capi_8348d36a7d91cea1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L47282)

  **Форма вызова [`glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L47282):**

  ```lm2
  image.gpu\sdl\glFogCoordfv(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-721) · [LMX adapter: image.lm2:47277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47277) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2f5f7917c866867).

  <a id="reading-method-capi_f2f5f7917c866867"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L47287)

  **Форма вызова [`glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L47287):**

  ```lm2
  image.gpu\sdl\glFogCoordfvEXT(input_coord)
  ```

  Источник: [SDL_opengl_glext.h:7669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7669) · [LMX adapter: image.lm2:47277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47277) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d341040b3dc5066).

  <a id="reading-method-capi_7d341040b3dc5066"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L7483)

  **Форма вызова [`glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L7483):**

  ```lm2
  image.gpu\sdl\glFogCoordhNV(input_fog)
  ```

  Источник: [SDL_opengl_glext.h:10613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10613) · [LMX adapter: image.lm2:7478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7478) · [gl.xml:12301](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fd852e1ce0e1eee).

  <a id="reading-method-capi_7fd852e1ce0e1eee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L47589)

  **Форма вызова [`glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L47589):**

  ```lm2
  image.gpu\sdl\glFogCoordhvNV(input_fog)
  ```

  Источник: [SDL_opengl_glext.h:10614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10614) · [LMX adapter: image.lm2:47584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47584) · [gl.xml:12306](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0250d633f7b3973b).

  <a id="reading-method-capi_0250d633f7b3973b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L29211)

  **Форма вызова [`glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L29211):**

  ```lm2
  image.gpu\sdl\glFogFuncSGIS(input_n input_points)
  ```

  Источник: [SDL_opengl_glext.h:12387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12387) · [LMX adapter: image.lm2:29204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29204) · [gl.xml:12311](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5439de69acf8c93c).

  <a id="reading-method-capi_5439de69acf8c93c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogf`](../../docs/core_catalog/bindings/image.lm2#L17683)

  Туман

  **Форма вызова [`glFogf`](../../docs/core_catalog/bindings/image.lm2#L17683):**

  ```lm2
  image.gpu\sdl\glFogf(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1453) · [LMX adapter: image.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17674) · [SDL_opengl.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1457) · [LMX adapter: image.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7901da728e022a2).

  <a id="reading-method-capi_b7901da728e022a2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogfv`](../../docs/core_catalog/bindings/image.lm2#L25314)

  **Форма вызова [`glFogfv`](../../docs/core_catalog/bindings/image.lm2#L25314):**

  ```lm2
  image.gpu\sdl\glFogfv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1461) · [LMX adapter: image.lm2:25305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25305) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba8eda07e36d71e3).

  <a id="reading-method-capi_ba8eda07e36d71e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogi`](../../docs/core_catalog/bindings/image.lm2#L18182)

  **Форма вызова [`glFogi`](../../docs/core_catalog/bindings/image.lm2#L18182):**

  ```lm2
  image.gpu\sdl\glFogi(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1459) · [LMX adapter: image.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18174) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de9a88678df05954).

  <a id="reading-method-capi_de9a88678df05954"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogiv`](../../docs/core_catalog/bindings/image.lm2#L25546)

  **Форма вызова [`glFogiv`](../../docs/core_catalog/bindings/image.lm2#L25546):**

  ```lm2
  image.gpu\sdl\glFogiv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1463) · [LMX adapter: image.lm2:25537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25537) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e56ec6d92a757bf).

  <a id="reading-method-capi_1e56ec6d92a757bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L17474)

  **Форма вызова [`glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L17474):**

  ```lm2
  image.gpu\sdl\glFogxOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5531) · [LMX adapter: image.lm2:17467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17467) · [gl.xml:12346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f707fdc7d96e6a3).

  <a id="reading-method-capi_3f707fdc7d96e6a3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L25101)

  **Форма вызова [`glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L25101):**

  ```lm2
  image.gpu\sdl\glFogxvOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5532) · [LMX adapter: image.lm2:25094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25094) · [gl.xml:12356](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffc1ede21fa068dd).

  <a id="reading-method-capi_ffc1ede21fa068dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L5540)

  **Форма вызова [`glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L5540):**

  ```lm2
  image.gpu\sdl\glFragmentColorMaterialSGIX(input_face input_mode)
  ```

  Источник: [SDL_opengl_glext.h:12704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12704) · [LMX adapter: image.lm2:5534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_164f2a6740695734).

  <a id="reading-method-capi_164f2a6740695734"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L17618)

  **Форма вызова [`glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L17618):**

  ```lm2
  image.gpu\sdl\glFragmentLightModelfSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12709) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc73ddaa951e3339).

  <a id="reading-method-capi_cc73ddaa951e3339"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L25257)

  **Форма вызова [`glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L25257):**

  ```lm2
  image.gpu\sdl\glFragmentLightModelfvSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12710) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_884eff02afa4ceac).

  <a id="reading-method-capi_884eff02afa4ceac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L18120)

  **Форма вызова [`glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L18120):**

  ```lm2
  image.gpu\sdl\glFragmentLightModeliSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12711) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76077c1a16a75374).

  <a id="reading-method-capi_76077c1a16a75374"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L25505)

  **Форма вызова [`glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L25505):**

  ```lm2
  image.gpu\sdl\glFragmentLightModelivSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12712) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3153d2f436dc263).

  <a id="reading-method-capi_d3153d2f436dc263"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13879)

  **Форма вызова [`glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13879):**

  ```lm2
  image.gpu\sdl\glFragmentLightfSGIX(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12705) · [LMX adapter: image.lm2:13871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13871) · [gl.xml:12390](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d804b0dd7088885).

  <a id="reading-method-capi_7d804b0dd7088885"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16960)

  **Форма вызова [`glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16960):**

  ```lm2
  image.gpu\sdl\glFragmentLightfvSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12706) · [LMX adapter: image.lm2:16952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16952) · [gl.xml:12396](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42e4e4bdf5b00c04).

  <a id="reading-method-capi_42e4e4bdf5b00c04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14034)

  **Форма вызова [`glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14034):**

  ```lm2
  image.gpu\sdl\glFragmentLightiSGIX(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12707) · [LMX adapter: image.lm2:14026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14026) · [gl.xml:12402](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a973d366e534a7).

  <a id="reading-method-capi_d8a973d366e534a7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17143)

  **Форма вызова [`glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17143):**

  ```lm2
  image.gpu\sdl\glFragmentLightivSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12708) · [LMX adapter: image.lm2:17135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17135) · [gl.xml:12408](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb3004c5d603e155).

  <a id="reading-method-capi_fb3004c5d603e155"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13853)

  **Форма вызова [`glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L13853):**

  ```lm2
  image.gpu\sdl\glFragmentMaterialfSGIX(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12713) · [LMX adapter: image.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13845) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57d0aecc08e72b32).

  <a id="reading-method-capi_57d0aecc08e72b32"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16934)

  **Форма вызова [`glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16934):**

  ```lm2
  image.gpu\sdl\glFragmentMaterialfvSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12714) · [LMX adapter: image.lm2:16926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16926) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c4ce308a8e9c933).

  <a id="reading-method-capi_9c4ce308a8e9c933"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14008)

  **Форма вызова [`glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14008):**

  ```lm2
  image.gpu\sdl\glFragmentMaterialiSGIX(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12715) · [LMX adapter: image.lm2:14000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1f7c97e2f163ef7).

  <a id="reading-method-capi_c1f7c97e2f163ef7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17117)

  **Форма вызова [`glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17117):**

  ```lm2
  image.gpu\sdl\glFragmentMaterialivSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12716) · [LMX adapter: image.lm2:17109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17109) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_318cc9e8e911586e).

  <a id="reading-method-capi_318cc9e8e911586e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L46322)

  **Форма вызова [`glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L46322):**

  ```lm2
  image.gpu\sdl\glGetFogFuncSGIS(input_points)
  ```

  Источник: [SDL_opengl_glext.h:12388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12388) · [LMX adapter: image.lm2:46317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46317) · [gl.xml:13695](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94eadc7d37c9dc2a).

  <a id="reading-method-capi_94eadc7d37c9dc2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16084)

  **Форма вызова [`glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16084):**

  ```lm2
  image.gpu\sdl\glGetFragmentLightfvSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12717) · [LMX adapter: image.lm2:16076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16076) · [gl.xml:13721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_481d7207759c3645).

  <a id="reading-method-capi_481d7207759c3645"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16380)

  **Форма вызова [`glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16380):**

  ```lm2
  image.gpu\sdl\glGetFragmentLightivSGIX(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12718) · [LMX adapter: image.lm2:16372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16372) · [gl.xml:13727](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bfd3e42da5e7002).

  <a id="reading-method-capi_9bfd3e42da5e7002"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16058)

  **Форма вызова [`glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16058):**

  ```lm2
  image.gpu\sdl\glGetFragmentMaterialfvSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12719) · [LMX adapter: image.lm2:16050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16050) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5062ded9ea0bda0).

  <a id="reading-method-capi_d5062ded9ea0bda0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16354)

  **Форма вызова [`glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L16354):**

  ```lm2
  image.gpu\sdl\glGetFragmentMaterialivSGIX(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12720) · [LMX adapter: image.lm2:16346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16346) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5b063dce314714f).

  <a id="reading-method-capi_d5b063dce314714f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L16100)

  **Форма вызова [`glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L16100):**

  ```lm2
  image.gpu\sdl\glGetLightfv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1205) · [LMX adapter: image.lm2:16088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16088) · [glGetLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_114accdaa5067b38).

  <a id="reading-method-capi_114accdaa5067b38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L16396)

  **Форма вызова [`glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L16396):**

  ```lm2
  image.gpu\sdl\glGetLightiv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1207) · [LMX adapter: image.lm2:16384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16384) · [glGetLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9db952339d5138bb).

  <a id="reading-method-capi_9db952339d5138bb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L15963)

  **Форма вызова [`glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L15963):**

  ```lm2
  image.gpu\sdl\glGetLightxOES(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5576) · [LMX adapter: image.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15955) · [gl.xml:14028](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72723ceee78da0a1).

  <a id="reading-method-capi_72723ceee78da0a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16072)

  **Форма вызова [`glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16072):**

  ```lm2
  image.gpu\sdl\glGetMaterialfv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1220) · [LMX adapter: image.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16062) · [glGetMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1544ee857b04ae00).

  <a id="reading-method-capi_1544ee857b04ae00"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L16368)

  **Форма вызова [`glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L16368):**

  ```lm2
  image.gpu\sdl\glGetMaterialiv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1221) · [LMX adapter: image.lm2:16358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16358) · [glGetMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f012fd47dbb8265d).

  <a id="reading-method-capi_f012fd47dbb8265d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L13781)

  **Форма вызова [`glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L13781):**

  ```lm2
  image.gpu\sdl\glGetMaterialxOES(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5578) · [LMX adapter: image.lm2:13773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13773) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca6ec4ceb63518a4).

  <a id="reading-method-capi_ca6ec4ceb63518a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L18126)

  **Форма вызова [`glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L18126):**

  ```lm2
  image.gpu\sdl\glLightEnviSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12721) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2138216ec12e8390).

  <a id="reading-method-capi_2138216ec12e8390"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L17690)

  **Форма вызова [`glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L17690):**

  ```lm2
  image.gpu\sdl\glLightModelf(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1210) · [LMX adapter: image.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17674) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_189270896166ab1a).

  <a id="reading-method-capi_189270896166ab1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L25321)

  **Форма вызова [`glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L25321):**

  ```lm2
  image.gpu\sdl\glLightModelfv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1212) · [LMX adapter: image.lm2:25305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25305) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1cd0324ee6dff66f).

  <a id="reading-method-capi_1cd0324ee6dff66f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L18189)

  **Форма вызова [`glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L18189):**

  ```lm2
  image.gpu\sdl\glLightModeli(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1211) · [LMX adapter: image.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18174) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de4dc32b91e913ca).

  <a id="reading-method-capi_de4dc32b91e913ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L25553)

  **Форма вызова [`glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L25553):**

  ```lm2
  image.gpu\sdl\glLightModeliv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1213) · [LMX adapter: image.lm2:25537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25537) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_237b3fb13c68aa56).

  <a id="reading-method-capi_237b3fb13c68aa56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L17480)

  **Форма вызова [`glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L17480):**

  ```lm2
  image.gpu\sdl\glLightModelxOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5538) · [LMX adapter: image.lm2:17467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecbb68aaae4723a6).

  <a id="reading-method-capi_ecbb68aaae4723a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L25107)

  **Форма вызова [`glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L25107):**

  ```lm2
  image.gpu\sdl\glLightModelxvOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5539) · [LMX adapter: image.lm2:25094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa793fe76cd55dcd).

  <a id="reading-method-capi_fa793fe76cd55dcd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightf`](../../docs/core_catalog/bindings/image.lm2#L13895)

  **Форма вызова [`glLightf`](../../docs/core_catalog/bindings/image.lm2#L13895):**

  ```lm2
  image.gpu\sdl\glLightf(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1198) · [LMX adapter: image.lm2:13883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13883) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29afa7a06e0739a8).

  <a id="reading-method-capi_29afa7a06e0739a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightfv`](../../docs/core_catalog/bindings/image.lm2#L16977)

  **Форма вызова [`glLightfv`](../../docs/core_catalog/bindings/image.lm2#L16977):**

  ```lm2
  image.gpu\sdl\glLightfv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1200) · [LMX adapter: image.lm2:16964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16964) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e9b46075daeaf9ad).

  <a id="reading-method-capi_e9b46075daeaf9ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLighti`](../../docs/core_catalog/bindings/image.lm2#L14050)

  **Форма вызова [`glLighti`](../../docs/core_catalog/bindings/image.lm2#L14050):**

  ```lm2
  image.gpu\sdl\glLighti(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1199) · [LMX adapter: image.lm2:14038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14038) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6b5a65814c92fcf).

  <a id="reading-method-capi_f6b5a65814c92fcf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightiv`](../../docs/core_catalog/bindings/image.lm2#L17160)

  **Форма вызова [`glLightiv`](../../docs/core_catalog/bindings/image.lm2#L17160):**

  ```lm2
  image.gpu\sdl\glLightiv(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1202) · [LMX adapter: image.lm2:17147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17147) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8af5ed9af337f70).

  <a id="reading-method-capi_a8af5ed9af337f70"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L13800)

  **Форма вызова [`glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L13800):**

  ```lm2
  image.gpu\sdl\glLightxOES(input_light input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5540) · [LMX adapter: image.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13792) · [gl.xml:17251](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c21fd1a98948aa6b).

  <a id="reading-method-capi_c21fd1a98948aa6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L16879)

  **Форма вызова [`glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L16879):**

  ```lm2
  image.gpu\sdl\glLightxvOES(input_light input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5541) · [LMX adapter: image.lm2:16871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16871) · [gl.xml:17263](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d135fe5b355b13da).

  <a id="reading-method-capi_d135fe5b355b13da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L13867)

  **Форма вызова [`glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L13867):**

  ```lm2
  image.gpu\sdl\glMaterialf(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1215) · [LMX adapter: image.lm2:13857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13857) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa1b486347122064).

  <a id="reading-method-capi_aa1b486347122064"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16948)

  **Форма вызова [`glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16948):**

  ```lm2
  image.gpu\sdl\glMaterialfv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1217) · [LMX adapter: image.lm2:16938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16938) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_030eac80613da420).

  <a id="reading-method-capi_030eac80613da420"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMateriali`](../../docs/core_catalog/bindings/image.lm2#L14022)

  **Форма вызова [`glMateriali`](../../docs/core_catalog/bindings/image.lm2#L14022):**

  ```lm2
  image.gpu\sdl\glMateriali(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1216) · [LMX adapter: image.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14012) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6da5831c8ac07732).

  <a id="reading-method-capi_6da5831c8ac07732"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L17131)

  **Форма вызова [`glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L17131):**

  ```lm2
  image.gpu\sdl\glMaterialiv(input_face input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1218) · [LMX adapter: image.lm2:17121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17121) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_555032c428a68d87).

  <a id="reading-method-capi_555032c428a68d87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L13788)

  **Форма вызова [`glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L13788):**

  ```lm2
  image.gpu\sdl\glMaterialxOES(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5544) · [LMX adapter: image.lm2:13773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13773) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce672b9fbdcd3735).

  <a id="reading-method-capi_ce672b9fbdcd3735"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L16867)

  **Форма вызова [`glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L16867):**

  ```lm2
  image.gpu\sdl\glMaterialxvOES(input_face input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5545) · [LMX adapter: image.lm2:16859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd08367b3502eca3).

  <a id="reading-method-capi_dd08367b3502eca3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glClipControl`](../../docs/core_catalog/bindings/image.lm2#L5903)

  **Форма вызова [`glClipControl`](../../docs/core_catalog/bindings/image.lm2#L5903):**

  ```lm2
  image.gpu\sdl\glClipControl(input_origin input_depth)
  ```

  Источник: [SDL_opengl_glext.h:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3017) · [LMX adapter: image.lm2:5896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5896) · [glClipControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClipControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56db0392efd380b8).

  <a id="reading-method-capi_56db0392efd380b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L5914)

  **Форма вызова [`glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L5914):**

  ```lm2
  image.gpu\sdl\glClipControlEXT(input_origin input_depth)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1184) · [LMX adapter: image.lm2:5907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5907) · [glClipControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClipControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5c998228a92149b).

  <a id="reading-method-capi_a5c998228a92149b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L24966)

  **Форма вызова [`glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L24966):**

  ```lm2
  image.gpu\sdl\glClipPlane(input_plane input_equation)
  ```

  Источник: [SDL_opengl.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-827) · [LMX adapter: image.lm2:24957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24957) · [glClipPlane.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClipPlane.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2485526b433063fe).

  <a id="reading-method-capi_2485526b433063fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L25229)

  **Форма вызова [`glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L25229):**

  ```lm2
  image.gpu\sdl\glClipPlanefOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5655) · [LMX adapter: image.lm2:25222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25222) · [gl.xml:8764](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91f9b944ad4540eb).

  <a id="reading-method-capi_91f9b944ad4540eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L25090)

  **Форма вызова [`glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L25090):**

  ```lm2
  image.gpu\sdl\glClipPlanexOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5528) · [LMX adapter: image.lm2:25083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25083) · [gl.xml:8780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abc6be66a55e1b5b).

  <a id="reading-method-capi_abc6be66a55e1b5b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L4795)

  **Форма вызова [`glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L4795):**

  ```lm2
  image.gpu\sdl\glCoverageMaskNV(input_mask)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2747) · [LMX adapter: image.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4790) · [gl.xml:10418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10418)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_320250911ccc7ad0).

  <a id="reading-method-capi_320250911ccc7ad0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L5530)

  **Форма вызова [`glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L5530):**

  ```lm2
  image.gpu\sdl\glCoverageModulationNV(input_components)
  ```

  Источник: [SDL_opengl_glext.h:10388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10388) · [LMX adapter: image.lm2:5525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5525) · [gl.xml:10422](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3305567a665bc9d9).

  <a id="reading-method-capi_3305567a665bc9d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L29222)

  **Форма вызова [`glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L29222):**

  ```lm2
  image.gpu\sdl\glCoverageModulationTableNV(input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:10386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10386) · [LMX adapter: image.lm2:29215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29215) · [gl.xml:10426](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10426)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20928ded19d4064d).

  <a id="reading-method-capi_20928ded19d4064d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L5883)

  **Форма вызова [`glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L5883):**

  ```lm2
  image.gpu\sdl\glCoverageOperationNV(input_operation)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2748) · [LMX adapter: image.lm2:5878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5878) · [gl.xml:10431](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10431)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc4fc9e4f194d965).

  <a id="reading-method-capi_bc4fc9e4f194d965"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCullFace`](../../docs/core_catalog/bindings/image.lm2#L5807)

  **Форма вызова [`glCullFace`](../../docs/core_catalog/bindings/image.lm2#L5807):**

  ```lm2
  image.gpu\sdl\glCullFace(input_mode)
  ```

  Источник: [SDL_opengl.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-803) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5787) · [glCullFace.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCullFace.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f6121489ae1d5f9).

  <a id="reading-method-capi_6f6121489ae1d5f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L24629)

  **Форма вызова [`glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L24629):**

  ```lm2
  image.gpu\sdl\glCullParameterdvEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7051) · [LMX adapter: image.lm2:24622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4642df6c3a4c15d4).

  <a id="reading-method-capi_4642df6c3a4c15d4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L24711)

  **Форма вызова [`glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L24711):**

  ```lm2
  image.gpu\sdl\glCullParameterfvEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7052) · [LMX adapter: image.lm2:24704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24704)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4d34afa946beec4).

  <a id="reading-method-capi_e4d34afa946beec4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L8799)

  **Форма вызова [`glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L8799):**

  ```lm2
  image.gpu\sdl\glFragmentCoverageColorNV(input_color)
  ```

  Источник: [SDL_opengl_glext.h:10319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10319) · [LMX adapter: image.lm2:8794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8794) · [gl.xml:12366](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12366)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ca3d042fba7bdfe).

  <a id="reading-method-capi_4ca3d042fba7bdfe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L5822)

  **Форма вызова [`glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L5822):**

  ```lm2
  image.gpu\sdl\glFrontFace(input_mode)
  ```

  Источник: [SDL_opengl.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-805) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5787) · [glFrontFace.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFrontFace.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_812015f94d5b828d).

  <a id="reading-method-capi_812015f94d5b828d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L24618)

  **Форма вызова [`glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L24618):**

  ```lm2
  image.gpu\sdl\glGetClipPlane(input_plane input_equation)
  ```

  Источник: [SDL_opengl.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-829) · [LMX adapter: image.lm2:24608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24608) · [glGetClipPlane.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetClipPlane.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b55083be7641d3b).

  <a id="reading-method-capi_3b55083be7641d3b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L24689)

  **Форма вызова [`glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L24689):**

  ```lm2
  image.gpu\sdl\glGetClipPlanefOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5658) · [LMX adapter: image.lm2:24682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24682) · [gl.xml:13292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932bc69ae29170ba).

  <a id="reading-method-capi_932bc69ae29170ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L24653)

  **Форма вызова [`glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L24653):**

  ```lm2
  image.gpu\sdl\glGetClipPlanexOES(input_plane input_equation)
  ```

  Источник: [SDL_opengl_glext.h:5534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5534) · [LMX adapter: image.lm2:24646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24646) · [gl.xml:13303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d63cdc154ba14a3).

  <a id="reading-method-capi_6d63cdc154ba14a3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L28754)

  **Форма вызова [`glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L28754):**

  ```lm2
  image.gpu\sdl\glGetCoverageModulationTableNV(input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:10387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10387) · [LMX adapter: image.lm2:28747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28747) · [gl.xml:13521](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dde15399840bee7).

  <a id="reading-method-capi_5dde15399840bee7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L15035)

  **Форма вызова [`glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L15035):**

  ```lm2
  image.gpu\sdl\glGetInternalformatSampleivNV(input_target input_internalformat input_samples input_pname input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10642) · [LMX adapter: image.lm2:15021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15021) · [gl.xml:13971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea12fd5179aab86f).

  <a id="reading-method-capi_ea12fd5179aab86f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L23964)

  **Форма вызова [`glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L23964):**

  ```lm2
  image.gpu\sdl\glGetMultisamplefv(input_pname input_index input_val)
  ```

  Источник: [SDL_opengl_glext.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1786) · [LMX adapter: image.lm2:23955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23955) · [glGetMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32af1971fa7bb17d).

  <a id="reading-method-capi_32af1971fa7bb17d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L23971)

  **Форма вызова [`glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L23971):**

  ```lm2
  image.gpu\sdl\glGetMultisamplefvNV(input_pname input_index input_val)
  ```

  Источник: [SDL_opengl_glext.h:10253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10253) · [LMX adapter: image.lm2:23955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23955) · [glGetMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b97989ca05f5476).

  <a id="reading-method-capi_1b97989ca05f5476"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L46342)

  **Форма вызова [`glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L46342):**

  ```lm2
  image.gpu\sdl\glGetPolygonStipple(input_mask)
  ```

  Источник: [SDL_opengl.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-819) · [LMX adapter: image.lm2:46337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46337) · [glGetPolygonStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPolygonStipple.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a11223ab5b061a4).

  <a id="reading-method-capi_3a11223ab5b061a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L28789)

  **Форма вызова [`glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L28789):**

  ```lm2
  image.gpu\sdl\glGetnPolygonStipple(input_bufSize input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3132) · [LMX adapter: image.lm2:28782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28782) · [gl.xml:16378](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_113a8b11d4cb1cee).

  <a id="reading-method-capi_113a8b11d4cb1cee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L28795)

  **Форма вызова [`glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L28795):**

  ```lm2
  image.gpu\sdl\glGetnPolygonStippleARB(input_bufSize input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:4273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4273) · [LMX adapter: image.lm2:28782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28782) · [gl.xml:16383](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60e5f07dfbd2c27e).

  <a id="reading-method-capi_60e5f07dfbd2c27e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L7282)

  **Форма вызова [`glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L7282):**

  ```lm2
  image.gpu\sdl\glMinSampleShading(input_value)
  ```

  Источник: [SDL_opengl_glext.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2055) · [LMX adapter: image.lm2:7277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7277) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1adf07c75e2141fd).

  <a id="reading-method-capi_1adf07c75e2141fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L7287)

  **Форма вызова [`glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L7287):**

  ```lm2
  image.gpu\sdl\glMinSampleShadingARB(input_value)
  ```

  Источник: [SDL_opengl_glext.h:4312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4312) · [LMX adapter: image.lm2:7277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7277) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e16a2acce1287148).

  <a id="reading-method-capi_e16a2acce1287148"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L7296)

  **Форма вызова [`glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L7296):**

  ```lm2
  image.gpu\sdl\glMinSampleShadingOES(input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-475) · [LMX adapter: image.lm2:7291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7291) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fb43e9b6e5df181).

  <a id="reading-method-capi_9fb43e9b6e5df181"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L5574)

  **Форма вызова [`glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L5574):**

  ```lm2
  image.gpu\sdl\glPolygonMode(input_face input_mode)
  ```

  Источник: [SDL_opengl.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-813) · [LMX adapter: image.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5556) · [glPolygonMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_908a641b94a1062d).

  <a id="reading-method-capi_908a641b94a1062d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L5586)

  **Форма вызова [`glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L5586):**

  ```lm2
  image.gpu\sdl\glPolygonModeNV(input_face input_mode)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3524) · [LMX adapter: image.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5578) · [glPolygonMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a7522e6a5748e8e).

  <a id="reading-method-capi_6a7522e6a5748e8e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L6836)

  **Форма вызова [`glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L6836):**

  ```lm2
  image.gpu\sdl\glPolygonOffset(input_factor input_units)
  ```

  Источник: [SDL_opengl.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-815) · [LMX adapter: image.lm2:6828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6828) · [glPolygonOffset.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffset.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c242300853ff8e5).

  <a id="reading-method-capi_1c242300853ff8e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L6805)

  **Форма вызова [`glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L6805):**

  ```lm2
  image.gpu\sdl\glPolygonOffsetClamp(input_factor input_units input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:3174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3174) · [LMX adapter: image.lm2:6796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6796) · [glPolygonOffsetClamp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_355ddcf3ed431f69).

  <a id="reading-method-capi_355ddcf3ed431f69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L6814)

  **Форма вызова [`glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L6814):**

  ```lm2
  image.gpu\sdl\glPolygonOffsetClampEXT(input_factor input_units input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:8291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8291) · [LMX adapter: image.lm2:6796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6796) · [glPolygonOffsetClamp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aca5835d4cb9f5a).

  <a id="reading-method-capi_0aca5835d4cb9f5a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L6778)

  **Форма вызова [`glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L6778):**

  ```lm2
  image.gpu\sdl\glPolygonOffsetEXT(input_factor input_bias)
  ```

  Источник: [SDL_opengl_glext.h:8282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8282) · [LMX adapter: image.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6772) · [gl.xml:20502](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8b3b1775d9c376a).

  <a id="reading-method-capi_d8b3b1775d9c376a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L6422)

  **Форма вызова [`glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L6422):**

  ```lm2
  image.gpu\sdl\glPolygonOffsetxOES(input_factor input_units)
  ```

  Источник: [SDL_opengl_glext.h:5552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5552) · [LMX adapter: image.lm2:6416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6416) · [gl.xml:20513](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20513)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c30ae2b0c567ab17).

  <a id="reading-method-capi_c30ae2b0c567ab17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L48024)

  **Форма вызова [`glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L48024):**

  ```lm2
  image.gpu\sdl\glPolygonStipple(input_mask)
  ```

  Источник: [SDL_opengl.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-817) · [LMX adapter: image.lm2:48018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48018) · [glPolygonStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPolygonStipple.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28b71425305a957b).

  <a id="reading-method-capi_28b71425305a957b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L12159)

  **Форма вызова [`glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L12159):**

  ```lm2
  image.gpu\sdl\glSampleCoverage(input_value input_invert)
  ```

  Источник: [SDL_opengl.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2800) · [LMX adapter: image.lm2:12150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12150) · [glSampleCoverage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleCoverage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcc4db00ed961e96).

  <a id="reading-method-capi_dcc4db00ed961e96"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L26073)

  **Форма вызова [`glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L26073):**

  ```lm2
  image.gpu\sdl\glSampleCoverageARB(input_value input_invert)
  ```

  Источник: [SDL_opengl_glext.h:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4009) · [LMX adapter: image.lm2:26064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26064) · [glSampleCoverage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleCoverage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25811555d38f8724).

  <a id="reading-method-capi_25811555d38f8724"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L40399)

  **Форма вызова [`glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L40399):**

  ```lm2
  image.gpu\sdl\glSampleMapATI(input_dst input_interp input_swizzle)
  ```

  Источник: [SDL_opengl_glext.h:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6510) · [LMX adapter: image.lm2:40391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40391) · [gl.xml:22879](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bc63a322c57f019).

  <a id="reading-method-capi_8bc63a322c57f019"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L12140)

  **Форма вызова [`glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L12140):**

  ```lm2
  image.gpu\sdl\glSampleMaskEXT(input_value input_invert)
  ```

  Источник: [SDL_opengl_glext.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8160) · [LMX adapter: image.lm2:12133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12133) · [gl.xml:22885](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddc05b5578d9fbf3).

  <a id="reading-method-capi_ddc05b5578d9fbf3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L29943)

  **Форма вызова [`glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L29943):**

  ```lm2
  image.gpu\sdl\glSampleMaskIndexedNV(input_index input_mask)
  ```

  Источник: [SDL_opengl_glext.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10254) · [LMX adapter: image.lm2:29936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29936) · [gl.xml:22890](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_588c6119b85d91f7).

  <a id="reading-method-capi_588c6119b85d91f7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L12146)

  **Форма вызова [`glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L12146):**

  ```lm2
  image.gpu\sdl\glSampleMaskSGIS(input_value input_invert)
  ```

  Источник: [SDL_opengl_glext.h:12419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12419) · [LMX adapter: image.lm2:12133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12133) · [gl.xml:22895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_028d1a2fc672ed4e).

  <a id="reading-method-capi_028d1a2fc672ed4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L29954)

  **Форма вызова [`glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L29954):**

  ```lm2
  image.gpu\sdl\glSampleMaski(input_maskNumber input_mask)
  ```

  Источник: [SDL_opengl_glext.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1787) · [LMX adapter: image.lm2:29947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29947) · [glSampleMaski.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleMaski.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c318bd28f95fcb69).

  <a id="reading-method-capi_c318bd28f95fcb69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L5923)

  **Форма вызова [`glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L5923):**

  ```lm2
  image.gpu\sdl\glSamplePatternEXT(input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:8161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8161) · [LMX adapter: image.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5918) · [gl.xml:22907](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f65f89aec08f9c2).

  <a id="reading-method-capi_6f65f89aec08f9c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L5928)

  **Форма вызова [`glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L5928):**

  ```lm2
  image.gpu\sdl\glSamplePatternSGIS(input_pattern)
  ```

  Источник: [SDL_opengl_glext.h:12420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12420) · [LMX adapter: image.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5918) · [gl.xml:22911](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22911)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f5e48070d8134f7).

  <a id="reading-method-capi_5f5e48070d8134f7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L17721)

  **Форма вызова [`glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L17721):**

  ```lm2
  image.gpu\sdl\glConservativeRasterParameterfNV(input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10099) · [LMX adapter: image.lm2:17714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17714) · [gl.xml:9780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_821719bfe9eafbc3).

  <a id="reading-method-capi_821719bfe9eafbc3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18114)

  **Форма вызова [`glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18114):**

  ```lm2
  image.gpu\sdl\glConservativeRasterParameteriNV(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:10115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10115) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_762411638fcde026).

  <a id="reading-method-capi_762411638fcde026"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L28142)

  **Форма вызова [`glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L28142):**

  ```lm2
  image.gpu\sdl\glLineStipple(input_factor input_pattern)
  ```

  Источник: [SDL_opengl.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-811) · [LMX adapter: image.lm2:28132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28132) · [glLineStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLineStipple.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02a3183d82095834).

  <a id="reading-method-capi_02a3183d82095834"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L7314)

  **Форма вызова [`glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L7314):**

  ```lm2
  image.gpu\sdl\glLineWidth(input_width)
  ```

  <a id="worked-capi_d2ad1de2e9bf2907"></a>
  **Пример на LMX · `glLineWidth`**

  Посчитаем вызовы `glLineWidth` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glLineWidth(width)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-809) · [LMX adapter: image.lm2:7309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7309) · [glLineWidth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLineWidth.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2ad1de2e9bf2907).

  <a id="reading-method-capi_d2ad1de2e9bf2907"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L6614)

  **Форма вызова [`glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L6614):**

  ```lm2
  image.gpu\sdl\glLineWidthxOES(input_width)
  ```

  Источник: [SDL_opengl_glext.h:5542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5542) · [LMX adapter: image.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6609) · [gl.xml:17284](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9c178f1f2f3e9d3).

  <a id="reading-method-capi_d9c178f1f2f3e9d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L17637)

  **Форма вызова [`glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L17637):**

  ```lm2
  image.gpu\sdl\glPointParameterf(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-716) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28be38e17ee62bd2).

  <a id="reading-method-capi_28be38e17ee62bd2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L17644)

  **Форма вызова [`glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L17644):**

  ```lm2
  image.gpu\sdl\glPointParameterfARB(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4194) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3092a427d3fed988).

  <a id="reading-method-capi_3092a427d3fed988"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L17651)

  **Форма вызова [`glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L17651):**

  ```lm2
  image.gpu\sdl\glPointParameterfEXT(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:8270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8270) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a1afd1f12e5c0d3).

  <a id="reading-method-capi_4a1afd1f12e5c0d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17658)

  **Форма вызова [`glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17658):**

  ```lm2
  image.gpu\sdl\glPointParameterfSGIS(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12467) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_222c257dd11bc433).

  <a id="reading-method-capi_222c257dd11bc433"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L25271)

  **Форма вызова [`glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L25271):**

  ```lm2
  image.gpu\sdl\glPointParameterfv(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-717) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25244) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83c5f3ae444c1c59).

  <a id="reading-method-capi_83c5f3ae444c1c59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L25279)

  **Форма вызова [`glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L25279):**

  ```lm2
  image.gpu\sdl\glPointParameterfvARB(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4195) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25244) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d8ea99a13dbb5e).

  <a id="reading-method-capi_23d8ea99a13dbb5e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L25287)

  **Форма вызова [`glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L25287):**

  ```lm2
  image.gpu\sdl\glPointParameterfvEXT(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8271) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25244) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1525ddc24fab2a0f).

  <a id="reading-method-capi_1525ddc24fab2a0f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25295)

  **Форма вызова [`glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25295):**

  ```lm2
  image.gpu\sdl\glPointParameterfvSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12468) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25244) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f6d7f4fa01311fe).

  <a id="reading-method-capi_8f6d7f4fa01311fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L18145)

  **Форма вызова [`glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L18145):**

  ```lm2
  image.gpu\sdl\glPointParameteri(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-718) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_609b7085c40c4a57).

  <a id="reading-method-capi_609b7085c40c4a57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18152)

  **Форма вызова [`glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18152):**

  ```lm2
  image.gpu\sdl\glPointParameteriNV(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:11142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11142) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a6841e959a331ac).

  <a id="reading-method-capi_1a6841e959a331ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L25519)

  **Форма вызова [`glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L25519):**

  ```lm2
  image.gpu\sdl\glPointParameteriv(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-719) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25492) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_706d522c31030c3a).

  <a id="reading-method-capi_706d522c31030c3a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L25527)

  **Форма вызова [`glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L25527):**

  ```lm2
  image.gpu\sdl\glPointParameterivNV(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11143) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25492) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e89e17a84d682c74).

  <a id="reading-method-capi_e89e17a84d682c74"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L25118)

  **Форма вызова [`glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L25118):**

  ```lm2
  image.gpu\sdl\glPointParameterxvOES(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5550) · [LMX adapter: image.lm2:25111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e93358131e35748).

  <a id="reading-method-capi_6e93358131e35748"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L30091)

  **Форма вызова [`glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L30091):**

  ```lm2
  image.gpu\sdl\glRasterSamplesEXT(input_samples input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:8321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8321) · [LMX adapter: image.lm2:30084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30084) · [gl.xml:22336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_338cc919d69ac2a7).

  <a id="reading-method-capi_338cc919d69ac2a7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glAccum`](../../docs/core_catalog/bindings/image.lm2#L17601)

  **Форма вызова [`glAccum`](../../docs/core_catalog/bindings/image.lm2#L17601):**

  ```lm2
  image.gpu\sdl\glAccum(input_op input_value)
  ```

  Источник: [SDL_opengl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-898) · [LMX adapter: image.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17592) · [glAccum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAccum.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aa43c860d64dc2f).

  <a id="reading-method-capi_0aa43c860d64dc2f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L17463)

  **Форма вызова [`glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L17463):**

  ```lm2
  image.gpu\sdl\glAccumxOES(input_op input_value)
  ```

  Источник: [SDL_opengl_glext.h:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5560) · [LMX adapter: image.lm2:17456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17456) · [gl.xml:7217](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47f028d34c5cea76).

  <a id="reading-method-capi_47f028d34c5cea76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClampColor`](../../docs/core_catalog/bindings/image.lm2#L6132)

  **Форма вызова [`glClampColor`](../../docs/core_catalog/bindings/image.lm2#L6132):**

  ```lm2
  image.gpu\sdl\glClampColor(input_target input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1514) · [LMX adapter: image.lm2:6126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6126) · [glClampColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClampColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1dc2d4e775c6f6b).

  <a id="reading-method-capi_b1dc2d4e775c6f6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L6138)

  **Форма вызова [`glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L6138):**

  ```lm2
  image.gpu\sdl\glClampColorARB(input_target input_clamp)
  ```

  Источник: [SDL_opengl_glext.h:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3290) · [LMX adapter: image.lm2:6126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6126) · [glClampColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClampColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab47468aaf4eeb82).

  <a id="reading-method-capi_ab47468aaf4eeb82"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L7013)

  buffer накопления

  **Форма вызова [`glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L7013):**

  ```lm2
  image.gpu\sdl\glClearAccum(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-892) · [LMX adapter: image.lm2:7000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7000) · [SDL_opengl.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-896) · [LMX adapter: image.lm2:7000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f246fdf7faae376).

  <a id="reading-method-capi_1f246fdf7faae376"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L6495)

  **Форма вызова [`glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L6495):**

  ```lm2
  image.gpu\sdl\glClearAccumxOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5563) · [LMX adapter: image.lm2:6471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6471) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b00fa4435fbea0fc).

  <a id="reading-method-capi_b00fa4435fbea0fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearColor`](../../docs/core_catalog/bindings/image.lm2#L5072)

  **Форма вызова [`glClearColor`](../../docs/core_catalog/bindings/image.lm2#L5072):**

  ```lm2
  image.gpu\sdl\glClearColor(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-789) · [LMX adapter: image.lm2:5052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5052) · [glClearColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d03808138e7a5b5d).

  <a id="reading-method-capi_d03808138e7a5b5d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L7868)

  **Форма вызова [`glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L7868):**

  ```lm2
  image.gpu\sdl\glClearColorIiEXT(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:8827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8827) · [LMX adapter: image.lm2:7860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7860) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_148f01c2b50a8bb4).

  <a id="reading-method-capi_148f01c2b50a8bb4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L9512)

  **Форма вызова [`glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L9512):**

  ```lm2
  image.gpu\sdl\glClearColorIuiEXT(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:8828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8828) · [LMX adapter: image.lm2:9504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9504) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c329ae29f6887114).

  <a id="reading-method-capi_c329ae29f6887114"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L6507)

  **Форма вызова [`glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L6507):**

  ```lm2
  image.gpu\sdl\glClearColorxOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5526) · [LMX adapter: image.lm2:6471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6471) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dccb8a2736fd048b).

  <a id="reading-method-capi_dccb8a2736fd048b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3b`](../../docs/core_catalog/bindings/image.lm2#L4909)

  **Форма вызова [`glColor3b`](../../docs/core_catalog/bindings/image.lm2#L4909):**

  ```lm2
  image.gpu\sdl\glColor3b(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1029) · [LMX adapter: image.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4902) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_337ddf9629e8513b).

  <a id="reading-method-capi_337ddf9629e8513b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L46856)

  **Форма вызова [`glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L46856):**

  ```lm2
  image.gpu\sdl\glColor3bv(input_v)
  ```

  <a id="worked-capi_92ed648f877a3f9b"></a>
  **Пример на LMX · `glColor3bv`**

  Посчитаем вызовы `glColor3bv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glColor3bv(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1056) · [LMX adapter: image.lm2:46850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46850) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ed648f877a3f9b).

  <a id="reading-method-capi_92ed648f877a3f9b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3d`](../../docs/core_catalog/bindings/image.lm2#L5222)

  **Форма вызова [`glColor3d`](../../docs/core_catalog/bindings/image.lm2#L5222):**

  ```lm2
  image.gpu\sdl\glColor3d(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1030) · [LMX adapter: image.lm2:5215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5215) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b694add004abe01).

  <a id="reading-method-capi_4b694add004abe01"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L47045)

  **Форма вызова [`glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L47045):**

  ```lm2
  image.gpu\sdl\glColor3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1057) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1f52ae079eecb0e).

  <a id="reading-method-capi_f1f52ae079eecb0e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3f`](../../docs/core_catalog/bindings/image.lm2#L7051)

  **Форма вызова [`glColor3f`](../../docs/core_catalog/bindings/image.lm2#L7051):**

  ```lm2
  image.gpu\sdl\glColor3f(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1031) · [LMX adapter: image.lm2:7044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7044) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_917766fea51aec52).

  <a id="reading-method-capi_917766fea51aec52"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L47498)

  **Форма вызова [`glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L47498):**

  ```lm2
  image.gpu\sdl\glColor3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1058) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3a1321d935cc1bf).

  <a id="reading-method-capi_a3a1321d935cc1bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L7517)

  **Форма вызова [`glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L7517):**

  ```lm2
  image.gpu\sdl\glColor3hNV(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10593) · [LMX adapter: image.lm2:7510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7510) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d70aa675057ae63d).

  <a id="reading-method-capi_d70aa675057ae63d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47598)

  **Форма вызова [`glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47598):**

  ```lm2
  image.gpu\sdl\glColor3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10594) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b06edec0f9fbe93d).

  <a id="reading-method-capi_b06edec0f9fbe93d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3i`](../../docs/core_catalog/bindings/image.lm2#L7910)

  **Форма вызова [`glColor3i`](../../docs/core_catalog/bindings/image.lm2#L7910):**

  ```lm2
  image.gpu\sdl\glColor3i(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1032) · [LMX adapter: image.lm2:7903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7903) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bdc10921ef7575c).

  <a id="reading-method-capi_7bdc10921ef7575c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L47753)

  **Форма вызова [`glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L47753):**

  ```lm2
  image.gpu\sdl\glColor3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1059) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_089f82d08f6b0fa9).

  <a id="reading-method-capi_089f82d08f6b0fa9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3s`](../../docs/core_catalog/bindings/image.lm2#L8215)

  **Форма вызова [`glColor3s`](../../docs/core_catalog/bindings/image.lm2#L8215):**

  ```lm2
  image.gpu\sdl\glColor3s(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1033) · [LMX adapter: image.lm2:8208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8208) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d6955b9bef1d83b).

  <a id="reading-method-capi_1d6955b9bef1d83b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L47921)

  **Форма вызова [`glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L47921):**

  ```lm2
  image.gpu\sdl\glColor3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1060) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d9e841602777f42).

  <a id="reading-method-capi_5d9e841602777f42"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8554)

  **Форма вызова [`glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8554):**

  ```lm2
  image.gpu\sdl\glColor3ub(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1034) · [LMX adapter: image.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8547) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19a68644d8b6fdc2).

  <a id="reading-method-capi_19a68644d8b6fdc2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L48048)

  **Форма вызова [`glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L48048):**

  ```lm2
  image.gpu\sdl\glColor3ubv(input_v)
  ```

  Источник: [SDL_opengl.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1061) · [LMX adapter: image.lm2:48042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48042) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a50d895c86c13633).

  <a id="reading-method-capi_a50d895c86c13633"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9554)

  **Форма вызова [`glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9554):**

  ```lm2
  image.gpu\sdl\glColor3ui(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1035) · [LMX adapter: image.lm2:9547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9547) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7500938d6f7fe841).

  <a id="reading-method-capi_7500938d6f7fe841"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L48088)

  **Форма вызова [`glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L48088):**

  ```lm2
  image.gpu\sdl\glColor3uiv(input_v)
  ```

  Источник: [SDL_opengl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1062) · [LMX adapter: image.lm2:48082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48082) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b12c95cc87617f0).

  <a id="reading-method-capi_2b12c95cc87617f0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3us`](../../docs/core_catalog/bindings/image.lm2#L9968)

  **Форма вызова [`glColor3us`](../../docs/core_catalog/bindings/image.lm2#L9968):**

  ```lm2
  image.gpu\sdl\glColor3us(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1036) · [LMX adapter: image.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9961) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_218ed8b0d7b8d4d8).

  <a id="reading-method-capi_218ed8b0d7b8d4d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L48128)

  **Форма вызова [`glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L48128):**

  ```lm2
  image.gpu\sdl\glColor3usv(input_v)
  ```

  Источник: [SDL_opengl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1063) · [LMX adapter: image.lm2:48122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48122) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e610db77a7df2c0f).

  <a id="reading-method-capi_e610db77a7df2c0f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L6526)

  **Форма вызова [`glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L6526):**

  ```lm2
  image.gpu\sdl\glColor3xOES(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5564) · [LMX adapter: image.lm2:6519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6519) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1b1f26294b7ba95).

  <a id="reading-method-capi_c1b1f26294b7ba95"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47136)

  **Форма вызова [`glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47136):**

  ```lm2
  image.gpu\sdl\glColor3xvOES(input_components)
  ```

  Источник: [SDL_opengl_glext.h:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5565) · [LMX adapter: image.lm2:47131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47131) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b2499e1ba9621a9).

  <a id="reading-method-capi_0b2499e1ba9621a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4b`](../../docs/core_catalog/bindings/image.lm2#L4880)

  **Форма вызова [`glColor4b`](../../docs/core_catalog/bindings/image.lm2#L4880):**

  ```lm2
  image.gpu\sdl\glColor4b(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1038) · [LMX adapter: image.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4871) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0526b41494c20d63).

  <a id="reading-method-capi_0526b41494c20d63"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L46862)

  **Форма вызова [`glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L46862):**

  ```lm2
  image.gpu\sdl\glColor4bv(input_v)
  ```

  Источник: [SDL_opengl.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1065) · [LMX adapter: image.lm2:46850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46850) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aafba2a4eeffa18).

  <a id="reading-method-capi_0aafba2a4eeffa18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4d`](../../docs/core_catalog/bindings/image.lm2#L5193)

  **Форма вызова [`glColor4d`](../../docs/core_catalog/bindings/image.lm2#L5193):**

  ```lm2
  image.gpu\sdl\glColor4d(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1040) · [LMX adapter: image.lm2:5184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5184) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_963e7692fd4085d7).

  <a id="reading-method-capi_963e7692fd4085d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L47051)

  **Форма вызова [`glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L47051):**

  ```lm2
  image.gpu\sdl\glColor4dv(input_v)
  ```

  Источник: [SDL_opengl.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1066) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c7d6417709d49a8).

  <a id="reading-method-capi_6c7d6417709d49a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4f`](../../docs/core_catalog/bindings/image.lm2#L7022)

  **Форма вызова [`glColor4f`](../../docs/core_catalog/bindings/image.lm2#L7022):**

  ```lm2
  image.gpu\sdl\glColor4f(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1042) · [LMX adapter: image.lm2:7000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7000) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc0ae1adc903864).

  <a id="reading-method-capi_5cc0ae1adc903864"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L47504)

  **Форма вызова [`glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L47504):**

  ```lm2
  image.gpu\sdl\glColor4fv(input_v)
  ```

  Источник: [SDL_opengl.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1067) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3b0854479c61e57).

  <a id="reading-method-capi_e3b0854479c61e57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L7506)

  **Форма вызова [`glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L7506):**

  ```lm2
  image.gpu\sdl\glColor4hNV(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:10595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10595) · [LMX adapter: image.lm2:7498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7498) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51343c3f9f726ee1).

  <a id="reading-method-capi_51343c3f9f726ee1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47603)

  **Форма вызова [`glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47603):**

  ```lm2
  image.gpu\sdl\glColor4hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10596) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c20c0f9cadd95a5).

  <a id="reading-method-capi_9c20c0f9cadd95a5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4i`](../../docs/core_catalog/bindings/image.lm2#L7881)

  **Форма вызова [`glColor4i`](../../docs/core_catalog/bindings/image.lm2#L7881):**

  ```lm2
  image.gpu\sdl\glColor4i(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1044) · [LMX adapter: image.lm2:7872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7872) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ee2e61191583d09).

  <a id="reading-method-capi_9ee2e61191583d09"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L47759)

  **Форма вызова [`glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L47759):**

  ```lm2
  image.gpu\sdl\glColor4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1068) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b740c7ca8e18acc).

  <a id="reading-method-capi_1b740c7ca8e18acc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4s`](../../docs/core_catalog/bindings/image.lm2#L8186)

  **Форма вызова [`glColor4s`](../../docs/core_catalog/bindings/image.lm2#L8186):**

  ```lm2
  image.gpu\sdl\glColor4s(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1046) · [LMX adapter: image.lm2:8177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8177) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c9932cb0919508a).

  <a id="reading-method-capi_4c9932cb0919508a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L47927)

  **Форма вызова [`glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L47927):**

  ```lm2
  image.gpu\sdl\glColor4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1069) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65f91ef09c70b55b).

  <a id="reading-method-capi_65f91ef09c70b55b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L8525)

  **Форма вызова [`glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L8525):**

  ```lm2
  image.gpu\sdl\glColor4ub(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1048) · [LMX adapter: image.lm2:8516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8516) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d42371f4485d735).

  <a id="reading-method-capi_8d42371f4485d735"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L48054)

  **Форма вызова [`glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L48054):**

  ```lm2
  image.gpu\sdl\glColor4ubv(input_v)
  ```

  Источник: [SDL_opengl.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1070) · [LMX adapter: image.lm2:48042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48042) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_159d986dd11da50d).

  <a id="reading-method-capi_159d986dd11da50d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L9525)

  **Форма вызова [`glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L9525):**

  ```lm2
  image.gpu\sdl\glColor4ui(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1050) · [LMX adapter: image.lm2:9516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9516) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7793030a1a25b2e).

  <a id="reading-method-capi_a7793030a1a25b2e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L48094)

  **Форма вызова [`glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L48094):**

  ```lm2
  image.gpu\sdl\glColor4uiv(input_v)
  ```

  Источник: [SDL_opengl.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1071) · [LMX adapter: image.lm2:48082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48082) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ff4505377c4c707).

  <a id="reading-method-capi_2ff4505377c4c707"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4us`](../../docs/core_catalog/bindings/image.lm2#L9939)

  **Форма вызова [`glColor4us`](../../docs/core_catalog/bindings/image.lm2#L9939):**

  ```lm2
  image.gpu\sdl\glColor4us(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1052) · [LMX adapter: image.lm2:9930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9930) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_052126233ddec51e).

  <a id="reading-method-capi_052126233ddec51e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L48134)

  **Форма вызова [`glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L48134):**

  ```lm2
  image.gpu\sdl\glColor4usv(input_v)
  ```

  Источник: [SDL_opengl.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1072) · [LMX adapter: image.lm2:48122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48122) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6e49f8a6a7f89a1).

  <a id="reading-method-capi_e6e49f8a6a7f89a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L6515)

  **Форма вызова [`glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L6515):**

  ```lm2
  image.gpu\sdl\glColor4xOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5529) · [LMX adapter: image.lm2:6471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6471) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a347f8338c5fb479).

  <a id="reading-method-capi_a347f8338c5fb479"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47141)

  **Форма вызова [`glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47141):**

  ```lm2
  image.gpu\sdl\glColor4xvOES(input_components)
  ```

  Источник: [SDL_opengl_glext.h:5566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5566) · [LMX adapter: image.lm2:47131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47131) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b05076d5388ab5ed).

  <a id="reading-method-capi_b05076d5388ab5ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26420)

  **Форма вызова [`glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26420):**

  ```lm2
  image.gpu\sdl\glColorFormatNV(input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11920) · [LMX adapter: image.lm2:26411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26411) · [gl.xml:9100](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69c160029f0da13c).

  <a id="reading-method-capi_69c160029f0da13c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorMask`](../../docs/core_catalog/bindings/image.lm2#L4823)

  **Форма вызова [`glColorMask`](../../docs/core_catalog/bindings/image.lm2#L4823):**

  ```lm2
  image.gpu\sdl\glColorMask(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-795) · [LMX adapter: image.lm2:4811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4811) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d48b7d750e180bb2).

  <a id="reading-method-capi_d48b7d750e180bb2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L30110)

  **Форма вызова [`glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L30110):**

  ```lm2
  image.gpu\sdl\glColorMaskIndexedEXT(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengl_glext.h:7617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7617) · [LMX adapter: image.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30096) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e85777bab0b4856).

  <a id="reading-method-capi_3e85777bab0b4856"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L30123)

  **Форма вызова [`glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L30123):**

  ```lm2
  image.gpu\sdl\glColorMaski(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengl_glext.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1502) · [LMX adapter: image.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30096) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd69ac61eef30b65).

  <a id="reading-method-capi_fd69ac61eef30b65"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L30141)

  **Форма вызова [`glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L30141):**

  ```lm2
  image.gpu\sdl\glColorMaskiEXT(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1370) · [LMX adapter: image.lm2:30127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30127) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15e8566269f9641f).

  <a id="reading-method-capi_15e8566269f9641f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L30154)

  **Форма вызова [`glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L30154):**

  ```lm2
  image.gpu\sdl\glColorMaskiOES(input_index input_r input_g input_b input_a)
  ```

  Источник: [SDL_opengles2_gl2ext.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-324) · [LMX adapter: image.lm2:30127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30127) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5846896d1c9d49a).

  <a id="reading-method-capi_e5846896d1c9d49a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L22551)

  **Форма вызова [`glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L22551):**

  ```lm2
  image.gpu\sdl\glColorP3ui(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1920) · [LMX adapter: image.lm2:22544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22544) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec2138c19e8ccdca).

  <a id="reading-method-capi_ec2138c19e8ccdca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25923)

  **Форма вызова [`glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25923):**

  ```lm2
  image.gpu\sdl\glColorP3uiv(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1921) · [LMX adapter: image.lm2:25916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25916) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2f4493f5606b72).

  <a id="reading-method-capi_1b2f4493f5606b72"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L22557)

  **Форма вызова [`glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L22557):**

  ```lm2
  image.gpu\sdl\glColorP4ui(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1922) · [LMX adapter: image.lm2:22544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22544) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_447ddc4842a4f76a).

  <a id="reading-method-capi_447ddc4842a4f76a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25929)

  **Форма вызова [`glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25929):**

  ```lm2
  image.gpu\sdl\glColorP4uiv(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1923) · [LMX adapter: image.lm2:25916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25916) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a7020cae7a960d4).

  <a id="reading-method-capi_5a7020cae7a960d4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L21563)

  **Форма вызова [`glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L21563):**

  ```lm2
  image.gpu\sdl\glColorSubTable(input_target input_start input_count input_format input_type input_data)
  ```

  Источник: [SDL_opengl.h:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2378) · [LMX adapter: image.lm2:21542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21542) · [glColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35485bdcbcd3297b).

  <a id="reading-method-capi_35485bdcbcd3297b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L21537)

  **Форма вызова [`glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L21537):**

  ```lm2
  image.gpu\sdl\glColorSubTableEXT(input_target input_start input_count input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6894) · [LMX adapter: image.lm2:21516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21516) · [glColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_916f41e1630c8354).

  <a id="reading-method-capi_916f41e1630c8354"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTable`](../../docs/core_catalog/bindings/image.lm2#L15016)

  GL_ARB_imaging

  **Форма вызова [`glColorTable`](../../docs/core_catalog/bindings/image.lm2#L15016):**

  ```lm2
  image.gpu\sdl\glColorTable(input_target input_internalformat input_width input_format input_type input_table)
  ```

  Источник: [SDL_opengl.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2291) · [LMX adapter: image.lm2:14988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14988) · [SDL_opengl.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2374) · [LMX adapter: image.lm2:14988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14988)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b9482d31bab161b).

  <a id="reading-method-capi_3b9482d31bab161b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14892)

  **Форма вызова [`glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14892):**

  ```lm2
  image.gpu\sdl\glColorTableEXT(input_target input_internalFormat input_width input_format input_type input_table)
  ```

  Источник: [SDL_opengl_glext.h:8215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8215) · [LMX adapter: image.lm2:14865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14865) · [glColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e7e835c181de833).

  <a id="reading-method-capi_4e7e835c181de833"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17051)

  **Форма вызова [`glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17051):**

  ```lm2
  image.gpu\sdl\glColorTableParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2386) · [LMX adapter: image.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17041) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6b9452d44bb4399).

  <a id="reading-method-capi_d6b9452d44bb4399"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17003)

  **Форма вызова [`glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17003):**

  ```lm2
  image.gpu\sdl\glColorTableParameterfvSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13006) · [LMX adapter: image.lm2:16993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16993) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_255e9f2f61191a81).

  <a id="reading-method-capi_255e9f2f61191a81"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17252)

  **Форма вызова [`glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17252):**

  ```lm2
  image.gpu\sdl\glColorTableParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2383) · [LMX adapter: image.lm2:17242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17242) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4ffa1d07ebdb257).

  <a id="reading-method-capi_c4ffa1d07ebdb257"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L17174)

  **Форма вызова [`glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L17174):**

  ```lm2
  image.gpu\sdl\glColorTableParameterivSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13007) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17164) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf55600f7bb681ad).

  <a id="reading-method-capi_bf55600f7bb681ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14953)

  **Форма вызова [`glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14953):**

  ```lm2
  image.gpu\sdl\glColorTableSGI(input_target input_internalformat input_width input_format input_type input_table)
  ```

  Источник: [SDL_opengl_glext.h:13005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13005) · [LMX adapter: image.lm2:14926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14926) · [glColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8b34b4cdfac6caa).

  <a id="reading-method-capi_d8b34b4cdfac6caa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L21511)

  **Форма вызова [`glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L21511):**

  ```lm2
  image.gpu\sdl\glCopyColorSubTable(input_target input_start input_x input_y input_width)
  ```

  Источник: [SDL_opengl.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2389) · [LMX adapter: image.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21498) · [glCopyColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb61109d9bc3d45a).

  <a id="reading-method-capi_bb61109d9bc3d45a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L21494)

  **Форма вызова [`glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L21494):**

  ```lm2
  image.gpu\sdl\glCopyColorSubTableEXT(input_target input_start input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:6895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6895) · [LMX adapter: image.lm2:21481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21481) · [glCopyColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorSubTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f86a85faf001d4f).

  <a id="reading-method-capi_3f86a85faf001d4f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L14559)

  **Форма вызова [`glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L14559):**

  ```lm2
  image.gpu\sdl\glCopyColorTable(input_target input_internalformat input_x input_y input_width)
  ```

  Источник: [SDL_opengl.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2392) · [LMX adapter: image.lm2:14539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14539) · [glCopyColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b23fb8f43c5d51b5).

  <a id="reading-method-capi_b23fb8f43c5d51b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14520)

  **Форма вызова [`glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14520):**

  ```lm2
  image.gpu\sdl\glCopyColorTableSGI(input_target input_internalformat input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:13008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13008) · [LMX adapter: image.lm2:14500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14500) · [glCopyColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55a2331d5418ab6e).

  <a id="reading-method-capi_55a2331d5418ab6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L13598)

  **Форма вызова [`glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L13598):**

  ```lm2
  image.gpu\sdl\glGetColorTable(input_target input_format input_type input_table)
  ```

  Источник: [SDL_opengl.h:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2395) · [LMX adapter: image.lm2:13583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13583) · [glGetColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_739db359eaee3d98).

  <a id="reading-method-capi_739db359eaee3d98"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L13378)

  **Форма вызова [`glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L13378):**

  ```lm2
  image.gpu\sdl\glGetColorTableEXT(input_target input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8216) · [LMX adapter: image.lm2:13363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13363) · [glGetColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d5c34a51eaa0735).

  <a id="reading-method-capi_2d5c34a51eaa0735"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16207)

  **Форма вызова [`glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16207):**

  ```lm2
  image.gpu\sdl\glGetColorTableParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2398) · [LMX adapter: image.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16194) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_290b4b8307f9235f).

  <a id="reading-method-capi_290b4b8307f9235f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16141)

  **Форма вызова [`glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16141):**

  ```lm2
  image.gpu\sdl\glGetColorTableParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8218) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16128) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33cbebb5d45c3346).

  <a id="reading-method-capi_33cbebb5d45c3346"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L16148)

  **Форма вызова [`glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L16148):**

  ```lm2
  image.gpu\sdl\glGetColorTableParameterfvSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13010) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f76a759c430657e9).

  <a id="reading-method-capi_f76a759c430657e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16589)

  **Форма вызова [`glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16589):**

  ```lm2
  image.gpu\sdl\glGetColorTableParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2401) · [LMX adapter: image.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16576) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_856f940f090c5b03).

  <a id="reading-method-capi_856f940f090c5b03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16429)

  **Форма вызова [`glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16429):**

  ```lm2
  image.gpu\sdl\glGetColorTableParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8217) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e86619355ad1366a).

  <a id="reading-method-capi_e86619355ad1366a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L16436)

  **Форма вызова [`glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L16436):**

  ```lm2
  image.gpu\sdl\glGetColorTableParameterivSGI(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:13011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13011) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb9659d7fb6e163b).

  <a id="reading-method-capi_cb9659d7fb6e163b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L13404)

  **Форма вызова [`glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L13404):**

  ```lm2
  image.gpu\sdl\glGetColorTableSGI(input_target input_format input_type input_table)
  ```

  Источник: [SDL_opengl_glext.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13009) · [LMX adapter: image.lm2:13395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13395) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a89feba70cf0baa7).

  <a id="reading-method-capi_a89feba70cf0baa7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L13028)

  **Форма вызова [`glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L13028):**

  ```lm2
  image.gpu\sdl\glGetnColorTable(input_target input_format input_type input_bufSize input_table)
  ```

  Источник: [SDL_opengl_glext.h:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3133) · [LMX adapter: image.lm2:13017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13017) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4edcf2d5802d79).

  <a id="reading-method-capi_bb4edcf2d5802d79"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L13037)

  **Форма вызова [`glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L13037):**

  ```lm2
  image.gpu\sdl\glGetnColorTableARB(input_target input_format input_type input_bufSize input_table)
  ```

  Источник: [SDL_opengl_glext.h:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4274) · [LMX adapter: image.lm2:13017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13017) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30cc372977d03073).

  <a id="reading-method-capi_30cc372977d03073"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L4891)

  **Форма вызова [`glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L4891):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3b(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-725) · [LMX adapter: image.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4884) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f4e2e3bb282099e).

  <a id="reading-method-capi_5f4e2e3bb282099e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4898)

  **Форма вызова [`glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L4898):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3bEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8357) · [LMX adapter: image.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4884) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a81c3b78907925e).

  <a id="reading-method-capi_0a81c3b78907925e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L46836)

  **Форма вызова [`glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L46836):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3bv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-726) · [LMX adapter: image.lm2:46826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46826) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cfca901391ee1849).

  <a id="reading-method-capi_cfca901391ee1849"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46841)

  **Форма вызова [`glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L46841):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3bvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8358) · [LMX adapter: image.lm2:46826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46826) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4482c518b271b595).

  <a id="reading-method-capi_4482c518b271b595"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L5204)

  **Форма вызова [`glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L5204):**

  ```lm2
  image.gpu\sdl\glSecondaryColor3d(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-727) · [LMX adapter: image.lm2:5197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5197) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae54b1c1e36c8900).

  <a id="reading-method-capi_ae54b1c1e36c8900"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-raster-state-enable"></a>
### Включение и проверка режимов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cap`, `target`, `array` | Выбираемый режим GPU или вид клиентского массива. |
| `index` | Индекс буфера/слота для режима с отдельным состоянием по индексам. |

- [`image.gpu\glDisable`](../../docs/core_catalog/bindings/image.lm2#L5494)

  **Форма вызова [`glDisable`](../../docs/core_catalog/bindings/image.lm2#L5494):**

  ```lm2
  image.gpu\sdl\glDisable(input_cap)
  ```

  Источник: [SDL_opengl.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-837) · [LMX adapter: image.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5489) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c11df8e33a1999b).

  <a id="reading-method-capi_8c11df8e33a1999b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L5500)

  1.1

  **Форма вызова [`glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L5500):**

  ```lm2
  image.gpu\sdl\glDisableClientState(input_cap)
  ```

  Источник: [SDL_opengl.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-844) · [LMX adapter: image.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5489) · [glEnableClientState.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEnableClientState.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f7dcff799067091).

  <a id="reading-method-capi_7f7dcff799067091"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22156)

  **Форма вызова [`glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22156):**

  ```lm2
  image.gpu\sdl\glDisableClientStateIndexedEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7430) · [LMX adapter: image.lm2:22149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22149) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8818f97b96998c9b).

  <a id="reading-method-capi_8818f97b96998c9b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L22162)

  **Форма вызова [`glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L22162):**

  ```lm2
  image.gpu\sdl\glDisableClientStateiEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7517) · [LMX adapter: image.lm2:22149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22149) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6c45f0a08ea7076).

  <a id="reading-method-capi_c6c45f0a08ea7076"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22379)

  **Форма вызова [`glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22379):**

  ```lm2
  image.gpu\sdl\glDisableIndexedEXT(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7435) · [LMX adapter: image.lm2:22372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22372) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3ff46128f153412).

  <a id="reading-method-capi_b3ff46128f153412"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisablei`](../../docs/core_catalog/bindings/image.lm2#L22385)

  **Форма вызова [`glDisablei`](../../docs/core_catalog/bindings/image.lm2#L22385):**

  ```lm2
  image.gpu\sdl\glDisablei(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1506) · [LMX adapter: image.lm2:22372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22372) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1aada61d9391d64).

  <a id="reading-method-capi_b1aada61d9391d64"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L22437)

  **Форма вызова [`glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L22437):**

  ```lm2
  image.gpu\sdl\glDisableiEXT(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1365) · [LMX adapter: image.lm2:22430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22430) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7420c61e36be5966).

  <a id="reading-method-capi_7420c61e36be5966"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L22443)

  **Форма вызова [`glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L22443):**

  ```lm2
  image.gpu\sdl\glDisableiNV(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3746) · [LMX adapter: image.lm2:22430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22430) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37df9e44dce1bcc3).

  <a id="reading-method-capi_37df9e44dce1bcc3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L22449)

  **Форма вызова [`glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L22449):**

  ```lm2
  image.gpu\sdl\glDisableiOES(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-319) · [LMX adapter: image.lm2:22430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22430) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b75ae896c9c99e46).

  <a id="reading-method-capi_b75ae896c9c99e46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnable`](../../docs/core_catalog/bindings/image.lm2#L5505)

  **Форма вызова [`glEnable`](../../docs/core_catalog/bindings/image.lm2#L5505):**

  ```lm2
  image.gpu\sdl\glEnable(input_cap)
  ```

  Источник: [SDL_opengl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-835) · [LMX adapter: image.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5489) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8df119f41fcb55a1).

  <a id="reading-method-capi_8df119f41fcb55a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L5511)

  1.1

  **Форма вызова [`glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L5511):**

  ```lm2
  image.gpu\sdl\glEnableClientState(input_cap)
  ```

  <a id="worked-capi_dfc473768f2f64ea"></a>
  **Пример на LMX · `glEnableClientState`**

  Вызовем `glEnableClientState` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glEnableClientState(cap)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-842) · [LMX adapter: image.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5489) · [glEnableClientState.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEnableClientState.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfc473768f2f64ea).

  <a id="reading-method-capi_dfc473768f2f64ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22168)

  **Форма вызова [`glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22168):**

  ```lm2
  image.gpu\sdl\glEnableClientStateIndexedEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7429) · [LMX adapter: image.lm2:22149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22149) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_befad0a2b4298ffd).

  <a id="reading-method-capi_befad0a2b4298ffd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L22174)

  **Форма вызова [`glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L22174):**

  ```lm2
  image.gpu\sdl\glEnableClientStateiEXT(input_array input_index)
  ```

  Источник: [SDL_opengl_glext.h:7516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7516) · [LMX adapter: image.lm2:22149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22149) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2ea3b12be7fbd41).

  <a id="reading-method-capi_c2ea3b12be7fbd41"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22391)

  **Форма вызова [`glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22391):**

  ```lm2
  image.gpu\sdl\glEnableIndexedEXT(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:7434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7434) · [LMX adapter: image.lm2:22372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22372) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e05aae3b765765f).

  <a id="reading-method-capi_2e05aae3b765765f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnablei`](../../docs/core_catalog/bindings/image.lm2#L22397)

  **Форма вызова [`glEnablei`](../../docs/core_catalog/bindings/image.lm2#L22397):**

  ```lm2
  image.gpu\sdl\glEnablei(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1505) · [LMX adapter: image.lm2:22372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22372) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6535bcc7c1c552c5).

  <a id="reading-method-capi_6535bcc7c1c552c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L22455)

  **Форма вызова [`glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L22455):**

  ```lm2
  image.gpu\sdl\glEnableiEXT(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1364) · [LMX adapter: image.lm2:22430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22430) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5eb54f81ce19bfaa).

  <a id="reading-method-capi_5eb54f81ce19bfaa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L22461)

  **Форма вызова [`glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L22461):**

  ```lm2
  image.gpu\sdl\glEnableiNV(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3745) · [LMX adapter: image.lm2:22430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22430) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f164902ac081713).

  <a id="reading-method-capi_9f164902ac081713"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L22467)

  **Форма вызова [`glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L22467):**

  ```lm2
  image.gpu\sdl\glEnableiOES(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-318) · [LMX adapter: image.lm2:22430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22430) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54b4e9e96e123445).

  <a id="reading-method-capi_54b4e9e96e123445"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L5485)

  **Форма вызова [`glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L5485):**

  ```lm2
  image.gpu\sdl\glIsEnabled(input_cap)
  ```

  Источник: [SDL_opengl.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-839) · [LMX adapter: image.lm2:5480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5480) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5438b9409dc0f5a6).

  <a id="reading-method-capi_5438b9409dc0f5a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22362)

  **Форма вызова [`glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L22362):**

  ```lm2
  image.gpu\sdl\glIsEnabledIndexedEXT(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:7436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7436) · [LMX adapter: image.lm2:22355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22355) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d411471754b078e3).

  <a id="reading-method-capi_d411471754b078e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L22368)

  **Форма вызова [`glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L22368):**

  ```lm2
  image.gpu\sdl\glIsEnabledi(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1507) · [LMX adapter: image.lm2:22355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22355) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58bd219cda15f690).

  <a id="reading-method-capi_58bd219cda15f690"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L22414)

  **Форма вызова [`glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L22414):**

  ```lm2
  image.gpu\sdl\glIsEnablediEXT(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1371) · [LMX adapter: image.lm2:22407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22407) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a0a8027b93bf880).

  <a id="reading-method-capi_0a0a8027b93bf880"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L22420)

  **Форма вызова [`glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L22420):**

  ```lm2
  image.gpu\sdl\glIsEnablediNV(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3747) · [LMX adapter: image.lm2:22407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22407) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe55765309b662df).

  <a id="reading-method-capi_fe55765309b662df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L22426)

  **Форма вызова [`glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L22426):**

  ```lm2
  image.gpu\sdl\glIsEnablediOES(input_target input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-325) · [LMX adapter: image.lm2:22407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22407) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d693d7b59291f913).

  <a id="reading-method-capi_d693d7b59291f913"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-raster-state-logic"></a>
### Логические операции и рекомендации

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `opcode` | Логическая операция, объединяющая исходный цвет и содержимое цели. |
| `target`, `mode` | Категория рекомендации драйверу и предпочитаемый режим качества/скорости. |

- [`image.gpu\glHint`](../../docs/core_catalog/bindings/image.lm2#L6160)

  **Форма вызова [`glHint`](../../docs/core_catalog/bindings/image.lm2#L6160):**

  ```lm2
  image.gpu\sdl\glHint(input_target input_mode)
  ```

  Источник: [SDL_opengl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-876) · [LMX adapter: image.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6152) · [glHint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glHint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d12abf6198d0b42a).

  <a id="reading-method-capi_d12abf6198d0b42a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L18290)

  **Форма вызова [`glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L18290):**

  ```lm2
  image.gpu\sdl\glHintPGI(input_target input_mode)
  ```

  Источник: [SDL_opengl_glext.h:12315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12315) · [LMX adapter: image.lm2:18283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18283) · [gl.xml:16576](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff1613ec7bb6ae69).

  <a id="reading-method-capi_ff1613ec7bb6ae69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L5874)

  **Форма вызова [`glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L5874):**

  ```lm2
  image.gpu\sdl\glLogicOp(input_opcode)
  ```

  <a id="worked-capi_89f391518e0b091d"></a>
  **Пример на LMX · `glLogicOp`**

  Посчитаем вызовы `glLogicOp` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glLogicOp(opcode)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-801) · [LMX adapter: image.lm2:5866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5866) · [glLogicOp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLogicOp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89f391518e0b091d).

  <a id="reading-method-capi_89f391518e0b091d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Значение очистки индексного цветового буфера. |

- [`image.gpu\glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L6739)

  Разное

  **Форма вызова [`glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L6739):**

  ```lm2
  image.gpu\sdl\glClearIndex(input_c)
  ```

  <a id="worked-capi_ce0b300749791127"></a>
  **Пример на LMX · `glClearIndex`**

  Вызовем `glClearIndex` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glClearIndex(c)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-782) · [LMX adapter: image.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6733) · [SDL_opengl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-787) · [LMX adapter: image.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce0b300749791127).

  <a id="reading-method-capi_ce0b300749791127"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
