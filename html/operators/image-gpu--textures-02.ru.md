# Текстуры, изображения и sampler — 2

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54036) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-textures"></a>
## Текстуры, изображения и sampler

Текстура задаёт размеры и формат изображения, sampler — правила чтения, фильтрации и обработки границ. После выделения хранилища загрузите пиксели, настройте нужные уровни детализации и подключите ресурс к использующей его стадии.

<a id="family-textures-lifetime"></a>
### Создание, размеры и хранилище

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `colorSamples`, `coverageSamples`, `fixedSampleLocations`, `fixedsamplelocations` | Размеры текстуры, слои и mip-уровни. level/lod выбирает уровень; samples задаёт число отсчётов multisampling, fixedSampleLocations — фиксированность их расположения. В SDL depth_or_layer_count означает глубину 3D или число слоёв массива. |
| `internalformat`, `internalFormat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `attrib_list`, `flags` | Описание текстуры/sampler, назначение хранения и разрешённый доступ. |
| `memory`, `offset` | Объект внешней памяти со смещением в байтах либо существующее нативное изображение/поверхность. |
| `coord`, `texCoordSet`, `genMode`, `coeffs`, `components`, `mode`, `param`, `params`, `pname` | Генерация координат или выбранное свойство текстуры: набор/компоненты, коэффициенты и значение. |

- [`image\gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L12852)

  **Форма вызова [`glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L12852):**

  ```lm2
  image\gpu\sdl\glMultiTexGendEXT(input_texunit input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7398) · [LMX adapter: image.lm2:12843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12843) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c63ab15163a24fba).

  <a id="reading-method-capi_c63ab15163a24fba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13651)

  **Форма вызова [`glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13651):**

  ```lm2
  image\gpu\sdl\glMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7399) · [LMX adapter: image.lm2:13642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13642) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7244cbc317750260).

  <a id="reading-method-capi_7244cbc317750260"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12933)

  **Форма вызова [`glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12933):**

  ```lm2
  image\gpu\sdl\glMultiTexGenfEXT(input_texunit input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7400) · [LMX adapter: image.lm2:12924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12924) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b44de040feef8824).

  <a id="reading-method-capi_b44de040feef8824"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13679)

  **Форма вызова [`glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13679):**

  ```lm2
  image\gpu\sdl\glMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7401) · [LMX adapter: image.lm2:13670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13670) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3791ea1fca9d4a0).

  <a id="reading-method-capi_c3791ea1fca9d4a0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12968)

  **Форма вызова [`glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12968):**

  ```lm2
  image\gpu\sdl\glMultiTexGeniEXT(input_texunit input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7402) · [LMX adapter: image.lm2:12959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12959) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f61983999ad280).

  <a id="reading-method-capi_95f61983999ad280"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13714)

  **Форма вызова [`glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13714):**

  ```lm2
  image\gpu\sdl\glMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7403) · [LMX adapter: image.lm2:13705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13705) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_974f320a8004b1c9).

  <a id="reading-method-capi_974f320a8004b1c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L14799)

  **Форма вызова [`glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L14799):**

  ```lm2
  image\gpu\sdl\glPathTexGenNV(input_texCoordSet input_genMode input_components input_coeffs)
  ```

  Источник: [SDL_opengl_glext.h:11104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11104) · [LMX adapter: image.lm2:14788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14788) · [gl.xml:20189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b37d5519c728229).

  <a id="reading-method-capi_8b37d5519c728229"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17631)

  **Форма вызова [`glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17631):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterfSGIS(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12439) · [LMX adapter: image.lm2:17606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2e773af9e26a3fa).

  <a id="reading-method-capi_a2e773af9e26a3fa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25264)

  **Форма вызова [`glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25264):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12440) · [LMX adapter: image.lm2:25245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25245)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45daa90bef597209).

  <a id="reading-method-capi_45daa90bef597209"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L18139)

  **Форма вызова [`glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L18139):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameteriSGIS(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12437) · [LMX adapter: image.lm2:18102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8acf0d2200a24188).

  <a id="reading-method-capi_8acf0d2200a24188"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L25512)

  **Форма вызова [`glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L25512):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12438) · [LMX adapter: image.lm2:25493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c438901a103f84e).

  <a id="reading-method-capi_6c438901a103f84e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L5764)

  **Форма вызова [`glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L5764):**

  ```lm2
  image\gpu\sdl\glPixelTexGenSGIX(input_mode)
  ```

  <a id="worked-capi_b14e160e54998478"></a>
  **Пример на LMX · `glPixelTexGenSGIX`**

  Посчитаем вызовы `glPixelTexGenSGIX` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPixelTexGenSGIX(mode)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:12799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12799) · [LMX adapter: image.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5728) · [gl.xml:20276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b14e160e54998478).

  <a id="reading-method-capi_b14e160e54998478"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L12838)

  Наложение texture

  **Форма вызова [`glTexGend`](../../docs/core_catalog/bindings/image.lm2#L12838):**

  ```lm2
  image\gpu\sdl\glTexGend(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1281) · [LMX adapter: image.lm2:12827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12827) · [SDL_opengl.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1285) · [LMX adapter: image.lm2:12827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0388f95fc06316f3).

  <a id="reading-method-capi_0388f95fc06316f3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16843)

  **Форма вызова [`glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16843):**

  ```lm2
  image\gpu\sdl\glTexGendv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1289) · [LMX adapter: image.lm2:16831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16831) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_75496b4e89e4486b).

  <a id="reading-method-capi_75496b4e89e4486b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13842)

  **Форма вызова [`glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13842):**

  ```lm2
  image\gpu\sdl\glTexGenf(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1286) · [LMX adapter: image.lm2:13832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13832) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b4fe086452c27ff).

  <a id="reading-method-capi_2b4fe086452c27ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16923)

  **Форма вызова [`glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16923):**

  ```lm2
  image\gpu\sdl\glTexGenfv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1290) · [LMX adapter: image.lm2:16911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16911) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7c3c0e9bbde3aee).

  <a id="reading-method-capi_f7c3c0e9bbde3aee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13997)

  **Форма вызова [`glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13997):**

  ```lm2
  image\gpu\sdl\glTexGeni(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1287) · [LMX adapter: image.lm2:13987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13987) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b09cdf96ae32cd1a).

  <a id="reading-method-capi_b09cdf96ae32cd1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17106)

  **Форма вызова [`glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17106):**

  ```lm2
  image\gpu\sdl\glTexGeniv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1291) · [LMX adapter: image.lm2:17094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17094) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_384b078209f79a33).

  <a id="reading-method-capi_384b078209f79a33"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L13770)

  **Форма вызова [`glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L13770):**

  ```lm2
  image\gpu\sdl\glTexGenxOES(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5620) · [LMX adapter: image.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68a3b2ecc3094e7b).

  <a id="reading-method-capi_68a3b2ecc3094e7b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16856)

  **Форма вызова [`glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16856):**

  ```lm2
  image\gpu\sdl\glTexGenxvOES(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5621) · [LMX adapter: image.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16848) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd9382f3c2ddfd83).

  <a id="reading-method-capi_bd9382f3c2ddfd83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21620)

  **Форма вызова [`glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21620):**

  ```lm2
  image\gpu\sdl\glTexImage2DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11541) · [LMX adapter: image.lm2:21604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21604) · [gl.xml:24632](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58b748f8d48f78a4).

  <a id="reading-method-capi_58b748f8d48f78a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21642)

  **Форма вызова [`glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21642):**

  ```lm2
  image\gpu\sdl\glTexImage3DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11542) · [LMX adapter: image.lm2:21625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21625) · [gl.xml:24682](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24682)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf063216633242df).

  <a id="reading-method-capi_bf063216633242df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L20770)

  **Форма вызова [`glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L20770):**

  ```lm2
  image\gpu\sdl\glTexStorage1D(input_target input_levels input_internalformat input_width)
  ```

  Источник: [SDL_opengl_glext.h:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2455) · [LMX adapter: image.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20758) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faddc368fc63d651).

  <a id="reading-method-capi_faddc368fc63d651"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20779)

  **Форма вызова [`glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20779):**

  ```lm2
  image\gpu\sdl\glTexStorage1DEXT(input_target input_levels input_internalformat input_width)
  ```

  Источник: [SDL_opengl_glext.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8971) · [LMX adapter: image.lm2:20758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20758) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ddb855d97e31270).

  <a id="reading-method-capi_9ddb855d97e31270"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L20798)

  **Форма вызова [`glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L20798):**

  ```lm2
  image\gpu\sdl\glTexStorage2D(input_target input_levels input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2456) · [LMX adapter: image.lm2:20784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20784) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d32397b3c2ae333).

  <a id="reading-method-capi_5d32397b3c2ae333"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20809)

  **Форма вызова [`glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20809):**

  ```lm2
  image\gpu\sdl\glTexStorage2DEXT(input_target input_levels input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:8972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8972) · [LMX adapter: image.lm2:20784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20784) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1cf73ef094ad6bf).

  <a id="reading-method-capi_a1cf73ef094ad6bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20916)

  **Форма вызова [`glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20916):**

  ```lm2
  image\gpu\sdl\glTexStorage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2793) · [LMX adapter: image.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20885) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac9712e959dae167).

  <a id="reading-method-capi_ac9712e959dae167"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L20960)

  **Форма вызова [`glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L20960):**

  ```lm2
  image\gpu\sdl\glTexStorage3D(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2457) · [LMX adapter: image.lm2:20945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20945) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44be42a31a062dae).

  <a id="reading-method-capi_44be42a31a062dae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20972)

  **Форма вызова [`glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20972):**

  ```lm2
  image\gpu\sdl\glTexStorage3DEXT(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:8973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8973) · [LMX adapter: image.lm2:20945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20945) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d4db3346bf801bf).

  <a id="reading-method-capi_9d4db3346bf801bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21032)

  **Форма вызова [`glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21032):**

  ```lm2
  image\gpu\sdl\glTexStorage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2794) · [LMX adapter: image.lm2:20999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20999) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92d10290d32f271e).

  <a id="reading-method-capi_92d10290d32f271e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L20995)

  **Форма вызова [`glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L20995):**

  ```lm2
  image\gpu\sdl\glTexStorage3DMultisampleOES(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengles2_gl2ext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-718) · [LMX adapter: image.lm2:20977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20977) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_283cef5115614ba6).

  <a id="reading-method-capi_283cef5115614ba6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21139)

  **Форма вызова [`glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21139):**

  ```lm2
  image\gpu\sdl\glTexStorageAttribs2DEXT(input_target input_levels input_internalformat input_width input_height input_attrib_list)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2320) · [LMX adapter: image.lm2:21125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21125) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f55b95eee4e2f53).

  <a id="reading-method-capi_5f55b95eee4e2f53"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21099)

  **Форма вызова [`glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21099):**

  ```lm2
  image\gpu\sdl\glTexStorageAttribs3DEXT(input_target input_levels input_internalformat input_width input_height input_depth input_attrib_list)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2321) · [LMX adapter: image.lm2:21084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21084) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faf573d434c0eadf).

  <a id="reading-method-capi_faf573d434c0eadf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21159)

  **Форма вызова [`glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21159):**

  ```lm2
  image\gpu\sdl\glTexStorageMem1DEXT(input_target input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8091) · [LMX adapter: image.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21144) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_722c89f00d71be5f).

  <a id="reading-method-capi_722c89f00d71be5f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21120)

  **Форма вызова [`glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21120):**

  ```lm2
  image\gpu\sdl\glTexStorageMem2DEXT(input_target input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8081) · [LMX adapter: image.lm2:21104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21104) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f588ffdd0d2652d8).

  <a id="reading-method-capi_f588ffdd0d2652d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20940)

  **Форма вызова [`glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20940):**

  ```lm2
  image\gpu\sdl\glTexStorageMem2DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8082) · [LMX adapter: image.lm2:20921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20921) · [gl.xml:24979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dce880dc213416cc).

  <a id="reading-method-capi_dce880dc213416cc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21079)

  **Форма вызова [`glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21079):**

  ```lm2
  image\gpu\sdl\glTexStorageMem3DEXT(input_target input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8083) · [LMX adapter: image.lm2:21062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21062) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3d25f08de6f8e0a).

  <a id="reading-method-capi_d3d25f08de6f8e0a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L21057)

  **Форма вызова [`glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L21057):**

  ```lm2
  image\gpu\sdl\glTexStorageMem3DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8084) · [LMX adapter: image.lm2:21037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21037) · [gl.xml:25001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25001)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0309ce1bc13edda).

  <a id="reading-method-capi_b0309ce1bc13edda"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L15214)

  **Форма вызова [`glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L15214):**

  ```lm2
  image\gpu\sdl\glTexStorageSparseAMD(input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Источник: [SDL_opengl_glext.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6054) · [LMX adapter: image.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15201) · [gl.xml:25013](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fc095b63fedaa27).

  <a id="reading-method-capi_9fc095b63fedaa27"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32495)

  **Форма вызова [`glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32495):**

  ```lm2
  image\gpu\sdl\glTextureImage2DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11545) · [LMX adapter: image.lm2:32477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32477) · [gl.xml:25225](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3f837d57b56573e).

  <a id="reading-method-capi_d3f837d57b56573e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32519)

  **Форма вызова [`glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32519):**

  ```lm2
  image\gpu\sdl\glTextureImage3DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11546) · [LMX adapter: image.lm2:32500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32500) · [gl.xml:25260](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25260)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd59666dec56b3e5).

  <a id="reading-method-capi_cd59666dec56b3e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth` | Начало и размеры области в пикселях или текселях. src/dst относятся к исходному и целевому изображению; для 3D задаётся также глубина. |
| `format`, `internalformat`, `internalFormat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pixels` | Пиксельная память: вход для Upload/Image/SubImage, выход для Get/Read. При подключённом pixel-buffer объекте адрес может задавать смещение в этом буфере. |
| `size4d`, `border`, `woffset` | Ёмкость readback-буфера в байтах, размер сжатого изображения, четвёртая размерность/смещение и border соответствующей операции. |
| `level`, `dstLevel`, `srcLevel` | Mip-уровень, слой или грань кубической текстуры; sourceBaseLevel/sourceLevelCount задают диапазон уровней. |
| `srcName`, `dstName`, `srcTarget`, `dstTarget`, `srcGpu`, `dstGpuMask` | Проход копирования и исходное/целевое изображение либо описания областей; для нескольких GPU отдельно выбираются источник и маска назначения. |
| `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Число и расположение отсчётов multisampling либо фильтр масштабирования при копировании. |

- [`image\gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14641)

  **Форма вызова [`glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14641):**

  ```lm2
  image\gpu\sdl\glMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7413) · [LMX adapter: image.lm2:14623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14623) · [gl.xml:19049](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19049)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_821a9b7945eb8af9).

  <a id="reading-method-capi_821a9b7945eb8af9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14710)

  **Форма вызова [`glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14710):**

  ```lm2
  image\gpu\sdl\glMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7414) · [LMX adapter: image.lm2:14691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14691) · [gl.xml:19061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f479e23b3bb804e2).

  <a id="reading-method-capi_f479e23b3bb804e2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14735)

  **Форма вызова [`glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14735):**

  ```lm2
  image\gpu\sdl\glMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7426) · [LMX adapter: image.lm2:14715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14715) · [gl.xml:19074](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19074)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4800a2165706868).

  <a id="reading-method-capi_a4800a2165706868"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14596)

  **Форма вызова [`glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14596):**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7415) · [LMX adapter: image.lm2:14580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14580) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_101baf37d80c6e6d).

  <a id="reading-method-capi_101baf37d80c6e6d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14472)

  **Форма вызова [`glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14472):**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7416) · [LMX adapter: image.lm2:14454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14454) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3328a1a97c40095d).

  <a id="reading-method-capi_3328a1a97c40095d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14449)

  **Форма вызова [`glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14449):**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7427) · [LMX adapter: image.lm2:14429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14429) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a88c698ca4696f6).

  <a id="reading-method-capi_9a88c698ca4696f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30060)

  **Форма вызова [`glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30060):**

  ```lm2
  image\gpu\sdl\glMulticastCopyImageSubDataNV(input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Источник: [SDL_opengl_glext.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10450) · [LMX adapter: image.lm2:30031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30031) · [gl.xml:19213](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e32448a2e77ed87).

  <a id="reading-method-capi_5e32448a2e77ed87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19774)

  **Форма вызова [`glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19774):**

  ```lm2
  image\gpu\sdl\glTexImage1D(input_target input_level input_internalFormat input_width input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1327) · [LMX adapter: image.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19746) · [glTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b66b4a440db24d14).

  <a id="reading-method-capi_b66b4a440db24d14"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19814)

  **Форма вызова [`glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19814):**

  ```lm2
  image\gpu\sdl\glTexImage2D(input_target input_level input_internalFormat input_width input_height input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1333) · [LMX adapter: image.lm2:19779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19779) · [glTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8ace0ef2dad245c).

  <a id="reading-method-capi_b8ace0ef2dad245c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20903)

  **Форма вызова [`glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20903):**

  ```lm2
  image\gpu\sdl\glTexImage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  <a id="worked-capi_860f1a48a61d1965"></a>
  **Пример на LMX · `glTexImage2DMultisample`**

  Посчитаем вызовы `glTexImage2DMultisample` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexImage2DMultisample(target samples internalformat width height fixedsamplelocations)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1784) · [LMX adapter: image.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20885) · [glTexImage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_860f1a48a61d1965).

  <a id="reading-method-capi_860f1a48a61d1965"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19853)

  **Форма вызова [`glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19853):**

  ```lm2
  image\gpu\sdl\glTexImage3D(input_target input_level input_internalFormat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2237) · [LMX adapter: image.lm2:19819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19819) · [glTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e82f5e769e7b1b19).

  <a id="reading-method-capi_e82f5e769e7b1b19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18671)

  **Форма вызова [`glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18671):**

  ```lm2
  image\gpu\sdl\glTexImage3DEXT(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8646) · [LMX adapter: image.lm2:18651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18651) · [gl.xml:24657](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_163eb90a7f8d3ec1).

  <a id="reading-method-capi_163eb90a7f8d3ec1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21018)

  **Форма вызова [`glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21018):**

  ```lm2
  image\gpu\sdl\glTexImage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1785) · [LMX adapter: image.lm2:20999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20999) · [glTexImage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_537480a7ab5693cf).

  <a id="reading-method-capi_537480a7ab5693cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18647)

  **Форма вызова [`glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18647):**

  ```lm2
  image\gpu\sdl\glTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengles2_gl2ext.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-588) · [LMX adapter: image.lm2:18627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18627) · [gl.xml:24693](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24693)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90797a9e3a276404).

  <a id="reading-method-capi_90797a9e3a276404"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L18780)

  **Форма вызова [`glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L18780):**

  ```lm2
  image\gpu\sdl\glTexImage4DSGIS(input_target input_level input_internalformat input_width input_height input_depth input_size4d input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:12501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12501) · [LMX adapter: image.lm2:18759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18759) · [gl.xml:24706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24706)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_528b8910a4af19ff).

  <a id="reading-method-capi_528b8910a4af19ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19693)

  **Форма вызова [`glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19693):**

  ```lm2
  image\gpu\sdl\glTexSubImage1D(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1363) · [LMX adapter: image.lm2:19670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19670) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f3a4e2c3bc85787).

  <a id="reading-method-capi_6f3a4e2c3bc85787"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19665)

  **Форма вызова [`glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19665):**

  ```lm2
  image\gpu\sdl\glTexSubImage1DEXT(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8580) · [LMX adapter: image.lm2:19642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19642) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f24f286d22ced8f1).

  <a id="reading-method-capi_f24f286d22ced8f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19581)

  **Форма вызова [`glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19581):**

  ```lm2
  image\gpu\sdl\glTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1369) · [LMX adapter: image.lm2:19554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19554) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87a39f44bfb6af48).

  <a id="reading-method-capi_87a39f44bfb6af48"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19549)

  **Форма вызова [`glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19549):**

  ```lm2
  image\gpu\sdl\glTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8581) · [LMX adapter: image.lm2:19522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19522) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dcfbe07daa8aa13).

  <a id="reading-method-capi_7dcfbe07daa8aa13"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19413)

  **Форма вызова [`glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19413):**

  ```lm2
  image\gpu\sdl\glTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2244) · [LMX adapter: image.lm2:19386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19386) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35bcdb43c5d83762).

  <a id="reading-method-capi_35bcdb43c5d83762"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19381)

  **Форма вызова [`glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19381):**

  ```lm2
  image\gpu\sdl\glTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8647) · [LMX adapter: image.lm2:19354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19354) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7175d1a5ddeefc38).

  <a id="reading-method-capi_7175d1a5ddeefc38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19350)

  **Форма вызова [`glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19350):**

  ```lm2
  image\gpu\sdl\glTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengles2_gl2ext.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-589) · [LMX adapter: image.lm2:19331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19331) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c0758fab9381b46).

  <a id="reading-method-capi_3c0758fab9381b46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19248)

  **Форма вызова [`glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19248):**

  ```lm2
  image\gpu\sdl\glTexSubImage4DSGIS(input_target input_level input_xoffset input_yoffset input_zoffset input_woffset input_width input_height input_depth input_size4d input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:12502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12502) · [LMX adapter: image.lm2:19227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19227) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_262ff5b4ff5e27b2).

  <a id="reading-method-capi_262ff5b4ff5e27b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32146)

  **Форма вызова [`glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32146):**

  ```lm2
  image\gpu\sdl\glTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7376) · [LMX adapter: image.lm2:32127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32127) · [gl.xml:25200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_219547696d1fa5ee).

  <a id="reading-method-capi_219547696d1fa5ee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32171)

  **Форма вызова [`glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32171):**

  ```lm2
  image\gpu\sdl\glTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7377) · [LMX adapter: image.lm2:32151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32151) · [gl.xml:25212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_146fa2d5ef3af2dd).

  <a id="reading-method-capi_146fa2d5ef3af2dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32426)

  **Форма вызова [`glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32426):**

  ```lm2
  image\gpu\sdl\glTextureImage2DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11543) · [LMX adapter: image.lm2:32409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32409) · [gl.xml:25236](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04f225492a53dd96).

  <a id="reading-method-capi_04f225492a53dd96"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32197)

  **Форма вызова [`glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32197):**

  ```lm2
  image\gpu\sdl\glTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7389) · [LMX adapter: image.lm2:32176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32176) · [gl.xml:25246](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48fe3480af5b563a).

  <a id="reading-method-capi_48fe3480af5b563a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32449)

  **Форма вызова [`glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32449):**

  ```lm2
  image\gpu\sdl\glTextureImage3DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11544) · [LMX adapter: image.lm2:32431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32431) · [gl.xml:25272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_674ec5134ff9d72c).

  <a id="reading-method-capi_674ec5134ff9d72c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `texunit`, `sampler`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `n` | Пары «текстура — sampler», проход, первый слот и количество привязок/объектов. |
| `filter`, `weights` | Выбранный фильтр и массив его весов. |
| `layer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Слой и фокус foveated-rendering: положение фокуса, усиление по осям и площадь области высокой детализации. |

- [`image\gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13735)

  **Форма вызова [`glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13735):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7495) · [LMX adapter: image.lm2:13718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_428abd86e2e9506c).

  <a id="reading-method-capi_428abd86e2e9506c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13757)

  **Форма вызова [`glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13757):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7496) · [LMX adapter: image.lm2:13748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13748) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6e870b021af95e8).

  <a id="reading-method-capi_d6e870b021af95e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12954)

  **Форма вызова [`glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12954):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterfEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7411) · [LMX adapter: image.lm2:12937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12937) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df2c02384ba6e28a).

  <a id="reading-method-capi_df2c02384ba6e28a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13700)

  **Форма вызова [`glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13700):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7412) · [LMX adapter: image.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e0ccf1f64a9d9d2).

  <a id="reading-method-capi_7e0ccf1f64a9d9d2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12989)

  **Форма вызова [`glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12989):**

  ```lm2
  image\gpu\sdl\glMultiTexParameteriEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7409) · [LMX adapter: image.lm2:12972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12972) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_698f8bc2e7226bec).

  <a id="reading-method-capi_698f8bc2e7226bec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13743)

  **Форма вызова [`glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13743):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7410) · [LMX adapter: image.lm2:13718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27872552cf3e07b3).

  <a id="reading-method-capi_27872552cf3e07b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34732)

  **Форма вызова [`glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34732):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIiv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1878) · [LMX adapter: image.lm2:34719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34719) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f50c965869993630).

  <a id="reading-method-capi_f50c965869993630"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34760)

  **Форма вызова [`glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34760):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIivEXT(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2117) · [LMX adapter: image.lm2:34747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34747) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acd3a534d6d8fb71).

  <a id="reading-method-capi_acd3a534d6d8fb71"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34771)

  **Форма вызова [`glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34771):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIivOES(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-614) · [LMX adapter: image.lm2:34747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34747) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8488bb975b583f7f).

  <a id="reading-method-capi_8488bb975b583f7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34838)

  **Форма вызова [`glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34838):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuiv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1879) · [LMX adapter: image.lm2:34825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34825) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f93b76da84b59e4).

  <a id="reading-method-capi_4f93b76da84b59e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34855)

  **Форма вызова [`glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34855):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuivEXT(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2118) · [LMX adapter: image.lm2:34842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34842) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f8d1ca3d80e6de0).

  <a id="reading-method-capi_6f8d1ca3d80e6de0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34866)

  **Форма вызова [`glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34866):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuivOES(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-615) · [LMX adapter: image.lm2:34842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34842) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bed35bf6fdcb77b).

  <a id="reading-method-capi_8bed35bf6fdcb77b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L31444)

  **Форма вызова [`glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L31444):**

  ```lm2
  image\gpu\sdl\glSamplerParameterf(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1876) · [LMX adapter: image.lm2:31432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31432) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_010a505b0fc986c2).

  <a id="reading-method-capi_010a505b0fc986c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34657)

  **Форма вызова [`glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34657):**

  ```lm2
  image\gpu\sdl\glSamplerParameterfv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1877) · [LMX adapter: image.lm2:34644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34644) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_224b1491a2392165).

  <a id="reading-method-capi_224b1491a2392165"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L31564)

  **Форма вызова [`glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L31564):**

  ```lm2
  image\gpu\sdl\glSamplerParameteri(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1874) · [LMX adapter: image.lm2:31552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31552) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee8dc88e184560a6).

  <a id="reading-method-capi_ee8dc88e184560a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34743)

  **Форма вызова [`glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34743):**

  ```lm2
  image\gpu\sdl\glSamplerParameteriv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1875) · [LMX adapter: image.lm2:34719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34719) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76939814d7e4f41f).

  <a id="reading-method-capi_76939814d7e4f41f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L25241)

  **Форма вызова [`glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L25241):**

  ```lm2
  image\gpu\sdl\glTexBumpParameterfvATI(input_pname input_param)
  ```

  <a id="worked-capi_a2402a4595ca6819"></a>
  **Пример на LMX · `glTexBumpParameterfvATI`**

  Посчитаем вызовы `glTexBumpParameterfvATI` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexBumpParameterfvATI(pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6377) · [LMX adapter: image.lm2:25234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2402a4595ca6819).

  <a id="reading-method-capi_a2402a4595ca6819"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L25489)

  **Форма вызова [`glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L25489):**

  ```lm2
  image\gpu\sdl\glTexBumpParameterivATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6376) · [LMX adapter: image.lm2:25482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd238948843d98da).

  <a id="reading-method-capi_cd238948843d98da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L15313)

  **Форма вызова [`glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L15313):**

  ```lm2
  image\gpu\sdl\glTexFilterFuncSGIS(input_target input_filter input_n input_weights)
  ```

  Источник: [SDL_opengl_glext.h:12533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12533) · [LMX adapter: image.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15303) · [gl.xml:24510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca4bf79e21b0dade).

  <a id="reading-method-capi_ca4bf79e21b0dade"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17224)

  **Форма вызова [`glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17224):**

  ```lm2
  image\gpu\sdl\glTexParameterIiv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1551) · [LMX adapter: image.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17165) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e571667132529e28).

  <a id="reading-method-capi_e571667132529e28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17239)

  **Форма вызова [`glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17239):**

  ```lm2
  image\gpu\sdl\glTexParameterIivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8823) · [LMX adapter: image.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17165) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e974704f0f89d12).

  <a id="reading-method-capi_4e974704f0f89d12"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17310)

  **Форма вызова [`glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17310):**

  ```lm2
  image\gpu\sdl\glTexParameterIivOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-610) · [LMX adapter: image.lm2:17294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17294) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6d03d1c24f0fa15).

  <a id="reading-method-capi_c6d03d1c24f0fa15"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17331)

  **Форма вызова [`glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17331):**

  ```lm2
  image\gpu\sdl\glTexParameterIuiv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1552) · [LMX adapter: image.lm2:17315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17315) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e9be3e5730f9369e).

  <a id="reading-method-capi_e9be3e5730f9369e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17346)

  **Форма вызова [`glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17346):**

  ```lm2
  image\gpu\sdl\glTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8824) · [LMX adapter: image.lm2:17315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17315) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f18d66b3c573c41f).

  <a id="reading-method-capi_f18d66b3c573c41f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17366)

  **Форма вызова [`glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17366):**

  ```lm2
  image\gpu\sdl\glTexParameterIuivOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-611) · [LMX adapter: image.lm2:17350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17350) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88c2db4060d58e9e).

  <a id="reading-method-capi_88c2db4060d58e9e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13946)

  **Форма вызова [`glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13946):**

  ```lm2
  image\gpu\sdl\glTexParameterf(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1308) · [LMX adapter: image.lm2:13919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13919) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4656582175b4050c).

  <a id="reading-method-capi_4656582175b4050c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17089)

  **Форма вызова [`glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17089):**

  ```lm2
  image\gpu\sdl\glTexParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1311) · [LMX adapter: image.lm2:17042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17042) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c381eca0bf8a4ab).

  <a id="reading-method-capi_5c381eca0bf8a4ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14122)

  **Форма вызова [`glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14122):**

  ```lm2
  image\gpu\sdl\glTexParameteri(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1309) · [LMX adapter: image.lm2:14095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14095) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb33075e589ec1ba).

  <a id="reading-method-capi_cb33075e589ec1ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17290)

  **Форма вызова [`glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17290):**

  ```lm2
  image\gpu\sdl\glTexParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1313) · [LMX adapter: image.lm2:17243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17243) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d57d50bf9fc6fe37).

  <a id="reading-method-capi_d57d50bf9fc6fe37"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13827)

  **Форма вызова [`glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13827):**

  ```lm2
  image\gpu\sdl\glTexParameterxOES(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5557) · [LMX adapter: image.lm2:13805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13805) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8eef13ff652dabaf).

  <a id="reading-method-capi_8eef13ff652dabaf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16906)

  **Форма вызова [`glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16906):**

  ```lm2
  image\gpu\sdl\glTexParameterxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5558) · [LMX adapter: image.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98ae4bb993ae5cb1).

  <a id="reading-method-capi_98ae4bb993ae5cb1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41556)

  **Форма вызова [`glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41556):**

  ```lm2
  image\gpu\sdl\glTextureFoveationParametersQCOM(input_texture input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3962) · [LMX adapter: image.lm2:41543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41543) · [gl.xml:25189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2737e31b4926b2dd).

  <a id="reading-method-capi_2737e31b4926b2dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34820)

  **Форма вызова [`glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34820):**

  ```lm2
  image\gpu\sdl\glTextureParameterIiv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3081) · [LMX adapter: image.lm2:34806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34806) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa17da109305ac59).

  <a id="reading-method-capi_fa17da109305ac59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `s`, `t`, `r`, `q`, `v`, `w`, `x`, `y`, `z`, `coords`, `p` | Компоненты текстурной координаты либо массив компонентов. Векторные варианты читают из массива число компонентов, указанное в имени метода. |
| `target`, `texture`, `texunit` | Текстурный слот или объект, для которого задаются/читаются координаты. |
| `pointer`, `ptr`, `stride`, `ptrstride`, `size`, `type` | Массив координат либо буфер со смещением; size задаёт число компонентов, type — их тип, stride — шаг записи в байтах. vaobj выбирает vertex array. |
| `coord`, `count`, `n`, `tc`, `rc`, `swizzle`, `dst` | Выбираемая координата, число записей, перестановка компонентов и место результата. |
| `nx`, `ny`, `nz`, `g`, `b`, `a`, `c` | Дополнительная нормаль или цвет в комбинированных методах передачи вершины. |

- [`image\gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L25043)

  **Форма вызова [`glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L25043):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2968) · [LMX adapter: image.lm2:25006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25006) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_602e204526cfef2a).

  <a id="reading-method-capi_602e204526cfef2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L17785)

  **Форма вызова [`glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L17785):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2f(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2747) · [LMX adapter: image.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17773) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15b0f3a2528d5ace).

  <a id="reading-method-capi_15b0f3a2528d5ace"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L17796)

  **Форма вызова [`glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L17796):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2969) · [LMX adapter: image.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17773) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97e925c5d96f4642).

  <a id="reading-method-capi_97e925c5d96f4642"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L25402)

  **Форма вызова [`glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L25402):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2749) · [LMX adapter: image.lm2:25374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25374) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b56df0598530f1ae).

  <a id="reading-method-capi_b56df0598530f1ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25411)

  **Форма вызова [`glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25411):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2970) · [LMX adapter: image.lm2:25374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25374) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c538731e8912e56).

  <a id="reading-method-capi_7c538731e8912e56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L18057)

  **Форма вызова [`glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L18057):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2hNV(input_target input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10607) · [LMX adapter: image.lm2:18049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18049) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edfc517b59453729).

  <a id="reading-method-capi_edfc517b59453729"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L25465)

  **Форма вызова [`glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L25465):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10608) · [LMX adapter: image.lm2:25452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25452) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7f72c13fa39cecc).

  <a id="reading-method-capi_d7f72c13fa39cecc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L18947)

  **Форма вызова [`glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L18947):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2i(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2751) · [LMX adapter: image.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38f5d9e9b20de3be).

  <a id="reading-method-capi_38f5d9e9b20de3be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L18958)

  **Форма вызова [`glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L18958):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2iARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2971) · [LMX adapter: image.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5567d2ce376cf1b5).

  <a id="reading-method-capi_5567d2ce376cf1b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L25621)

  **Форма вызова [`glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L25621):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2753) · [LMX adapter: image.lm2:25593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25593) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_831de5efb65a5ef3).

  <a id="reading-method-capi_831de5efb65a5ef3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25630)

  **Форма вызова [`glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25630):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2972) · [LMX adapter: image.lm2:25593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25593) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08070b47a88a8cf4).

  <a id="reading-method-capi_08070b47a88a8cf4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L20556)

  **Форма вызова [`glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L20556):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2s(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2755) · [LMX adapter: image.lm2:20544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20544) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cea54d25182bdd4).

  <a id="reading-method-capi_9cea54d25182bdd4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L20567)

  **Форма вызова [`glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L20567):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2sARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2973) · [LMX adapter: image.lm2:20544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20544) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42949b437e8c036c).

  <a id="reading-method-capi_42949b437e8c036c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L25777)

  **Форма вызова [`glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L25777):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2757) · [LMX adapter: image.lm2:25749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25749) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4788358aa91df6e).

  <a id="reading-method-capi_f4788358aa91df6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L25786)

  **Форма вызова [`glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L25786):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2974) · [LMX adapter: image.lm2:25749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25749) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fcfd9aaa72427bca).

  <a id="reading-method-capi_fcfd9aaa72427bca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L17517)

  **Форма вызова [`glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L17517):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2xOES(input_texture input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5592) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17509) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa37bab347dad5ae).

  <a id="reading-method-capi_fa37bab347dad5ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L25136)

  **Форма вызова [`glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L25136):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5593) · [LMX adapter: image.lm2:25123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3a3d8fbce09e8ff).

  <a id="reading-method-capi_d3a3d8fbce09e8ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12363)

  **Форма вызова [`glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12363):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3bOES(input_texture input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5382) · [LMX adapter: image.lm2:12354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12354) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f356c97871fba3a9).

  <a id="reading-method-capi_f356c97871fba3a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L24906)

  **Форма вызова [`glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L24906):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3bvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5383) · [LMX adapter: image.lm2:24887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24887) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e81b6f3e9d324912).

  <a id="reading-method-capi_e81b6f3e9d324912"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L12556)

  **Форма вызова [`glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L12556):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3d(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2759) · [LMX adapter: image.lm2:12542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12542) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3044121bf182ff31).

  <a id="reading-method-capi_3044121bf182ff31"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L12569)

  **Форма вызова [`glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L12569):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2975) · [LMX adapter: image.lm2:12542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12542) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9f9e85bc6fe4b17).

  <a id="reading-method-capi_b9f9e85bc6fe4b17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L25052)

  **Форма вызова [`glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L25052):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2761) · [LMX adapter: image.lm2:25006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25006) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6618875c69eb8e89).

  <a id="reading-method-capi_6618875c69eb8e89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L25061)

  **Форма вызова [`glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L25061):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2976) · [LMX adapter: image.lm2:25006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25006) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eca29dac40af0e58).

  <a id="reading-method-capi_eca29dac40af0e58"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L17862)

  **Форма вызова [`glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L17862):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3f(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2763) · [LMX adapter: image.lm2:17848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17848) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74f1af255008e5b5).

  <a id="reading-method-capi_74f1af255008e5b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L17875)

  **Форма вызова [`glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L17875):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2977) · [LMX adapter: image.lm2:17848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17848) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c35b4ad32bc2795).

  <a id="reading-method-capi_9c35b4ad32bc2795"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L25420)

  **Форма вызова [`glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L25420):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2765) · [LMX adapter: image.lm2:25374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25374) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2eb2061be52c7d9).

  <a id="reading-method-capi_d2eb2061be52c7d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25429)

  **Форма вызова [`glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25429):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2978) · [LMX adapter: image.lm2:25374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25374) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12cf2cd3adbb66eb).

  <a id="reading-method-capi_12cf2cd3adbb66eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L18071)

  **Форма вызова [`glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L18071):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3hNV(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10609) · [LMX adapter: image.lm2:18062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18062) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89df083b4bacf2b3).

  <a id="reading-method-capi_89df083b4bacf2b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L25471)

  **Форма вызова [`glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L25471):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10610) · [LMX adapter: image.lm2:25452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25452) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73bbdd8c501a41c5).

  <a id="reading-method-capi_73bbdd8c501a41c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L19003)

  **Форма вызова [`glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L19003):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3i(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2767) · [LMX adapter: image.lm2:18989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18989) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77341d54a7574c3b).

  <a id="reading-method-capi_77341d54a7574c3b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L19016)

  **Форма вызова [`glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L19016):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3iARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2979) · [LMX adapter: image.lm2:18989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18989) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_262dc2dcaa95d7fb).

  <a id="reading-method-capi_262dc2dcaa95d7fb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L25639)

  **Форма вызова [`glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L25639):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2769) · [LMX adapter: image.lm2:25593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25593) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a4300f51375b7a8).

  <a id="reading-method-capi_5a4300f51375b7a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25648)

  **Форма вызова [`glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25648):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2980) · [LMX adapter: image.lm2:25593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25593) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00198742827d86c8).

  <a id="reading-method-capi_00198742827d86c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L20612)

  **Форма вызова [`glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L20612):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3s(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2771) · [LMX adapter: image.lm2:20598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20598) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9e6fed052a3c680).

  <a id="reading-method-capi_b9e6fed052a3c680"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L20625)

  **Форма вызова [`glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L20625):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3sARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2981) · [LMX adapter: image.lm2:20598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20598) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_471d87ff97646478).

  <a id="reading-method-capi_471d87ff97646478"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L25795)

  **Форма вызова [`glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L25795):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2773) · [LMX adapter: image.lm2:25749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25749) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ace57743d33a5ed).

  <a id="reading-method-capi_4ace57743d33a5ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L25804)

  **Форма вызова [`glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L25804):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2982) · [LMX adapter: image.lm2:25749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25749) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad8801e669cfa09d).

  <a id="reading-method-capi_ad8801e669cfa09d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L17531)

  **Форма вызова [`glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L17531):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3xOES(input_texture input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5594) · [LMX adapter: image.lm2:17522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17522) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_559f6fadd22c8517).

  <a id="reading-method-capi_559f6fadd22c8517"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L25142)

  **Форма вызова [`glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L25142):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5595) · [LMX adapter: image.lm2:25123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea7c637b290641af).

  <a id="reading-method-capi_ea7c637b290641af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12378)

  **Форма вызова [`glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12378):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4bOES(input_texture input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5384) · [LMX adapter: image.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12368) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a22bc5482464732).

  <a id="reading-method-capi_3a22bc5482464732"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L24912)

  **Форма вызова [`glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L24912):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4bvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5385) · [LMX adapter: image.lm2:24887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24887) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_373430fad436f370).

  <a id="reading-method-capi_373430fad436f370"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L12618)

  **Форма вызова [`glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L12618):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4d(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2775) · [LMX adapter: image.lm2:12602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12602) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc508c71983355bc).

  <a id="reading-method-capi_dc508c71983355bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L12633)

  **Форма вызова [`glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L12633):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2983) · [LMX adapter: image.lm2:12602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12602) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10b28031612927b5).

  <a id="reading-method-capi_10b28031612927b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L25070)

  **Форма вызова [`glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L25070):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2777) · [LMX adapter: image.lm2:25006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25006) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a31a938fac707fe).

  <a id="reading-method-capi_0a31a938fac707fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25079)

  **Форма вызова [`glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25079):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2984) · [LMX adapter: image.lm2:25006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25006) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ced73e4e2c174f6).

  <a id="reading-method-capi_4ced73e4e2c174f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L17924)

  **Форма вызова [`glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L17924):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4f(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2779) · [LMX adapter: image.lm2:17908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17908) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d4c12460ddee078).

  <a id="reading-method-capi_8d4c12460ddee078"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L17939)

  **Форма вызова [`glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L17939):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2985) · [LMX adapter: image.lm2:17908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17908) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abf945e2f70d2ebd).

  <a id="reading-method-capi_abf945e2f70d2ebd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L25438)

  **Форма вызова [`glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L25438):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2781) · [LMX adapter: image.lm2:25374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25374) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4d4e4378da4766f).

  <a id="reading-method-capi_d4d4e4378da4766f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25447)

  **Форма вызова [`glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25447):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2986) · [LMX adapter: image.lm2:25374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25374) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84764e180262506).

  <a id="reading-method-capi_a84764e180262506"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L18086)

  **Форма вызова [`glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L18086):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4hNV(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10611) · [LMX adapter: image.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18076) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f692d6bdf7f12345).

  <a id="reading-method-capi_f692d6bdf7f12345"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L25477)

  **Форма вызова [`glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L25477):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10612) · [LMX adapter: image.lm2:25452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25452) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ac97e6cceb74282).

  <a id="reading-method-capi_3ac97e6cceb74282"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L19066)

  **Форма вызова [`glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L19066):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4i(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2783) · [LMX adapter: image.lm2:19050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19050) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cbdb25044fdac1a).

  <a id="reading-method-capi_4cbdb25044fdac1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L19081)

  **Форма вызова [`glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L19081):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4iARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2987) · [LMX adapter: image.lm2:19050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19050) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a586adb5aaa0d550).

  <a id="reading-method-capi_a586adb5aaa0d550"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L25657)

  **Форма вызова [`glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L25657):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2785) · [LMX adapter: image.lm2:25593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25593) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07fe2f0862f4ca3).

  <a id="reading-method-capi_e07fe2f0862f4ca3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25666)

  **Форма вызова [`glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25666):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2988) · [LMX adapter: image.lm2:25593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25593) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e124cc857bdca33).

  <a id="reading-method-capi_5e124cc857bdca33"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L20660)

  **Форма вызова [`glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L20660):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4s(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2787) · [LMX adapter: image.lm2:20644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20644) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0559c8c398a0074d).

  <a id="reading-method-capi_0559c8c398a0074d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L20675)

  **Форма вызова [`glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L20675):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4sARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2989) · [LMX adapter: image.lm2:20644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20644) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7af7159e5e0d9f5e).

  <a id="reading-method-capi_7af7159e5e0d9f5e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L25813)

  **Форма вызова [`glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L25813):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2789) · [LMX adapter: image.lm2:25749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25749) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96de3de7762e0fd0).

  <a id="reading-method-capi_96de3de7762e0fd0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L25822)

  **Форма вызова [`glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L25822):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2990) · [LMX adapter: image.lm2:25749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25749) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cf347bb627135eb).

  <a id="reading-method-capi_0cf347bb627135eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L17546)

  **Форма вызова [`glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L17546):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4xOES(input_texture input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5547) · [LMX adapter: image.lm2:17536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17536) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f15f769f1e65cba8).

  <a id="reading-method-capi_f15f769f1e65cba8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L25148)

  **Форма вызова [`glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L25148):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5596) · [LMX adapter: image.lm2:25123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4dbcb8e99321d368).

  <a id="reading-method-capi_4dbcb8e99321d368"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L15385)

  **Форма вызова [`glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L15385):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP1ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1910) · [LMX adapter: image.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15377) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a916483e5c16a199).

  <a id="reading-method-capi_a916483e5c16a199"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L17378)

  **Форма вызова [`glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L17378):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP1uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1911) · [LMX adapter: image.lm2:17370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17370) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28d02b13c977a735).

  <a id="reading-method-capi_28d02b13c977a735"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L15392)

  **Форма вызова [`glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L15392):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP2ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1912) · [LMX adapter: image.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15377) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d0abc7567817697).

  <a id="reading-method-capi_2d0abc7567817697"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L17385)

  **Форма вызова [`glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L17385):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP2uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1913) · [LMX adapter: image.lm2:17370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17370) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b8e02fc7d5d13b7).

  <a id="reading-method-capi_2b8e02fc7d5d13b7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L15399)

  **Форма вызова [`glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L15399):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP3ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1914) · [LMX adapter: image.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15377) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c5e5a65a0dad1c2).

  <a id="reading-method-capi_8c5e5a65a0dad1c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L17392)

  **Форма вызова [`glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L17392):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP3uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1915) · [LMX adapter: image.lm2:17370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17370) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d512c4dbc0c7454e).

  <a id="reading-method-capi_d512c4dbc0c7454e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L15406)

  **Форма вызова [`glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L15406):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP4ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1916) · [LMX adapter: image.lm2:15377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15377) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd37e86fa980d25a).

  <a id="reading-method-capi_fd37e86fa980d25a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L17399)

  **Форма вызова [`glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L17399):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP4uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1917) · [LMX adapter: image.lm2:17370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17370) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f0ceee008d86885).

  <a id="reading-method-capi_7f0ceee008d86885"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L18817)

  **Форма вызова [`glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L18817):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordPointerEXT(input_texunit input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7393) · [LMX adapter: image.lm2:18804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18804) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_359bf4a8685ac682).

  <a id="reading-method-capi_359bf4a8685ac682"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L40388)

  **Форма вызова [`glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L40388):**

  ```lm2
  image\gpu\sdl\glPassTexCoordATI(input_dst input_coord input_swizzle)
  ```

  Источник: [SDL_opengl_glext.h:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6509) · [LMX adapter: image.lm2:40380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40380) · [gl.xml:19997](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92c846bb0f05352e).

  <a id="reading-method-capi_92c846bb0f05352e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35266)

  **Форма вызова [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35266):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN(input_rc input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13193) · [LMX adapter: image.lm2:35248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35248) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efa166866a358435).

  <a id="reading-method-capi_efa166866a358435"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45825)

  **Форма вызова [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45825):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN(input_rc input_tc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13194) · [LMX adapter: image.lm2:45815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45815) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ae2ba9fd72685f9).

  <a id="reading-method-capi_0ae2ba9fd72685f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35306)

  **Форма вызова [`glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35306):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN(input_rc input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13191) · [LMX adapter: image.lm2:35292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35292) · [gl.xml:22720](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5625ae68c9bee8eb).

  <a id="reading-method-capi_5625ae68c9bee8eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45852)

  **Форма вызова [`glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45852):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN(input_rc input_tc input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13192) · [LMX adapter: image.lm2:45843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45843) · [gl.xml:22732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4449bb7e5e6a6c84).

  <a id="reading-method-capi_4449bb7e5e6a6c84"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35210)

  **Форма вызова [`glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35210):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fSUN(input_rc input_s input_t input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13189) · [LMX adapter: image.lm2:35199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35199) · [gl.xml:22739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_369fbd051cf0d51a).

  <a id="reading-method-capi_369fbd051cf0d51a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45810)

  **Форма вызова [`glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45810):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fvSUN(input_rc input_tc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13190) · [LMX adapter: image.lm2:45802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45802) · [gl.xml:22748](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22748)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7529e9849cbe5213).

  <a id="reading-method-capi_7529e9849cbe5213"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L4919)

  **Форма вызова [`glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L4919):**

  ```lm2
  image\gpu\sdl\glTexCoord1bOES(input_s)
  ```

  Источник: [SDL_opengl_glext.h:5386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5386) · [LMX adapter: image.lm2:4914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4914)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_caae2c2c7f3c807b).

  <a id="reading-method-capi_caae2c2c7f3c807b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L46790)

  **Форма вызова [`glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L46790):**

  ```lm2
  image\gpu\sdl\glTexCoord1bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5387) · [LMX adapter: image.lm2:46785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78aa5807c236c3b1).

  <a id="reading-method-capi_78aa5807c236c3b1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5233)

  **Форма вызова [`glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5233):**

  ```lm2
  image\gpu\sdl\glTexCoord1d(input_s)
  ```

  <a id="worked-capi_c9dd30f84f3802fc"></a>
  **Пример на LMX · `glTexCoord1d`**

  Посчитаем вызовы `glTexCoord1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexCoord1d(s)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1075) · [LMX adapter: image.lm2:5227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5227) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9dd30f84f3802fc).

  <a id="reading-method-capi_c9dd30f84f3802fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47082)

  **Форма вызова [`glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47082):**

  ```lm2
  image\gpu\sdl\glTexCoord1dv(input_v)
  ```

  Источник: [SDL_opengl.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1095) · [LMX adapter: image.lm2:47040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47040) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5977602c174cfa7).

  <a id="reading-method-capi_e5977602c174cfa7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7135)

  **Форма вызова [`glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7135):**

  ```lm2
  image\gpu\sdl\glTexCoord1f(input_s)
  ```

  Источник: [SDL_opengl.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1076) · [LMX adapter: image.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7129) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3bc97d5a6f52dbc).

  <a id="reading-method-capi_b3bc97d5a6f52dbc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47535)

  **Форма вызова [`glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47535):**

  ```lm2
  image\gpu\sdl\glTexCoord1fv(input_v)
  ```

  Источник: [SDL_opengl.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1096) · [LMX adapter: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47493) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11f94a5c9a678f9f).

  <a id="reading-method-capi_11f94a5c9a678f9f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L7534)

  **Форма вызова [`glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L7534):**

  ```lm2
  image\gpu\sdl\glTexCoord1hNV(input_s)
  ```

  Источник: [SDL_opengl_glext.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10597) · [LMX adapter: image.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1ccd3dc5f5b3af0).

  <a id="reading-method-capi_c1ccd3dc5f5b3af0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L47619)

  **Форма вызова [`glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L47619):**

  ```lm2
  image\gpu\sdl\glTexCoord1hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10598) · [LMX adapter: image.lm2:47594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d748c1e9c528e70).

  <a id="reading-method-capi_9d748c1e9c528e70"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7926)

  **Форма вызова [`glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7926):**

  ```lm2
  image\gpu\sdl\glTexCoord1i(input_s)
  ```

  Источник: [SDL_opengl.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1077) · [LMX adapter: image.lm2:7915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78277937fbac35af).

  <a id="reading-method-capi_78277937fbac35af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L47790)

  **Форма вызова [`glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L47790):**

  ```lm2
  image\gpu\sdl\glTexCoord1iv(input_v)
  ```

  Источник: [SDL_opengl.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1097) · [LMX adapter: image.lm2:47748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47748) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe8b46897b59cc8a).

  <a id="reading-method-capi_fe8b46897b59cc8a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L8226)

  **Форма вызова [`glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L8226):**

  ```lm2
  image\gpu\sdl\glTexCoord1s(input_s)
  ```

  Источник: [SDL_opengl.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1078) · [LMX adapter: image.lm2:8220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8220) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11378276e088a36e).

  <a id="reading-method-capi_11378276e088a36e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L47958)

  **Форма вызова [`glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L47958):**

  ```lm2
  image\gpu\sdl\glTexCoord1sv(input_v)
  ```

  Источник: [SDL_opengl.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1098) · [LMX adapter: image.lm2:47916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47916) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed32032b28c43260).

  <a id="reading-method-capi_ed32032b28c43260"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6536)

  **Форма вызова [`glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6536):**

  ```lm2
  image\gpu\sdl\glTexCoord1xOES(input_s)
  ```

  Источник: [SDL_opengl_glext.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5612) · [LMX adapter: image.lm2:6531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8911dcb3e74780c7).

  <a id="reading-method-capi_8911dcb3e74780c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47185)

  **Форма вызова [`glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47185):**

  ```lm2
  image\gpu\sdl\glTexCoord1xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5613) · [LMX adapter: image.lm2:47146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a00c0e9746176263).

  <a id="reading-method-capi_a00c0e9746176263"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L4929)

  **Форма вызова [`glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L4929):**

  ```lm2
  image\gpu\sdl\glTexCoord2bOES(input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5388) · [LMX adapter: image.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4923)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3201cbda89d22ce).

  <a id="reading-method-capi_f3201cbda89d22ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46795)

  **Форма вызова [`glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46795):**

  ```lm2
  image\gpu\sdl\glTexCoord2bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5389) · [LMX adapter: image.lm2:46785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a54490fbfe0d69a).

  <a id="reading-method-capi_7a54490fbfe0d69a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5245)

  **Форма вызова [`glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5245):**

  ```lm2
  image\gpu\sdl\glTexCoord2d(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1080) · [LMX adapter: image.lm2:5237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5237) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_025fea4a3a712c17).

  <a id="reading-method-capi_025fea4a3a712c17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47088)

  **Форма вызова [`glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47088):**

  ```lm2
  image\gpu\sdl\glTexCoord2dv(input_v)
  ```

  Источник: [SDL_opengl.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1100) · [LMX adapter: image.lm2:47040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47040) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94519a0e8989178e).

  <a id="reading-method-capi_94519a0e8989178e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7156)

  **Форма вызова [`glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7156):**

  ```lm2
  image\gpu\sdl\glTexCoord2f(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1081) · [LMX adapter: image.lm2:7148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7148) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da391eb081125e0f).

  <a id="reading-method-capi_da391eb081125e0f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7202)

  **Форма вызова [`glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7202):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor3fVertex3fSUN(input_s input_t input_r input_g input_b input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13171) · [LMX adapter: image.lm2:7190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7190) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab3f8ae00e46c58b).

  <a id="reading-method-capi_ab3f8ae00e46c58b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47371)

  **Форма вызова [`glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47371):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor3fVertex3fvSUN(input_tc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13172) · [LMX adapter: image.lm2:47364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47364) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c701efaf888227bc).

  <a id="reading-method-capi_c701efaf888227bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7125)

  **Форма вызова [`glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7125):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fSUN(input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13175) · [LMX adapter: image.lm2:7109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7109) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2243baa02ca6c144).

  <a id="reading-method-capi_2243baa02ca6c144"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47352)

  **Форма вызова [`glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47352):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fvSUN(input_tc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13176) · [LMX adapter: image.lm2:47344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b96a20db71c9c5b9).

  <a id="reading-method-capi_b96a20db71c9c5b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26094)

  **Форма вызова [`glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26094):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4ubVertex3fSUN(input_s input_t input_r input_g input_b input_a input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13169) · [LMX adapter: image.lm2:26079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26079) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5281a5909fac2c37).

  <a id="reading-method-capi_5281a5909fac2c37"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45725)

  **Форма вызова [`glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45725):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4ubVertex3fvSUN(input_tc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13170) · [LMX adapter: image.lm2:45716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45716) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9852c0f6ea50c34e).

  <a id="reading-method-capi_9852c0f6ea50c34e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7082)

  **Форма вызова [`glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7082):**

  ```lm2
  image\gpu\sdl\glTexCoord2fNormal3fVertex3fSUN(input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13173) · [LMX adapter: image.lm2:7070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6dceb86a38dd6bc).

  <a id="reading-method-capi_a6dceb86a38dd6bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47382)

  **Форма вызова [`glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47382):**

  ```lm2
  image\gpu\sdl\glTexCoord2fNormal3fVertex3fvSUN(input_tc input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13174) · [LMX adapter: image.lm2:47375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47375) · [gl.xml:24089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33cf9b553ae41312).

  <a id="reading-method-capi_33cf9b553ae41312"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7231)

  **Форма вызова [`glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7231):**

  ```lm2
  image\gpu\sdl\glTexCoord2fVertex3fSUN(input_s input_t input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13165) · [LMX adapter: image.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_227c8d6df9ea3b6d).

  <a id="reading-method-capi_227c8d6df9ea3b6d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47392)

  **Форма вызова [`glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47392):**

  ```lm2
  image\gpu\sdl\glTexCoord2fVertex3fvSUN(input_tc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13166) · [LMX adapter: image.lm2:47386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47386) · [gl.xml:24103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed94fe13f1f9fae3).

  <a id="reading-method-capi_ed94fe13f1f9fae3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47541)

  **Форма вызова [`glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47541):**

  ```lm2
  image\gpu\sdl\glTexCoord2fv(input_v)
  ```

  Источник: [SDL_opengl.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1101) · [LMX adapter: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47493) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca345d9e74690176).

  <a id="reading-method-capi_ca345d9e74690176"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L7544)

  **Форма вызова [`glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L7544):**

  ```lm2
  image\gpu\sdl\glTexCoord2hNV(input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10599) · [LMX adapter: image.lm2:7538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23bcacc6d5897d19).

  <a id="reading-method-capi_23bcacc6d5897d19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47624)

  **Форма вызова [`glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47624):**

  ```lm2
  image\gpu\sdl\glTexCoord2hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10600) · [LMX adapter: image.lm2:47594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89831dd9caceddba).

  <a id="reading-method-capi_89831dd9caceddba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7938)

  **Форма вызова [`glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7938):**

  ```lm2
  image\gpu\sdl\glTexCoord2i(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1082) · [LMX adapter: image.lm2:7930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7930) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22cc9ece256010d5).

  <a id="reading-method-capi_22cc9ece256010d5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L47796)

  **Форма вызова [`glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L47796):**

  ```lm2
  image\gpu\sdl\glTexCoord2iv(input_v)
  ```

  Источник: [SDL_opengl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1102) · [LMX adapter: image.lm2:47748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47748) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb024cf6a9f42673).

  <a id="reading-method-capi_fb024cf6a9f42673"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L8238)

  **Форма вызова [`glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L8238):**

  ```lm2
  image\gpu\sdl\glTexCoord2s(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1083) · [LMX adapter: image.lm2:8230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8230) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_883605b6d77afd86).

  <a id="reading-method-capi_883605b6d77afd86"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L47964)

  **Форма вызова [`glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L47964):**

  ```lm2
  image\gpu\sdl\glTexCoord2sv(input_v)
  ```

  Источник: [SDL_opengl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1103) · [LMX adapter: image.lm2:47916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47916) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d89eb2b067d0875f).

  <a id="reading-method-capi_d89eb2b067d0875f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6555)

  **Форма вызова [`glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6555):**

  ```lm2
  image\gpu\sdl\glTexCoord2xOES(input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5614) · [LMX adapter: image.lm2:6549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_101bf85dbffc0255).

  <a id="reading-method-capi_101bf85dbffc0255"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47190)

  **Форма вызова [`glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47190):**

  ```lm2
  image\gpu\sdl\glTexCoord2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5615) · [LMX adapter: image.lm2:47146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec4cb99488c41401).

  <a id="reading-method-capi_ec4cb99488c41401"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L4940)

  **Форма вызова [`glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L4940):**

  ```lm2
  image\gpu\sdl\glTexCoord3bOES(input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5390) · [LMX adapter: image.lm2:4933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4933)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_354466c2d4283774).

  <a id="reading-method-capi_354466c2d4283774"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46800)

  **Форма вызова [`glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46800):**

  ```lm2
  image\gpu\sdl\glTexCoord3bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5391) · [LMX adapter: image.lm2:46785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee9fd2638ec075e3).

  <a id="reading-method-capi_ee9fd2638ec075e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L5259)

  **Форма вызова [`glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L5259):**

  ```lm2
  image\gpu\sdl\glTexCoord3d(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1085) · [LMX adapter: image.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5249) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c5ed0081a214e4e).

  <a id="reading-method-capi_6c5ed0081a214e4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L47094)

  **Форма вызова [`glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L47094):**

  ```lm2
  image\gpu\sdl\glTexCoord3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1105) · [LMX adapter: image.lm2:47040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47040) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32f553076ab66b95).

  <a id="reading-method-capi_32f553076ab66b95"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L7186)

  **Форма вызова [`glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L7186):**

  ```lm2
  image\gpu\sdl\glTexCoord3f(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1086) · [LMX adapter: image.lm2:7176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7176) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3ae6fb3221cb07f).

  <a id="reading-method-capi_f3ae6fb3221cb07f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L47547)

  **Форма вызова [`glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L47547):**

  ```lm2
  image\gpu\sdl\glTexCoord3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1106) · [LMX adapter: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47493) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6848dd4985aeeaa).

  <a id="reading-method-capi_a6848dd4985aeeaa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L7555)

  **Форма вызова [`glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L7555):**

  ```lm2
  image\gpu\sdl\glTexCoord3hNV(input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10601) · [LMX adapter: image.lm2:7548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29b1d945d285e5dd).

  <a id="reading-method-capi_29b1d945d285e5dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47629)

  **Форма вызова [`glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47629):**

  ```lm2
  image\gpu\sdl\glTexCoord3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10602) · [LMX adapter: image.lm2:47594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7ac431143aa1f0c).

  <a id="reading-method-capi_f7ac431143aa1f0c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7952)

  **Форма вызова [`glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7952):**

  ```lm2
  image\gpu\sdl\glTexCoord3i(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1087) · [LMX adapter: image.lm2:7942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7942) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c4efa9f694dff25).

  <a id="reading-method-capi_3c4efa9f694dff25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L47802)

  **Форма вызова [`glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L47802):**

  ```lm2
  image\gpu\sdl\glTexCoord3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1107) · [LMX adapter: image.lm2:47748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47748) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f16a4d7a8be60638).

  <a id="reading-method-capi_f16a4d7a8be60638"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L8252)

  **Форма вызова [`glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L8252):**

  ```lm2
  image\gpu\sdl\glTexCoord3s(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1088) · [LMX adapter: image.lm2:8242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8242) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19348523590a1645).

  <a id="reading-method-capi_19348523590a1645"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L47970)

  **Форма вызова [`glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L47970):**

  ```lm2
  image\gpu\sdl\glTexCoord3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1108) · [LMX adapter: image.lm2:47916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47916) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_081abacb34de6814).

  <a id="reading-method-capi_081abacb34de6814"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L6566)

  **Форма вызова [`glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L6566):**

  ```lm2
  image\gpu\sdl\glTexCoord3xOES(input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5616) · [LMX adapter: image.lm2:6559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad72431690868880).

  <a id="reading-method-capi_ad72431690868880"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47195)

  **Форма вызова [`glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47195):**

  ```lm2
  image\gpu\sdl\glTexCoord3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5617) · [LMX adapter: image.lm2:47146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_182254344440b7b2).

  <a id="reading-method-capi_182254344440b7b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L4952)

  **Форма вызова [`glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L4952):**

  ```lm2
  image\gpu\sdl\glTexCoord4bOES(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5392) · [LMX adapter: image.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4944)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0f1febe07c8d575).

  <a id="reading-method-capi_f0f1febe07c8d575"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46805)

  **Форма вызова [`glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46805):**

  ```lm2
  image\gpu\sdl\glTexCoord4bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5393) · [LMX adapter: image.lm2:46785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdedb01c3279fcae).

  <a id="reading-method-capi_cdedb01c3279fcae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L5275)

  **Форма вызова [`glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L5275):**

  ```lm2
  image\gpu\sdl\glTexCoord4d(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1090) · [LMX adapter: image.lm2:5263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5263) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_788e4d9d71d5650d).

  <a id="reading-method-capi_788e4d9d71d5650d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L47100)

  **Форма вызова [`glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L47100):**

  ```lm2
  image\gpu\sdl\glTexCoord4dv(input_v)
  ```

  Источник: [SDL_opengl.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1110) · [LMX adapter: image.lm2:47040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47040) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bfb6411866442f9).

  <a id="reading-method-capi_7bfb6411866442f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L7218)

  **Форма вызова [`glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L7218):**

  ```lm2
  image\gpu\sdl\glTexCoord4f(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1091) · [LMX adapter: image.lm2:7206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7206) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5df7e811300eda7).

  <a id="reading-method-capi_f5df7e811300eda7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7105)

  **Форма вызова [`glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7105):**

  ```lm2
  image\gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fSUN(input_s input_t input_p input_q input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:13177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13177) · [LMX adapter: image.lm2:7086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7086) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7938fe1e00f1913f).

  <a id="reading-method-capi_7938fe1e00f1913f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47360)

  **Форма вызова [`glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47360):**

  ```lm2
  image\gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fvSUN(input_tc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13178) · [LMX adapter: image.lm2:47344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c84b349ac7bcf92).

  <a id="reading-method-capi_4c84b349ac7bcf92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7172)

  **Форма вызова [`glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7172):**

  ```lm2
  image\gpu\sdl\glTexCoord4fVertex4fSUN(input_s input_t input_p input_q input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:13167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13167) · [LMX adapter: image.lm2:7160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7160) · [gl.xml:24292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_066e07a6379561ab).

  <a id="reading-method-capi_066e07a6379561ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47398)

  **Форма вызова [`glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47398):**

  ```lm2
  image\gpu\sdl\glTexCoord4fVertex4fvSUN(input_tc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13168) · [LMX adapter: image.lm2:47386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47386) · [gl.xml:24303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1172e46b79b62729).

  <a id="reading-method-capi_1172e46b79b62729"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L47553)

  **Форма вызова [`glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L47553):**

  ```lm2
  image\gpu\sdl\glTexCoord4fv(input_v)
  ```

  Источник: [SDL_opengl.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1111) · [LMX adapter: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47493) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f293756f84c058c).

  <a id="reading-method-capi_2f293756f84c058c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L7567)

  **Форма вызова [`glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L7567):**

  ```lm2
  image\gpu\sdl\glTexCoord4hNV(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10603) · [LMX adapter: image.lm2:7559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71491e66aa5d0a58).

  <a id="reading-method-capi_71491e66aa5d0a58"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47634)

  **Форма вызова [`glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47634):**

  ```lm2
  image\gpu\sdl\glTexCoord4hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10604) · [LMX adapter: image.lm2:47594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_764e3cb1bd87677f).

  <a id="reading-method-capi_764e3cb1bd87677f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7968)

  **Форма вызова [`glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7968):**

  ```lm2
  image\gpu\sdl\glTexCoord4i(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1092) · [LMX adapter: image.lm2:7956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7956) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b781ada12008e91).

  <a id="reading-method-capi_3b781ada12008e91"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L47808)

  **Форма вызова [`glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L47808):**

  ```lm2
  image\gpu\sdl\glTexCoord4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1112) · [LMX adapter: image.lm2:47748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47748) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32effadda6f6bf87).

  <a id="reading-method-capi_32effadda6f6bf87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L8268)

  **Форма вызова [`glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L8268):**

  ```lm2
  image\gpu\sdl\glTexCoord4s(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1093) · [LMX adapter: image.lm2:8256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8256) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e73931b6d5cbb44).

  <a id="reading-method-capi_4e73931b6d5cbb44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L47976)

  **Форма вызова [`glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L47976):**

  ```lm2
  image\gpu\sdl\glTexCoord4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1113) · [LMX adapter: image.lm2:47916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47916) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dc7c1392f79f69f).

  <a id="reading-method-capi_9dc7c1392f79f69f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L6578)

  **Форма вызова [`glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L6578):**

  ```lm2
  image\gpu\sdl\glTexCoord4xOES(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5618) · [LMX adapter: image.lm2:6570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3046765843728de).

  <a id="reading-method-capi_a3046765843728de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47200)

  **Форма вызова [`glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47200):**

  ```lm2
  image\gpu\sdl\glTexCoord4xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5619) · [LMX adapter: image.lm2:47146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b42defe9d3af586).

  <a id="reading-method-capi_3b42defe9d3af586"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26435)

  **Форма вызова [`glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26435):**

  ```lm2
  image\gpu\sdl\glTexCoordFormatNV(input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11922) · [LMX adapter: image.lm2:26412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26412) · [gl.xml:24363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8fddf68fb03fd0e).

  <a id="reading-method-capi_f8fddf68fb03fd0e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L22581)

  **Форма вызова [`glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L22581):**

  ```lm2
  image\gpu\sdl\glTexCoordP1ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1902) · [LMX adapter: image.lm2:22568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22568) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c1e059ecefc75dc).

  <a id="reading-method-capi_7c1e059ecefc75dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L25953)

  **Форма вызова [`glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L25953):**

  ```lm2
  image\gpu\sdl\glTexCoordP1uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1903) · [LMX adapter: image.lm2:25940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5e45a445b615665).

  <a id="reading-method-capi_a5e45a445b615665"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L22587)

  **Форма вызова [`glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L22587):**

  ```lm2
  image\gpu\sdl\glTexCoordP2ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1904) · [LMX adapter: image.lm2:22568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22568) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca097969e67209c6).

  <a id="reading-method-capi_ca097969e67209c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25959)

  **Форма вызова [`glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25959):**

  ```lm2
  image\gpu\sdl\glTexCoordP2uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1905) · [LMX adapter: image.lm2:25940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71d90f370dc98990).

  <a id="reading-method-capi_71d90f370dc98990"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L22593)

  **Форма вызова [`glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L22593):**

  ```lm2
  image\gpu\sdl\glTexCoordP3ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1906) · [LMX adapter: image.lm2:22568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22568) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_557c28dfc1242d80).

  <a id="reading-method-capi_557c28dfc1242d80"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25965)

  **Форма вызова [`glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25965):**

  ```lm2
  image\gpu\sdl\glTexCoordP3uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1907) · [LMX adapter: image.lm2:25940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c1d4ba0ef69ece7).

  <a id="reading-method-capi_3c1d4ba0ef69ece7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L22599)

  **Форма вызова [`glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L22599):**

  ```lm2
  image\gpu\sdl\glTexCoordP4ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1908) · [LMX adapter: image.lm2:22568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22568) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d875dafe8dd0d3).

  <a id="reading-method-capi_52d875dafe8dd0d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25971)

  **Форма вызова [`glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25971):**

  ```lm2
  image\gpu\sdl\glTexCoordP4uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1909) · [LMX adapter: image.lm2:25940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_462a6dd39a7e732c).

  <a id="reading-method-capi_462a6dd39a7e732c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L26565)

  **Форма вызова [`glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L26565):**

  ```lm2
  image\gpu\sdl\glTexCoordPointer(input_size input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1175) · [LMX adapter: image.lm2:26538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26538) · [glTexCoordPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoordPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54f3ac2561559cf1).

  <a id="reading-method-capi_54f3ac2561559cf1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26468)

  **Форма вызова [`glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26468):**

  ```lm2
  image\gpu\sdl\glTexCoordPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9083) · [LMX adapter: image.lm2:26447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26447) · [gl.xml:24416](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_294568361e48371b).

  <a id="reading-method-capi_294568361e48371b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26398)

  **Форма вызова [`glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26398):**

  ```lm2
  image\gpu\sdl\glTexCoordPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9526) · [LMX adapter: image.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26367) · [gl.xml:24424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24424)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2047797bb87904d6).

  <a id="reading-method-capi_2047797bb87904d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26598)

  **Форма вызова [`glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26598):**

  ```lm2
  image\gpu\sdl\glTexCoordPointervINTEL(input_size input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9609) · [LMX adapter: image.lm2:26582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9927166e6c172651).

  <a id="reading-method-capi_9927166e6c172651"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-settings"></a>
### Параметры цвета, чтения и окружения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `textures`, `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `alpha`, `red`, `green`, `blue` | Коэффициенты цветовой модуляции текстуры. |
| `mode`, `face` | Режим смешивания/масштабирования или выбираемая грань/режим текстурного окружения. |
| `n`, `priorities`, `points` | Число текстур и их приоритеты, таблица цветов/контрольных точек либо отладочное имя текстуры. |

- [`image\gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12946)

  **Форма вызова [`glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12946):**

  ```lm2
  image\gpu\sdl\glMultiTexEnvfEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7394) · [LMX adapter: image.lm2:12937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12937) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_693cbc107edb33c6).

  <a id="reading-method-capi_693cbc107edb33c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13692)

  **Форма вызова [`glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13692):**

  ```lm2
  image\gpu\sdl\glMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7395) · [LMX adapter: image.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f581126dfe74ae3).

  <a id="reading-method-capi_9f581126dfe74ae3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12981)

  **Форма вызова [`glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12981):**

  ```lm2
  image\gpu\sdl\glMultiTexEnviEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7396) · [LMX adapter: image.lm2:12972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12972) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f871c26c99ae455).

  <a id="reading-method-capi_9f871c26c99ae455"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13727)

  **Форма вызова [`glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13727):**

  ```lm2
  image\gpu\sdl\glMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7397) · [LMX adapter: image.lm2:13718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6225074f9acdcb18).

  <a id="reading-method-capi_6225074f9acdcb18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L29624)

  **Форма вызова [`glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L29624):**

  ```lm2
  image\gpu\sdl\glPrioritizeTextures(input_n input_textures input_priorities)
  ```

  Источник: [SDL_opengl.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1352) · [LMX adapter: image.lm2:29614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29614) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_419a705cf2fa5b2c).

  <a id="reading-method-capi_419a705cf2fa5b2c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29610)

  **Форма вызова [`glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29610):**

  ```lm2
  image\gpu\sdl\glPrioritizeTexturesEXT(input_n input_textures input_priorities)
  ```

  Источник: [SDL_opengl_glext.h:8865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8865) · [LMX adapter: image.lm2:29600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29600) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3737182e00aa17b6).

  <a id="reading-method-capi_3737182e00aa17b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L29638)

  **Форма вызова [`glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L29638):**

  ```lm2
  image\gpu\sdl\glPrioritizeTexturesxOES(input_n input_textures input_priorities)
  ```

  Источник: [SDL_opengl_glext.h:5603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5603) · [LMX adapter: image.lm2:29629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29629) · [gl.xml:20654](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_defd266a66d437c9).

  <a id="reading-method-capi_defd266a66d437c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21920)

  **Форма вызова [`glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21920):**

  ```lm2
  image\gpu\sdl\glSharpenTexFuncSGIS(input_target input_n input_points)
  ```

  Источник: [SDL_opengl_glext.h:12481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12481) · [LMX adapter: image.lm2:21904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21904) · [gl.xml:23523](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23523)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3faef8b2329dec4).

  <a id="reading-method-capi_c3faef8b2329dec4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13932)

  **Форма вызова [`glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13932):**

  ```lm2
  image\gpu\sdl\glTexEnvf(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1298) · [LMX adapter: image.lm2:13919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13919) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63a85b311b951b11).

  <a id="reading-method-capi_63a85b311b951b11"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17074)

  **Форма вызова [`glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17074):**

  ```lm2
  image\gpu\sdl\glTexEnvfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1301) · [LMX adapter: image.lm2:17042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17042) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1fd513832531a59).

  <a id="reading-method-capi_f1fd513832531a59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14108)

  **Форма вызова [`glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14108):**

  ```lm2
  image\gpu\sdl\glTexEnvi(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1299) · [LMX adapter: image.lm2:14095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14095) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d9b21bad33feb61).

  <a id="reading-method-capi_1d9b21bad33feb61"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17275)

  **Форма вызова [`glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17275):**

  ```lm2
  image\gpu\sdl\glTexEnviv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1302) · [LMX adapter: image.lm2:17243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17243) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dfbb02deaddcbe8).

  <a id="reading-method-capi_9dfbb02deaddcbe8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13820)

  **Форма вызова [`glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13820):**

  ```lm2
  image\gpu\sdl\glTexEnvxOES(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5555) · [LMX adapter: image.lm2:13805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13805) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4c10751d1472199).

  <a id="reading-method-capi_f4c10751d1472199"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16899)

  **Форма вызова [`glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16899):**

  ```lm2
  image\gpu\sdl\glTexEnvxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5556) · [LMX adapter: image.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fd8b432dd08312e).

  <a id="reading-method-capi_4fd8b432dd08312e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L4808)

  **Форма вызова [`glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L4808):**

  ```lm2
  image\gpu\sdl\glTextureColorMaskSGIS(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:12516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12516) · [LMX adapter: image.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9afd767ce62d8e5).

  <a id="reading-method-capi_c9afd767ce62d8e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5947)

  **Форма вызова [`glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5947):**

  ```lm2
  image\gpu\sdl\glTextureLightEXT(input_pname)
  ```

  <a id="worked-capi_12b1b289fce08536"></a>
  **Пример на LMX · `glTextureLightEXT`**

  Посчитаем вызовы `glTextureLightEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTextureLightEXT(pname)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:8036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8036) · [LMX adapter: image.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5942)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12b1b289fce08536).

  <a id="reading-method-capi_12b1b289fce08536"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5553)

  **Форма вызова [`glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5553):**

  ```lm2
  image\gpu\sdl\glTextureMaterialEXT(input_face input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8037) · [LMX adapter: image.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5535) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d94da8ff031de45).

  <a id="reading-method-capi_6d94da8ff031de45"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L5784)

  **Форма вызова [`glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L5784):**

  ```lm2
  image\gpu\sdl\glTextureNormalEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8875) · [LMX adapter: image.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5728) · [gl.xml:25292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6783ae0d122eb03).

  <a id="reading-method-capi_e6783ae0d122eb03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `buffer`, `memory`, `offset`, `size` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Область sparse-текстуры и признак выделения либо освобождения её страниц. |

- [`image\gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23358)

  **Форма вызова [`glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23358):**

  ```lm2
  image\gpu\sdl\glTexAttachMemoryNV(input_target input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10673) · [LMX adapter: image.lm2:23342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23342) · [gl.xml:23859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e00e40b61d67390).

  <a id="reading-method-capi_4e00e40b61d67390"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L15344)

  **Форма вызова [`glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L15344):**

  ```lm2
  image\gpu\sdl\glTexBuffer(input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_ae6da99d240e383e"></a>
  **Пример на LMX · `glTexBuffer`**

  Посчитаем вызовы `glTexBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexBuffer(target internalformat buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1667) · [LMX adapter: image.lm2:15335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15335) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae6da99d240e383e).

  <a id="reading-method-capi_ae6da99d240e383e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L15352)

  **Форма вызова [`glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L15352):**

  ```lm2
  image\gpu\sdl\glTexBufferARB(input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4641) · [LMX adapter: image.lm2:15335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15335) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99be46fab6a9f73f).

  <a id="reading-method-capi_99be46fab6a9f73f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15360)

  **Форма вызова [`glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15360):**

  ```lm2
  image\gpu\sdl\glTexBufferEXT(input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:8676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8676) · [LMX adapter: image.lm2:15335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15335) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbcf3fcd52458039).

  <a id="reading-method-capi_bbcf3fcd52458039"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L15373)

  **Форма вызова [`glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L15373):**

  ```lm2
  image\gpu\sdl\glTexBufferOES(input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengles2_gl2ext.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-640) · [LMX adapter: image.lm2:15364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15364) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2464cf8570a31a38).

  <a id="reading-method-capi_2464cf8570a31a38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L15680)

  **Форма вызова [`glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L15680):**

  ```lm2
  image\gpu\sdl\glTexBufferRange(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2792) · [LMX adapter: image.lm2:15667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15667) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83d8327f0b6f2f38).

  <a id="reading-method-capi_83d8327f0b6f2f38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L15697)

  **Форма вызова [`glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L15697):**

  ```lm2
  image\gpu\sdl\glTexBufferRangeEXT(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2144) · [LMX adapter: image.lm2:15684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15684) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3230678b8f666c59).

  <a id="reading-method-capi_3230678b8f666c59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L15707)

  **Форма вызова [`glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L15707):**

  ```lm2
  image\gpu\sdl\glTexBufferRangeOES(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-641) · [LMX adapter: image.lm2:15684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15684) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e67d38843023f644).

  <a id="reading-method-capi_e67d38843023f644"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L19306)

  **Форма вызова [`glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L19306):**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Источник: [SDL_opengl_glext.h:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4595) · [LMX adapter: image.lm2:19290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19290) · [gl.xml:24721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6890ea4727e780fc).

  <a id="reading-method-capi_6890ea4727e780fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L19326)

  **Форма вызова [`glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L19326):**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2037) · [LMX adapter: image.lm2:19310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19310) · [gl.xml:24733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49f8d142de4b5cde).

  <a id="reading-method-capi_49f8d142de4b5cde"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L19222)

  **Форма вызова [`glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L19222):**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentMemNV(input_target input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Источник: [SDL_opengl_glext.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10688) · [LMX adapter: image.lm2:19201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19201) · [gl.xml:24746](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e9a56e84e3d284d).

  <a id="reading-method-capi_6e9a56e84e3d284d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41494)

  **Форма вызова [`glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41494):**

  ```lm2
  image\gpu\sdl\glTextureAttachMemoryNV(input_texture input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:10675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10675) · [LMX adapter: image.lm2:41486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41486) · [gl.xml:25138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a08cae8686404cd).

  <a id="reading-method-capi_1a08cae8686404cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32643)

  **Форма вызова [`glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32643):**

  ```lm2
  image\gpu\sdl\glTextureBuffer(input_texture input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3062) · [LMX adapter: image.lm2:32634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32634) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a352a1e41192642).

  <a id="reading-method-capi_5a352a1e41192642"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31148)

  **Форма вызова [`glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31148):**

  ```lm2
  image\gpu\sdl\glTextureBufferEXT(input_texture input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:7489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7489) · [LMX adapter: image.lm2:31138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31138) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb605ad52aaeabd2).

  <a id="reading-method-capi_cb605ad52aaeabd2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L32889)

  **Форма вызова [`glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L32889):**

  ```lm2
  image\gpu\sdl\glTextureBufferRange(input_texture input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3063) · [LMX adapter: image.lm2:32876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1456d801956b84ac).

  <a id="reading-method-capi_1456d801956b84ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L31211)

  **Форма вызова [`glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L31211):**

  ```lm2
  image\gpu\sdl\glTextureBufferRangeEXT(input_texture input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:7595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7595) · [LMX adapter: image.lm2:31197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31197) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_489bab85539d7e00).

  <a id="reading-method-capi_489bab85539d7e00"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L36521)

  **Форма вызова [`glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L36521):**

  ```lm2
  image\gpu\sdl\glTexturePageCommitmentEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Источник: [SDL_opengl_glext.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7608) · [LMX adapter: image.lm2:36505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36505) · [gl.xml:25296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19ed3d408d666f76).

  <a id="reading-method-capi_19ed3d408d666f76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L36463)

  **Форма вызова [`glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L36463):**

  ```lm2
  image\gpu\sdl\glTexturePageCommitmentMemNV(input_texture input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Источник: [SDL_opengl_glext.h:10690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10690) · [LMX adapter: image.lm2:36442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36442) · [gl.xml:25308](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_722b73f83dc1b240).

  <a id="reading-method-capi_722b73f83dc1b240"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ref`, `target` | Входные изображения одинакового размера: GL_R8 либо EGLImage с плоскостью яркости. Размеры кратны размеру блока поиска движения. |
| `output` | Текстура GL_RGBA16F с одним текселем на блок поиска. Каналы R/G получают смещение по X/Y в пикселях. |
| `mask` | Текстура GL_R8UI того же размера, что output. Ноль исключает соответствующий блок из оценки, ненулевой тексель включает его. |

- [`image\gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9578)

  **Форма вызова [`glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9578):**

  ```lm2
  image\gpu\sdl\glTexEstimateMotionQCOM(input_ref input_target input_output)
  ```

  <a id="worked-capi_49592a9b0a733a34"></a>
  **Пример на LMX · `glTexEstimateMotionQCOM`**

  Посчитаем вызовы `glTexEstimateMotionQCOM` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexEstimateMotionQCOM(ref target output)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengles2_gl2ext.h:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3910) · [LMX adapter: image.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9571) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49592a9b0a733a34).

  <a id="reading-method-capi_49592a9b0a733a34"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9567)

  **Форма вызова [`glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9567):**

  ```lm2
  image\gpu\sdl\glTexEstimateMotionRegionsQCOM(input_ref input_target input_output input_mask)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3911) · [LMX adapter: image.lm2:9559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9559) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6974420eb79a3525).

  <a id="reading-method-capi_6974420eb79a3525"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `u`, `v` | Две текстурные координаты текущей вершины. Метод выбора матрицы текстуры аргументов не принимает. |

- [`image\gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L54355)

  эти function устанавливают только внутренний «текущий texcoord/цвет/размер точки» (действителен внутри или снаружи начала/конца)

  **Форма вызова [`sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L54355):**

  ```lm2
  image\gpu\sokol\sgl_t2f(input_u input_v)
  ```

  <a id="worked-capi_73998d482e47d47d"></a>
  **Пример на LMX · `sgl_t2f`**

  Посчитаем вызовы `sgl_t2f` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_t2f(u v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4117) · [LMX adapter: image.lm2:54348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54348)

  Источник: [sokol_gl.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-897) · [LMX adapter: image.lm2:54348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54348) · [sokol_gl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-898) · [LMX adapter: image.lm2:54348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_73998d482e47d47d).

  <a id="reading-method-capi_73998d482e47d47d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
