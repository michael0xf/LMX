# Текстуры, изображения и sampler — 2

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image.gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L12851)

  **Форма вызова [`glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L12851):**

  ```lm2
  image.gpu\sdl\glMultiTexGendEXT(input_texunit input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7398) · [LMX adapter: image.lm2:12842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12842) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c63ab15163a24fba).

  <a id="reading-method-capi_c63ab15163a24fba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13650)

  **Форма вызова [`glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13650):**

  ```lm2
  image.gpu\sdl\glMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7399) · [LMX adapter: image.lm2:13641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13641) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7244cbc317750260).

  <a id="reading-method-capi_7244cbc317750260"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12932)

  **Форма вызова [`glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12932):**

  ```lm2
  image.gpu\sdl\glMultiTexGenfEXT(input_texunit input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7400) · [LMX adapter: image.lm2:12923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12923) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b44de040feef8824).

  <a id="reading-method-capi_b44de040feef8824"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13678)

  **Форма вызова [`glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13678):**

  ```lm2
  image.gpu\sdl\glMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7401) · [LMX adapter: image.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13669) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3791ea1fca9d4a0).

  <a id="reading-method-capi_c3791ea1fca9d4a0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12967)

  **Форма вызова [`glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12967):**

  ```lm2
  image.gpu\sdl\glMultiTexGeniEXT(input_texunit input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7402) · [LMX adapter: image.lm2:12958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12958) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f61983999ad280).

  <a id="reading-method-capi_95f61983999ad280"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13713)

  **Форма вызова [`glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13713):**

  ```lm2
  image.gpu\sdl\glMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7403) · [LMX adapter: image.lm2:13704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13704) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_974f320a8004b1c9).

  <a id="reading-method-capi_974f320a8004b1c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L14798)

  **Форма вызова [`glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L14798):**

  ```lm2
  image.gpu\sdl\glPathTexGenNV(input_texCoordSet input_genMode input_components input_coeffs)
  ```

  Источник: [SDL_opengl_glext.h:11104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11104) · [LMX adapter: image.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14787) · [gl.xml:20189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b37d5519c728229).

  <a id="reading-method-capi_8b37d5519c728229"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17630)

  **Форма вызова [`glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17630):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameterfSGIS(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12439) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2e773af9e26a3fa).

  <a id="reading-method-capi_a2e773af9e26a3fa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25263)

  **Форма вызова [`glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25263):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12440) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45daa90bef597209).

  <a id="reading-method-capi_45daa90bef597209"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L18138)

  **Форма вызова [`glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L18138):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameteriSGIS(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12437) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8acf0d2200a24188).

  <a id="reading-method-capi_8acf0d2200a24188"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L25511)

  **Форма вызова [`glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L25511):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12438) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c438901a103f84e).

  <a id="reading-method-capi_6c438901a103f84e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L5763)

  **Форма вызова [`glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L5763):**

  ```lm2
  image.gpu\sdl\glPixelTexGenSGIX(input_mode)
  ```

  <a id="worked-capi_b14e160e54998478"></a>
  **Пример на LMX · `glPixelTexGenSGIX`**

  Посчитаем вызовы `glPixelTexGenSGIX` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPixelTexGenSGIX(mode)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:12799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12799) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5727) · [gl.xml:20276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b14e160e54998478).

  <a id="reading-method-capi_b14e160e54998478"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L12837)

  Наложение texture

  **Форма вызова [`glTexGend`](../../docs/core_catalog/bindings/image.lm2#L12837):**

  ```lm2
  image.gpu\sdl\glTexGend(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1281) · [LMX adapter: image.lm2:12826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12826) · [SDL_opengl.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1285) · [LMX adapter: image.lm2:12826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12826)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0388f95fc06316f3).

  <a id="reading-method-capi_0388f95fc06316f3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16842)

  **Форма вызова [`glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16842):**

  ```lm2
  image.gpu\sdl\glTexGendv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1289) · [LMX adapter: image.lm2:16830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16830) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_75496b4e89e4486b).

  <a id="reading-method-capi_75496b4e89e4486b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13841)

  **Форма вызова [`glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13841):**

  ```lm2
  image.gpu\sdl\glTexGenf(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1286) · [LMX adapter: image.lm2:13831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13831) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b4fe086452c27ff).

  <a id="reading-method-capi_2b4fe086452c27ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16922)

  **Форма вызова [`glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16922):**

  ```lm2
  image.gpu\sdl\glTexGenfv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1290) · [LMX adapter: image.lm2:16910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16910) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7c3c0e9bbde3aee).

  <a id="reading-method-capi_f7c3c0e9bbde3aee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13996)

  **Форма вызова [`glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13996):**

  ```lm2
  image.gpu\sdl\glTexGeni(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1287) · [LMX adapter: image.lm2:13986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13986) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b09cdf96ae32cd1a).

  <a id="reading-method-capi_b09cdf96ae32cd1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17105)

  **Форма вызова [`glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17105):**

  ```lm2
  image.gpu\sdl\glTexGeniv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1291) · [LMX adapter: image.lm2:17093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17093) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_384b078209f79a33).

  <a id="reading-method-capi_384b078209f79a33"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L13769)

  **Форма вызова [`glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L13769):**

  ```lm2
  image.gpu\sdl\glTexGenxOES(input_coord input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5620) · [LMX adapter: image.lm2:13761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13761) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68a3b2ecc3094e7b).

  <a id="reading-method-capi_68a3b2ecc3094e7b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16855)

  **Форма вызова [`glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16855):**

  ```lm2
  image.gpu\sdl\glTexGenxvOES(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5621) · [LMX adapter: image.lm2:16847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16847) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd9382f3c2ddfd83).

  <a id="reading-method-capi_bd9382f3c2ddfd83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21619)

  **Форма вызова [`glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21619):**

  ```lm2
  image.gpu\sdl\glTexImage2DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11541) · [LMX adapter: image.lm2:21603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21603) · [gl.xml:24632](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58b748f8d48f78a4).

  <a id="reading-method-capi_58b748f8d48f78a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21641)

  **Форма вызова [`glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21641):**

  ```lm2
  image.gpu\sdl\glTexImage3DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11542) · [LMX adapter: image.lm2:21624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21624) · [gl.xml:24682](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24682)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf063216633242df).

  <a id="reading-method-capi_bf063216633242df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L20769)

  **Форма вызова [`glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L20769):**

  ```lm2
  image.gpu\sdl\glTexStorage1D(input_target input_levels input_internalformat input_width)
  ```

  Источник: [SDL_opengl_glext.h:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2455) · [LMX adapter: image.lm2:20757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20757) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faddc368fc63d651).

  <a id="reading-method-capi_faddc368fc63d651"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20778)

  **Форма вызова [`glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20778):**

  ```lm2
  image.gpu\sdl\glTexStorage1DEXT(input_target input_levels input_internalformat input_width)
  ```

  Источник: [SDL_opengl_glext.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8971) · [LMX adapter: image.lm2:20757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20757) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ddb855d97e31270).

  <a id="reading-method-capi_9ddb855d97e31270"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L20797)

  **Форма вызова [`glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L20797):**

  ```lm2
  image.gpu\sdl\glTexStorage2D(input_target input_levels input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2456) · [LMX adapter: image.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20783) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d32397b3c2ae333).

  <a id="reading-method-capi_5d32397b3c2ae333"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20808)

  **Форма вызова [`glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20808):**

  ```lm2
  image.gpu\sdl\glTexStorage2DEXT(input_target input_levels input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:8972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8972) · [LMX adapter: image.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20783) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1cf73ef094ad6bf).

  <a id="reading-method-capi_a1cf73ef094ad6bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20915)

  **Форма вызова [`glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20915):**

  ```lm2
  image.gpu\sdl\glTexStorage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2793) · [LMX adapter: image.lm2:20884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20884) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac9712e959dae167).

  <a id="reading-method-capi_ac9712e959dae167"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L20959)

  **Форма вызова [`glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L20959):**

  ```lm2
  image.gpu\sdl\glTexStorage3D(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2457) · [LMX adapter: image.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20944) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44be42a31a062dae).

  <a id="reading-method-capi_44be42a31a062dae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20971)

  **Форма вызова [`glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20971):**

  ```lm2
  image.gpu\sdl\glTexStorage3DEXT(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:8973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8973) · [LMX adapter: image.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20944) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d4db3346bf801bf).

  <a id="reading-method-capi_9d4db3346bf801bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21031)

  **Форма вызова [`glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21031):**

  ```lm2
  image.gpu\sdl\glTexStorage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2794) · [LMX adapter: image.lm2:20998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20998) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92d10290d32f271e).

  <a id="reading-method-capi_92d10290d32f271e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L20994)

  **Форма вызова [`glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L20994):**

  ```lm2
  image.gpu\sdl\glTexStorage3DMultisampleOES(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengles2_gl2ext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-718) · [LMX adapter: image.lm2:20976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20976) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_283cef5115614ba6).

  <a id="reading-method-capi_283cef5115614ba6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21138)

  **Форма вызова [`glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21138):**

  ```lm2
  image.gpu\sdl\glTexStorageAttribs2DEXT(input_target input_levels input_internalformat input_width input_height input_attrib_list)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2320) · [LMX adapter: image.lm2:21124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21124) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f55b95eee4e2f53).

  <a id="reading-method-capi_5f55b95eee4e2f53"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21098)

  **Форма вызова [`glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21098):**

  ```lm2
  image.gpu\sdl\glTexStorageAttribs3DEXT(input_target input_levels input_internalformat input_width input_height input_depth input_attrib_list)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2321) · [LMX adapter: image.lm2:21083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21083) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faf573d434c0eadf).

  <a id="reading-method-capi_faf573d434c0eadf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21158)

  **Форма вызова [`glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21158):**

  ```lm2
  image.gpu\sdl\glTexStorageMem1DEXT(input_target input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8091) · [LMX adapter: image.lm2:21143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21143) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_722c89f00d71be5f).

  <a id="reading-method-capi_722c89f00d71be5f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21119)

  **Форма вызова [`glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21119):**

  ```lm2
  image.gpu\sdl\glTexStorageMem2DEXT(input_target input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8081) · [LMX adapter: image.lm2:21103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21103) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f588ffdd0d2652d8).

  <a id="reading-method-capi_f588ffdd0d2652d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20939)

  **Форма вызова [`glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20939):**

  ```lm2
  image.gpu\sdl\glTexStorageMem2DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8082) · [LMX adapter: image.lm2:20920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20920) · [gl.xml:24979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dce880dc213416cc).

  <a id="reading-method-capi_dce880dc213416cc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21078)

  **Форма вызова [`glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21078):**

  ```lm2
  image.gpu\sdl\glTexStorageMem3DEXT(input_target input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8083) · [LMX adapter: image.lm2:21061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3d25f08de6f8e0a).

  <a id="reading-method-capi_d3d25f08de6f8e0a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L21056)

  **Форма вызова [`glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L21056):**

  ```lm2
  image.gpu\sdl\glTexStorageMem3DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8084) · [LMX adapter: image.lm2:21036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21036) · [gl.xml:25001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25001)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0309ce1bc13edda).

  <a id="reading-method-capi_b0309ce1bc13edda"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L15213)

  **Форма вызова [`glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L15213):**

  ```lm2
  image.gpu\sdl\glTexStorageSparseAMD(input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Источник: [SDL_opengl_glext.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6054) · [LMX adapter: image.lm2:15200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15200) · [gl.xml:25013](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fc095b63fedaa27).

  <a id="reading-method-capi_9fc095b63fedaa27"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32494)

  **Форма вызова [`glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32494):**

  ```lm2
  image.gpu\sdl\glTextureImage2DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11545) · [LMX adapter: image.lm2:32476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32476) · [gl.xml:25225](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3f837d57b56573e).

  <a id="reading-method-capi_d3f837d57b56573e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32518)

  **Форма вызова [`glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32518):**

  ```lm2
  image.gpu\sdl\glTextureImage3DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11546) · [LMX adapter: image.lm2:32499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32499) · [gl.xml:25260](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25260)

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

- [`image.gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14640)

  **Форма вызова [`glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14640):**

  ```lm2
  image.gpu\sdl\glMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7413) · [LMX adapter: image.lm2:14622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14622) · [gl.xml:19049](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19049)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_821a9b7945eb8af9).

  <a id="reading-method-capi_821a9b7945eb8af9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14709)

  **Форма вызова [`glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14709):**

  ```lm2
  image.gpu\sdl\glMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7414) · [LMX adapter: image.lm2:14690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14690) · [gl.xml:19061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f479e23b3bb804e2).

  <a id="reading-method-capi_f479e23b3bb804e2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14734)

  **Форма вызова [`glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14734):**

  ```lm2
  image.gpu\sdl\glMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7426) · [LMX adapter: image.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14714) · [gl.xml:19074](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19074)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4800a2165706868).

  <a id="reading-method-capi_a4800a2165706868"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14595)

  **Форма вызова [`glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14595):**

  ```lm2
  image.gpu\sdl\glMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7415) · [LMX adapter: image.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_101baf37d80c6e6d).

  <a id="reading-method-capi_101baf37d80c6e6d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14471)

  **Форма вызова [`glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14471):**

  ```lm2
  image.gpu\sdl\glMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7416) · [LMX adapter: image.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14453) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3328a1a97c40095d).

  <a id="reading-method-capi_3328a1a97c40095d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14448)

  **Форма вызова [`glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14448):**

  ```lm2
  image.gpu\sdl\glMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7427) · [LMX adapter: image.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14428) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a88c698ca4696f6).

  <a id="reading-method-capi_9a88c698ca4696f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30059)

  **Форма вызова [`glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30059):**

  ```lm2
  image.gpu\sdl\glMulticastCopyImageSubDataNV(input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Источник: [SDL_opengl_glext.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10450) · [LMX adapter: image.lm2:30030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30030) · [gl.xml:19213](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e32448a2e77ed87).

  <a id="reading-method-capi_5e32448a2e77ed87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19773)

  **Форма вызова [`glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19773):**

  ```lm2
  image.gpu\sdl\glTexImage1D(input_target input_level input_internalFormat input_width input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1327) · [LMX adapter: image.lm2:19745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19745) · [glTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b66b4a440db24d14).

  <a id="reading-method-capi_b66b4a440db24d14"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19813)

  **Форма вызова [`glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19813):**

  ```lm2
  image.gpu\sdl\glTexImage2D(input_target input_level input_internalFormat input_width input_height input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1333) · [LMX adapter: image.lm2:19778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19778) · [glTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8ace0ef2dad245c).

  <a id="reading-method-capi_b8ace0ef2dad245c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20902)

  **Форма вызова [`glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20902):**

  ```lm2
  image.gpu\sdl\glTexImage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  <a id="worked-capi_860f1a48a61d1965"></a>
  **Пример на LMX · `glTexImage2DMultisample`**

  Посчитаем вызовы `glTexImage2DMultisample` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexImage2DMultisample(target samples internalformat width height fixedsamplelocations)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1784) · [LMX adapter: image.lm2:20884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20884) · [glTexImage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_860f1a48a61d1965).

  <a id="reading-method-capi_860f1a48a61d1965"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19852)

  **Форма вызова [`glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19852):**

  ```lm2
  image.gpu\sdl\glTexImage3D(input_target input_level input_internalFormat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2237) · [LMX adapter: image.lm2:19818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19818) · [glTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e82f5e769e7b1b19).

  <a id="reading-method-capi_e82f5e769e7b1b19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18670)

  **Форма вызова [`glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18670):**

  ```lm2
  image.gpu\sdl\glTexImage3DEXT(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8646) · [LMX adapter: image.lm2:18650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18650) · [gl.xml:24657](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_163eb90a7f8d3ec1).

  <a id="reading-method-capi_163eb90a7f8d3ec1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21017)

  **Форма вызова [`glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21017):**

  ```lm2
  image.gpu\sdl\glTexImage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1785) · [LMX adapter: image.lm2:20998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20998) · [glTexImage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_537480a7ab5693cf).

  <a id="reading-method-capi_537480a7ab5693cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18646)

  **Форма вызова [`glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18646):**

  ```lm2
  image.gpu\sdl\glTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengles2_gl2ext.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-588) · [LMX adapter: image.lm2:18626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18626) · [gl.xml:24693](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24693)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90797a9e3a276404).

  <a id="reading-method-capi_90797a9e3a276404"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L18779)

  **Форма вызова [`glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L18779):**

  ```lm2
  image.gpu\sdl\glTexImage4DSGIS(input_target input_level input_internalformat input_width input_height input_depth input_size4d input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:12501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12501) · [LMX adapter: image.lm2:18758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18758) · [gl.xml:24706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24706)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_528b8910a4af19ff).

  <a id="reading-method-capi_528b8910a4af19ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19692)

  **Форма вызова [`glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19692):**

  ```lm2
  image.gpu\sdl\glTexSubImage1D(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1363) · [LMX adapter: image.lm2:19669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19669) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f3a4e2c3bc85787).

  <a id="reading-method-capi_6f3a4e2c3bc85787"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19664)

  **Форма вызова [`glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19664):**

  ```lm2
  image.gpu\sdl\glTexSubImage1DEXT(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8580) · [LMX adapter: image.lm2:19641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19641) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f24f286d22ced8f1).

  <a id="reading-method-capi_f24f286d22ced8f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19580)

  **Форма вызова [`glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19580):**

  ```lm2
  image.gpu\sdl\glTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1369) · [LMX adapter: image.lm2:19553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19553) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87a39f44bfb6af48).

  <a id="reading-method-capi_87a39f44bfb6af48"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19548)

  **Форма вызова [`glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19548):**

  ```lm2
  image.gpu\sdl\glTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8581) · [LMX adapter: image.lm2:19521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19521) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dcfbe07daa8aa13).

  <a id="reading-method-capi_7dcfbe07daa8aa13"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19412)

  **Форма вызова [`glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19412):**

  ```lm2
  image.gpu\sdl\glTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2244) · [LMX adapter: image.lm2:19385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19385) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35bcdb43c5d83762).

  <a id="reading-method-capi_35bcdb43c5d83762"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19380)

  **Форма вызова [`glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19380):**

  ```lm2
  image.gpu\sdl\glTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:8647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8647) · [LMX adapter: image.lm2:19353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19353) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7175d1a5ddeefc38).

  <a id="reading-method-capi_7175d1a5ddeefc38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19349)

  **Форма вызова [`glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19349):**

  ```lm2
  image.gpu\sdl\glTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengles2_gl2ext.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-589) · [LMX adapter: image.lm2:19330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19330) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c0758fab9381b46).

  <a id="reading-method-capi_3c0758fab9381b46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19247)

  **Форма вызова [`glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19247):**

  ```lm2
  image.gpu\sdl\glTexSubImage4DSGIS(input_target input_level input_xoffset input_yoffset input_zoffset input_woffset input_width input_height input_depth input_size4d input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:12502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12502) · [LMX adapter: image.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19226) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_262ff5b4ff5e27b2).

  <a id="reading-method-capi_262ff5b4ff5e27b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32145)

  **Форма вызова [`glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32145):**

  ```lm2
  image.gpu\sdl\glTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7376) · [LMX adapter: image.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32126) · [gl.xml:25200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_219547696d1fa5ee).

  <a id="reading-method-capi_219547696d1fa5ee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32170)

  **Форма вызова [`glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32170):**

  ```lm2
  image.gpu\sdl\glTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7377) · [LMX adapter: image.lm2:32150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32150) · [gl.xml:25212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_146fa2d5ef3af2dd).

  <a id="reading-method-capi_146fa2d5ef3af2dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32425)

  **Форма вызова [`glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32425):**

  ```lm2
  image.gpu\sdl\glTextureImage2DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11543) · [LMX adapter: image.lm2:32408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32408) · [gl.xml:25236](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04f225492a53dd96).

  <a id="reading-method-capi_04f225492a53dd96"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32196)

  **Форма вызова [`glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32196):**

  ```lm2
  image.gpu\sdl\glTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7389) · [LMX adapter: image.lm2:32175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32175) · [gl.xml:25246](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48fe3480af5b563a).

  <a id="reading-method-capi_48fe3480af5b563a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32448)

  **Форма вызова [`glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32448):**

  ```lm2
  image.gpu\sdl\glTextureImage3DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Источник: [SDL_opengl_glext.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11544) · [LMX adapter: image.lm2:32430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32430) · [gl.xml:25272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25272)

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

- [`image.gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13734)

  **Форма вызова [`glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13734):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7495) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13717) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_428abd86e2e9506c).

  <a id="reading-method-capi_428abd86e2e9506c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13756)

  **Форма вызова [`glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13756):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7496) · [LMX adapter: image.lm2:13747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13747) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6e870b021af95e8).

  <a id="reading-method-capi_d6e870b021af95e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12953)

  **Форма вызова [`glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12953):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterfEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7411) · [LMX adapter: image.lm2:12936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df2c02384ba6e28a).

  <a id="reading-method-capi_df2c02384ba6e28a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13699)

  **Форма вызова [`glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13699):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7412) · [LMX adapter: image.lm2:13682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e0ccf1f64a9d9d2).

  <a id="reading-method-capi_7e0ccf1f64a9d9d2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12988)

  **Форма вызова [`glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12988):**

  ```lm2
  image.gpu\sdl\glMultiTexParameteriEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7409) · [LMX adapter: image.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12971) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_698f8bc2e7226bec).

  <a id="reading-method-capi_698f8bc2e7226bec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13742)

  **Форма вызова [`glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13742):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7410) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13717) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27872552cf3e07b3).

  <a id="reading-method-capi_27872552cf3e07b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34731)

  **Форма вызова [`glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34731):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIiv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1878) · [LMX adapter: image.lm2:34718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34718) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f50c965869993630).

  <a id="reading-method-capi_f50c965869993630"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34759)

  **Форма вызова [`glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34759):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIivEXT(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2117) · [LMX adapter: image.lm2:34746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34746) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acd3a534d6d8fb71).

  <a id="reading-method-capi_acd3a534d6d8fb71"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34770)

  **Форма вызова [`glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34770):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIivOES(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-614) · [LMX adapter: image.lm2:34746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34746) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8488bb975b583f7f).

  <a id="reading-method-capi_8488bb975b583f7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34837)

  **Форма вызова [`glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34837):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIuiv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1879) · [LMX adapter: image.lm2:34824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34824) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f93b76da84b59e4).

  <a id="reading-method-capi_4f93b76da84b59e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34854)

  **Форма вызова [`glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34854):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIuivEXT(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2118) · [LMX adapter: image.lm2:34841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34841) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f8d1ca3d80e6de0).

  <a id="reading-method-capi_6f8d1ca3d80e6de0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34865)

  **Форма вызова [`glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34865):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIuivOES(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-615) · [LMX adapter: image.lm2:34841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34841) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bed35bf6fdcb77b).

  <a id="reading-method-capi_8bed35bf6fdcb77b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L31443)

  **Форма вызова [`glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L31443):**

  ```lm2
  image.gpu\sdl\glSamplerParameterf(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1876) · [LMX adapter: image.lm2:31431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31431) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_010a505b0fc986c2).

  <a id="reading-method-capi_010a505b0fc986c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34656)

  **Форма вызова [`glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34656):**

  ```lm2
  image.gpu\sdl\glSamplerParameterfv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1877) · [LMX adapter: image.lm2:34643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34643) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_224b1491a2392165).

  <a id="reading-method-capi_224b1491a2392165"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L31563)

  **Форма вызова [`glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L31563):**

  ```lm2
  image.gpu\sdl\glSamplerParameteri(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1874) · [LMX adapter: image.lm2:31551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31551) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee8dc88e184560a6).

  <a id="reading-method-capi_ee8dc88e184560a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34742)

  **Форма вызова [`glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34742):**

  ```lm2
  image.gpu\sdl\glSamplerParameteriv(input_sampler input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1875) · [LMX adapter: image.lm2:34718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34718) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76939814d7e4f41f).

  <a id="reading-method-capi_76939814d7e4f41f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L25240)

  **Форма вызова [`glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L25240):**

  ```lm2
  image.gpu\sdl\glTexBumpParameterfvATI(input_pname input_param)
  ```

  <a id="worked-capi_a2402a4595ca6819"></a>
  **Пример на LMX · `glTexBumpParameterfvATI`**

  Посчитаем вызовы `glTexBumpParameterfvATI` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexBumpParameterfvATI(pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6377) · [LMX adapter: image.lm2:25233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2402a4595ca6819).

  <a id="reading-method-capi_a2402a4595ca6819"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L25488)

  **Форма вызова [`glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L25488):**

  ```lm2
  image.gpu\sdl\glTexBumpParameterivATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6376) · [LMX adapter: image.lm2:25481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd238948843d98da).

  <a id="reading-method-capi_cd238948843d98da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L15312)

  **Форма вызова [`glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L15312):**

  ```lm2
  image.gpu\sdl\glTexFilterFuncSGIS(input_target input_filter input_n input_weights)
  ```

  Источник: [SDL_opengl_glext.h:12533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12533) · [LMX adapter: image.lm2:15302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15302) · [gl.xml:24510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca4bf79e21b0dade).

  <a id="reading-method-capi_ca4bf79e21b0dade"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17223)

  **Форма вызова [`glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17223):**

  ```lm2
  image.gpu\sdl\glTexParameterIiv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1551) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17164) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e571667132529e28).

  <a id="reading-method-capi_e571667132529e28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17238)

  **Форма вызова [`glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17238):**

  ```lm2
  image.gpu\sdl\glTexParameterIivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8823) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17164) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e974704f0f89d12).

  <a id="reading-method-capi_4e974704f0f89d12"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17309)

  **Форма вызова [`glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17309):**

  ```lm2
  image.gpu\sdl\glTexParameterIivOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-610) · [LMX adapter: image.lm2:17293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17293) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6d03d1c24f0fa15).

  <a id="reading-method-capi_c6d03d1c24f0fa15"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17330)

  **Форма вызова [`glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17330):**

  ```lm2
  image.gpu\sdl\glTexParameterIuiv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1552) · [LMX adapter: image.lm2:17314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17314) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e9be3e5730f9369e).

  <a id="reading-method-capi_e9be3e5730f9369e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17345)

  **Форма вызова [`glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17345):**

  ```lm2
  image.gpu\sdl\glTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8824) · [LMX adapter: image.lm2:17314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17314) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f18d66b3c573c41f).

  <a id="reading-method-capi_f18d66b3c573c41f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17365)

  **Форма вызова [`glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17365):**

  ```lm2
  image.gpu\sdl\glTexParameterIuivOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-611) · [LMX adapter: image.lm2:17349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17349) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88c2db4060d58e9e).

  <a id="reading-method-capi_88c2db4060d58e9e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13945)

  **Форма вызова [`glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13945):**

  ```lm2
  image.gpu\sdl\glTexParameterf(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1308) · [LMX adapter: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13918) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4656582175b4050c).

  <a id="reading-method-capi_4656582175b4050c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17088)

  **Форма вызова [`glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17088):**

  ```lm2
  image.gpu\sdl\glTexParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1311) · [LMX adapter: image.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17041) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c381eca0bf8a4ab).

  <a id="reading-method-capi_5c381eca0bf8a4ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14121)

  **Форма вызова [`glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14121):**

  ```lm2
  image.gpu\sdl\glTexParameteri(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1309) · [LMX adapter: image.lm2:14094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14094) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb33075e589ec1ba).

  <a id="reading-method-capi_cb33075e589ec1ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17289)

  **Форма вызова [`glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17289):**

  ```lm2
  image.gpu\sdl\glTexParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1313) · [LMX adapter: image.lm2:17242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17242) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d57d50bf9fc6fe37).

  <a id="reading-method-capi_d57d50bf9fc6fe37"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13826)

  **Форма вызова [`glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13826):**

  ```lm2
  image.gpu\sdl\glTexParameterxOES(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5557) · [LMX adapter: image.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13804) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8eef13ff652dabaf).

  <a id="reading-method-capi_8eef13ff652dabaf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16905)

  **Форма вызова [`glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16905):**

  ```lm2
  image.gpu\sdl\glTexParameterxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5558) · [LMX adapter: image.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98ae4bb993ae5cb1).

  <a id="reading-method-capi_98ae4bb993ae5cb1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41555)

  **Форма вызова [`glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41555):**

  ```lm2
  image.gpu\sdl\glTextureFoveationParametersQCOM(input_texture input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3962) · [LMX adapter: image.lm2:41542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41542) · [gl.xml:25189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2737e31b4926b2dd).

  <a id="reading-method-capi_2737e31b4926b2dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34819)

  **Форма вызова [`glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34819):**

  ```lm2
  image.gpu\sdl\glTextureParameterIiv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3081) · [LMX adapter: image.lm2:34805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34805) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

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

- [`image.gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L25042)

  **Форма вызова [`glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L25042):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2968) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_602e204526cfef2a).

  <a id="reading-method-capi_602e204526cfef2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L17784)

  **Форма вызова [`glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L17784):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2f(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2747) · [LMX adapter: image.lm2:17772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17772) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15b0f3a2528d5ace).

  <a id="reading-method-capi_15b0f3a2528d5ace"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L17795)

  **Форма вызова [`glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L17795):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2fARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2969) · [LMX adapter: image.lm2:17772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17772) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97e925c5d96f4642).

  <a id="reading-method-capi_97e925c5d96f4642"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L25401)

  **Форма вызова [`glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L25401):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2749) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b56df0598530f1ae).

  <a id="reading-method-capi_b56df0598530f1ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25410)

  **Форма вызова [`glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25410):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2970) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c538731e8912e56).

  <a id="reading-method-capi_7c538731e8912e56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L18056)

  **Форма вызова [`glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L18056):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2hNV(input_target input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10607) · [LMX adapter: image.lm2:18048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18048) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edfc517b59453729).

  <a id="reading-method-capi_edfc517b59453729"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L25464)

  **Форма вызова [`glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L25464):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10608) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7f72c13fa39cecc).

  <a id="reading-method-capi_d7f72c13fa39cecc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L18946)

  **Форма вызова [`glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L18946):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2i(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2751) · [LMX adapter: image.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18934) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38f5d9e9b20de3be).

  <a id="reading-method-capi_38f5d9e9b20de3be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L18957)

  **Форма вызова [`glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L18957):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2iARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2971) · [LMX adapter: image.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18934) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5567d2ce376cf1b5).

  <a id="reading-method-capi_5567d2ce376cf1b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L25620)

  **Форма вызова [`glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L25620):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2753) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_831de5efb65a5ef3).

  <a id="reading-method-capi_831de5efb65a5ef3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25629)

  **Форма вызова [`glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25629):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2972) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08070b47a88a8cf4).

  <a id="reading-method-capi_08070b47a88a8cf4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L20555)

  **Форма вызова [`glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L20555):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2s(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2755) · [LMX adapter: image.lm2:20543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20543) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cea54d25182bdd4).

  <a id="reading-method-capi_9cea54d25182bdd4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L20566)

  **Форма вызова [`glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L20566):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2sARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2973) · [LMX adapter: image.lm2:20543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20543) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42949b437e8c036c).

  <a id="reading-method-capi_42949b437e8c036c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L25776)

  **Форма вызова [`glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L25776):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2757) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4788358aa91df6e).

  <a id="reading-method-capi_f4788358aa91df6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L25785)

  **Форма вызова [`glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L25785):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2974) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fcfd9aaa72427bca).

  <a id="reading-method-capi_fcfd9aaa72427bca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L17516)

  **Форма вызова [`glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L17516):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2xOES(input_texture input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5592) · [LMX adapter: image.lm2:17508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17508) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa37bab347dad5ae).

  <a id="reading-method-capi_fa37bab347dad5ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L25135)

  **Форма вызова [`glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L25135):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5593) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3a3d8fbce09e8ff).

  <a id="reading-method-capi_d3a3d8fbce09e8ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12362)

  **Форма вызова [`glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12362):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3bOES(input_texture input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5382) · [LMX adapter: image.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12353) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f356c97871fba3a9).

  <a id="reading-method-capi_f356c97871fba3a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L24905)

  **Форма вызова [`glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L24905):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3bvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5383) · [LMX adapter: image.lm2:24886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e81b6f3e9d324912).

  <a id="reading-method-capi_e81b6f3e9d324912"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L12555)

  **Форма вызова [`glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L12555):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3d(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2759) · [LMX adapter: image.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12541) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3044121bf182ff31).

  <a id="reading-method-capi_3044121bf182ff31"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L12568)

  **Форма вызова [`glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L12568):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3dARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2975) · [LMX adapter: image.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12541) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9f9e85bc6fe4b17).

  <a id="reading-method-capi_b9f9e85bc6fe4b17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L25051)

  **Форма вызова [`glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L25051):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3dv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2761) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6618875c69eb8e89).

  <a id="reading-method-capi_6618875c69eb8e89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L25060)

  **Форма вызова [`glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L25060):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2976) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eca29dac40af0e58).

  <a id="reading-method-capi_eca29dac40af0e58"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L17861)

  **Форма вызова [`glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L17861):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3f(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2763) · [LMX adapter: image.lm2:17847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17847) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74f1af255008e5b5).

  <a id="reading-method-capi_74f1af255008e5b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L17874)

  **Форма вызова [`glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L17874):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3fARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2977) · [LMX adapter: image.lm2:17847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17847) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c35b4ad32bc2795).

  <a id="reading-method-capi_9c35b4ad32bc2795"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L25419)

  **Форма вызова [`glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L25419):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2765) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2eb2061be52c7d9).

  <a id="reading-method-capi_d2eb2061be52c7d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25428)

  **Форма вызова [`glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25428):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2978) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12cf2cd3adbb66eb).

  <a id="reading-method-capi_12cf2cd3adbb66eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L18070)

  **Форма вызова [`glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L18070):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3hNV(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10609) · [LMX adapter: image.lm2:18061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89df083b4bacf2b3).

  <a id="reading-method-capi_89df083b4bacf2b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L25470)

  **Форма вызова [`glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L25470):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10610) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73bbdd8c501a41c5).

  <a id="reading-method-capi_73bbdd8c501a41c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L19002)

  **Форма вызова [`glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L19002):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3i(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2767) · [LMX adapter: image.lm2:18988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18988) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77341d54a7574c3b).

  <a id="reading-method-capi_77341d54a7574c3b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L19015)

  **Форма вызова [`glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L19015):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3iARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2979) · [LMX adapter: image.lm2:18988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18988) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_262dc2dcaa95d7fb).

  <a id="reading-method-capi_262dc2dcaa95d7fb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L25638)

  **Форма вызова [`glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L25638):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2769) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a4300f51375b7a8).

  <a id="reading-method-capi_5a4300f51375b7a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25647)

  **Форма вызова [`glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25647):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2980) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00198742827d86c8).

  <a id="reading-method-capi_00198742827d86c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L20611)

  **Форма вызова [`glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L20611):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3s(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2771) · [LMX adapter: image.lm2:20597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20597) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9e6fed052a3c680).

  <a id="reading-method-capi_b9e6fed052a3c680"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L20624)

  **Форма вызова [`glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L20624):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3sARB(input_target input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:2981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2981) · [LMX adapter: image.lm2:20597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20597) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_471d87ff97646478).

  <a id="reading-method-capi_471d87ff97646478"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L25794)

  **Форма вызова [`glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L25794):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2773) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ace57743d33a5ed).

  <a id="reading-method-capi_4ace57743d33a5ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L25803)

  **Форма вызова [`glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L25803):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2982) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad8801e669cfa09d).

  <a id="reading-method-capi_ad8801e669cfa09d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L17530)

  **Форма вызова [`glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L17530):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3xOES(input_texture input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5594) · [LMX adapter: image.lm2:17521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17521) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_559f6fadd22c8517).

  <a id="reading-method-capi_559f6fadd22c8517"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L25141)

  **Форма вызова [`glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L25141):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5595) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea7c637b290641af).

  <a id="reading-method-capi_ea7c637b290641af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12377)

  **Форма вызова [`glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12377):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4bOES(input_texture input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5384) · [LMX adapter: image.lm2:12367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12367) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a22bc5482464732).

  <a id="reading-method-capi_3a22bc5482464732"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L24911)

  **Форма вызова [`glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L24911):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4bvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5385) · [LMX adapter: image.lm2:24886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_373430fad436f370).

  <a id="reading-method-capi_373430fad436f370"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L12617)

  **Форма вызова [`glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L12617):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4d(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2775) · [LMX adapter: image.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12601) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc508c71983355bc).

  <a id="reading-method-capi_dc508c71983355bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L12632)

  **Форма вызова [`glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L12632):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4dARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2983) · [LMX adapter: image.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12601) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10b28031612927b5).

  <a id="reading-method-capi_10b28031612927b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L25069)

  **Форма вызова [`glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L25069):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4dv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2777) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a31a938fac707fe).

  <a id="reading-method-capi_0a31a938fac707fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25078)

  **Форма вызова [`glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25078):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2984) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ced73e4e2c174f6).

  <a id="reading-method-capi_4ced73e4e2c174f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L17923)

  **Форма вызова [`glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L17923):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4f(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2779) · [LMX adapter: image.lm2:17907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17907) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d4c12460ddee078).

  <a id="reading-method-capi_8d4c12460ddee078"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L17938)

  **Форма вызова [`glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L17938):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4fARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2985) · [LMX adapter: image.lm2:17907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17907) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abf945e2f70d2ebd).

  <a id="reading-method-capi_abf945e2f70d2ebd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L25437)

  **Форма вызова [`glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L25437):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2781) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4d4e4378da4766f).

  <a id="reading-method-capi_d4d4e4378da4766f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25446)

  **Форма вызова [`glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25446):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2986) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84764e180262506).

  <a id="reading-method-capi_a84764e180262506"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L18085)

  **Форма вызова [`glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L18085):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4hNV(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10611) · [LMX adapter: image.lm2:18075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f692d6bdf7f12345).

  <a id="reading-method-capi_f692d6bdf7f12345"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L25476)

  **Форма вызова [`glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L25476):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10612) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ac97e6cceb74282).

  <a id="reading-method-capi_3ac97e6cceb74282"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L19065)

  **Форма вызова [`glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L19065):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4i(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2783) · [LMX adapter: image.lm2:19049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19049) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cbdb25044fdac1a).

  <a id="reading-method-capi_4cbdb25044fdac1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L19080)

  **Форма вызова [`glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L19080):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4iARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2987) · [LMX adapter: image.lm2:19049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19049) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a586adb5aaa0d550).

  <a id="reading-method-capi_a586adb5aaa0d550"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L25656)

  **Форма вызова [`glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L25656):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2785) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07fe2f0862f4ca3).

  <a id="reading-method-capi_e07fe2f0862f4ca3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25665)

  **Форма вызова [`glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25665):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2988) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e124cc857bdca33).

  <a id="reading-method-capi_5e124cc857bdca33"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L20659)

  **Форма вызова [`glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L20659):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4s(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2787) · [LMX adapter: image.lm2:20643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20643) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0559c8c398a0074d).

  <a id="reading-method-capi_0559c8c398a0074d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L20674)

  **Форма вызова [`glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L20674):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4sARB(input_target input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2989) · [LMX adapter: image.lm2:20643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20643) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7af7159e5e0d9f5e).

  <a id="reading-method-capi_7af7159e5e0d9f5e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L25812)

  **Форма вызова [`glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L25812):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2789) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96de3de7762e0fd0).

  <a id="reading-method-capi_96de3de7762e0fd0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L25821)

  **Форма вызова [`glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L25821):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2990) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cf347bb627135eb).

  <a id="reading-method-capi_0cf347bb627135eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L17545)

  **Форма вызова [`glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L17545):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4xOES(input_texture input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5547) · [LMX adapter: image.lm2:17535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17535) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f15f769f1e65cba8).

  <a id="reading-method-capi_f15f769f1e65cba8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L25147)

  **Форма вызова [`glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L25147):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5596) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4dbcb8e99321d368).

  <a id="reading-method-capi_4dbcb8e99321d368"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L15384)

  **Форма вызова [`glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L15384):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP1ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1910) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a916483e5c16a199).

  <a id="reading-method-capi_a916483e5c16a199"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L17377)

  **Форма вызова [`glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L17377):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP1uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1911) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28d02b13c977a735).

  <a id="reading-method-capi_28d02b13c977a735"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L15391)

  **Форма вызова [`glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L15391):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP2ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1912) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d0abc7567817697).

  <a id="reading-method-capi_2d0abc7567817697"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L17384)

  **Форма вызова [`glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L17384):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP2uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1913) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b8e02fc7d5d13b7).

  <a id="reading-method-capi_2b8e02fc7d5d13b7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L15398)

  **Форма вызова [`glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L15398):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP3ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1914) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c5e5a65a0dad1c2).

  <a id="reading-method-capi_8c5e5a65a0dad1c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L17391)

  **Форма вызова [`glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L17391):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP3uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1915) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d512c4dbc0c7454e).

  <a id="reading-method-capi_d512c4dbc0c7454e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L15405)

  **Форма вызова [`glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L15405):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP4ui(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1916) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd37e86fa980d25a).

  <a id="reading-method-capi_fd37e86fa980d25a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L17398)

  **Форма вызова [`glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L17398):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP4uiv(input_texture input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1917) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f0ceee008d86885).

  <a id="reading-method-capi_7f0ceee008d86885"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L18816)

  **Форма вызова [`glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L18816):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordPointerEXT(input_texunit input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7393) · [LMX adapter: image.lm2:18803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18803) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_359bf4a8685ac682).

  <a id="reading-method-capi_359bf4a8685ac682"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L40387)

  **Форма вызова [`glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L40387):**

  ```lm2
  image.gpu\sdl\glPassTexCoordATI(input_dst input_coord input_swizzle)
  ```

  Источник: [SDL_opengl_glext.h:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6509) · [LMX adapter: image.lm2:40379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40379) · [gl.xml:19997](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92c846bb0f05352e).

  <a id="reading-method-capi_92c846bb0f05352e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35265)

  **Форма вызова [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35265):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN(input_rc input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13193) · [LMX adapter: image.lm2:35247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35247) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efa166866a358435).

  <a id="reading-method-capi_efa166866a358435"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45824)

  **Форма вызова [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45824):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN(input_rc input_tc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13194) · [LMX adapter: image.lm2:45814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45814) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ae2ba9fd72685f9).

  <a id="reading-method-capi_0ae2ba9fd72685f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35305)

  **Форма вызова [`glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35305):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN(input_rc input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13191) · [LMX adapter: image.lm2:35291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35291) · [gl.xml:22720](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5625ae68c9bee8eb).

  <a id="reading-method-capi_5625ae68c9bee8eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45851)

  **Форма вызова [`glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45851):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN(input_rc input_tc input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13192) · [LMX adapter: image.lm2:45842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45842) · [gl.xml:22732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4449bb7e5e6a6c84).

  <a id="reading-method-capi_4449bb7e5e6a6c84"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35209)

  **Форма вызова [`glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35209):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fSUN(input_rc input_s input_t input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13189) · [LMX adapter: image.lm2:35198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35198) · [gl.xml:22739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_369fbd051cf0d51a).

  <a id="reading-method-capi_369fbd051cf0d51a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45809)

  **Форма вызова [`glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45809):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fvSUN(input_rc input_tc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13190) · [LMX adapter: image.lm2:45801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45801) · [gl.xml:22748](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22748)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7529e9849cbe5213).

  <a id="reading-method-capi_7529e9849cbe5213"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L4918)

  **Форма вызова [`glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L4918):**

  ```lm2
  image.gpu\sdl\glTexCoord1bOES(input_s)
  ```

  Источник: [SDL_opengl_glext.h:5386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5386) · [LMX adapter: image.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4913)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_caae2c2c7f3c807b).

  <a id="reading-method-capi_caae2c2c7f3c807b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L46789)

  **Форма вызова [`glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L46789):**

  ```lm2
  image.gpu\sdl\glTexCoord1bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5387) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78aa5807c236c3b1).

  <a id="reading-method-capi_78aa5807c236c3b1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5232)

  **Форма вызова [`glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5232):**

  ```lm2
  image.gpu\sdl\glTexCoord1d(input_s)
  ```

  <a id="worked-capi_c9dd30f84f3802fc"></a>
  **Пример на LMX · `glTexCoord1d`**

  Посчитаем вызовы `glTexCoord1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexCoord1d(s)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1075) · [LMX adapter: image.lm2:5226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5226) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9dd30f84f3802fc).

  <a id="reading-method-capi_c9dd30f84f3802fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47081)

  **Форма вызова [`glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47081):**

  ```lm2
  image.gpu\sdl\glTexCoord1dv(input_v)
  ```

  Источник: [SDL_opengl.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1095) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5977602c174cfa7).

  <a id="reading-method-capi_e5977602c174cfa7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7134)

  **Форма вызова [`glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7134):**

  ```lm2
  image.gpu\sdl\glTexCoord1f(input_s)
  ```

  Источник: [SDL_opengl.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1076) · [LMX adapter: image.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7128) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3bc97d5a6f52dbc).

  <a id="reading-method-capi_b3bc97d5a6f52dbc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47534)

  **Форма вызова [`glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47534):**

  ```lm2
  image.gpu\sdl\glTexCoord1fv(input_v)
  ```

  Источник: [SDL_opengl.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1096) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11f94a5c9a678f9f).

  <a id="reading-method-capi_11f94a5c9a678f9f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L7533)

  **Форма вызова [`glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L7533):**

  ```lm2
  image.gpu\sdl\glTexCoord1hNV(input_s)
  ```

  Источник: [SDL_opengl_glext.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10597) · [LMX adapter: image.lm2:7528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7528)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1ccd3dc5f5b3af0).

  <a id="reading-method-capi_c1ccd3dc5f5b3af0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L47618)

  **Форма вызова [`glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L47618):**

  ```lm2
  image.gpu\sdl\glTexCoord1hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10598) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d748c1e9c528e70).

  <a id="reading-method-capi_9d748c1e9c528e70"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7925)

  **Форма вызова [`glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7925):**

  ```lm2
  image.gpu\sdl\glTexCoord1i(input_s)
  ```

  Источник: [SDL_opengl.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1077) · [LMX adapter: image.lm2:7914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7914) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78277937fbac35af).

  <a id="reading-method-capi_78277937fbac35af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L47789)

  **Форма вызова [`glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L47789):**

  ```lm2
  image.gpu\sdl\glTexCoord1iv(input_v)
  ```

  Источник: [SDL_opengl.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1097) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe8b46897b59cc8a).

  <a id="reading-method-capi_fe8b46897b59cc8a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L8225)

  **Форма вызова [`glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L8225):**

  ```lm2
  image.gpu\sdl\glTexCoord1s(input_s)
  ```

  Источник: [SDL_opengl.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1078) · [LMX adapter: image.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8219) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11378276e088a36e).

  <a id="reading-method-capi_11378276e088a36e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L47957)

  **Форма вызова [`glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L47957):**

  ```lm2
  image.gpu\sdl\glTexCoord1sv(input_v)
  ```

  Источник: [SDL_opengl.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1098) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed32032b28c43260).

  <a id="reading-method-capi_ed32032b28c43260"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6535)

  **Форма вызова [`glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6535):**

  ```lm2
  image.gpu\sdl\glTexCoord1xOES(input_s)
  ```

  Источник: [SDL_opengl_glext.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5612) · [LMX adapter: image.lm2:6530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6530)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8911dcb3e74780c7).

  <a id="reading-method-capi_8911dcb3e74780c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47184)

  **Форма вызова [`glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47184):**

  ```lm2
  image.gpu\sdl\glTexCoord1xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5613) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a00c0e9746176263).

  <a id="reading-method-capi_a00c0e9746176263"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L4928)

  **Форма вызова [`glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L4928):**

  ```lm2
  image.gpu\sdl\glTexCoord2bOES(input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5388) · [LMX adapter: image.lm2:4922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3201cbda89d22ce).

  <a id="reading-method-capi_f3201cbda89d22ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46794)

  **Форма вызова [`glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46794):**

  ```lm2
  image.gpu\sdl\glTexCoord2bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5389) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a54490fbfe0d69a).

  <a id="reading-method-capi_7a54490fbfe0d69a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5244)

  **Форма вызова [`glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5244):**

  ```lm2
  image.gpu\sdl\glTexCoord2d(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1080) · [LMX adapter: image.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5236) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_025fea4a3a712c17).

  <a id="reading-method-capi_025fea4a3a712c17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47087)

  **Форма вызова [`glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47087):**

  ```lm2
  image.gpu\sdl\glTexCoord2dv(input_v)
  ```

  Источник: [SDL_opengl.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1100) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94519a0e8989178e).

  <a id="reading-method-capi_94519a0e8989178e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7155)

  **Форма вызова [`glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7155):**

  ```lm2
  image.gpu\sdl\glTexCoord2f(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1081) · [LMX adapter: image.lm2:7147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7147) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da391eb081125e0f).

  <a id="reading-method-capi_da391eb081125e0f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7201)

  **Форма вызова [`glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7201):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor3fVertex3fSUN(input_s input_t input_r input_g input_b input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13171) · [LMX adapter: image.lm2:7189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7189) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab3f8ae00e46c58b).

  <a id="reading-method-capi_ab3f8ae00e46c58b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47370)

  **Форма вызова [`glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47370):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor3fVertex3fvSUN(input_tc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13172) · [LMX adapter: image.lm2:47363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47363) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c701efaf888227bc).

  <a id="reading-method-capi_c701efaf888227bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7124)

  **Форма вызова [`glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7124):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fSUN(input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13175) · [LMX adapter: image.lm2:7108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7108) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2243baa02ca6c144).

  <a id="reading-method-capi_2243baa02ca6c144"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47351)

  **Форма вызова [`glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47351):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fvSUN(input_tc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13176) · [LMX adapter: image.lm2:47343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b96a20db71c9c5b9).

  <a id="reading-method-capi_b96a20db71c9c5b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26093)

  **Форма вызова [`glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26093):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4ubVertex3fSUN(input_s input_t input_r input_g input_b input_a input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13169) · [LMX adapter: image.lm2:26078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26078) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5281a5909fac2c37).

  <a id="reading-method-capi_5281a5909fac2c37"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45724)

  **Форма вызова [`glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45724):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4ubVertex3fvSUN(input_tc input_c input_v)
  ```

  Источник: [SDL_opengl_glext.h:13170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13170) · [LMX adapter: image.lm2:45715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45715) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9852c0f6ea50c34e).

  <a id="reading-method-capi_9852c0f6ea50c34e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7081)

  **Форма вызова [`glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7081):**

  ```lm2
  image.gpu\sdl\glTexCoord2fNormal3fVertex3fSUN(input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13173) · [LMX adapter: image.lm2:7069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6dceb86a38dd6bc).

  <a id="reading-method-capi_a6dceb86a38dd6bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47381)

  **Форма вызова [`glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47381):**

  ```lm2
  image.gpu\sdl\glTexCoord2fNormal3fVertex3fvSUN(input_tc input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13174) · [LMX adapter: image.lm2:47374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47374) · [gl.xml:24089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33cf9b553ae41312).

  <a id="reading-method-capi_33cf9b553ae41312"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7230)

  **Форма вызова [`glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7230):**

  ```lm2
  image.gpu\sdl\glTexCoord2fVertex3fSUN(input_s input_t input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:13165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13165) · [LMX adapter: image.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_227c8d6df9ea3b6d).

  <a id="reading-method-capi_227c8d6df9ea3b6d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47391)

  **Форма вызова [`glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47391):**

  ```lm2
  image.gpu\sdl\glTexCoord2fVertex3fvSUN(input_tc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13166) · [LMX adapter: image.lm2:47385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47385) · [gl.xml:24103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed94fe13f1f9fae3).

  <a id="reading-method-capi_ed94fe13f1f9fae3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47540)

  **Форма вызова [`glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47540):**

  ```lm2
  image.gpu\sdl\glTexCoord2fv(input_v)
  ```

  Источник: [SDL_opengl.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1101) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca345d9e74690176).

  <a id="reading-method-capi_ca345d9e74690176"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L7543)

  **Форма вызова [`glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L7543):**

  ```lm2
  image.gpu\sdl\glTexCoord2hNV(input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10599) · [LMX adapter: image.lm2:7537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23bcacc6d5897d19).

  <a id="reading-method-capi_23bcacc6d5897d19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47623)

  **Форма вызова [`glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47623):**

  ```lm2
  image.gpu\sdl\glTexCoord2hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10600) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89831dd9caceddba).

  <a id="reading-method-capi_89831dd9caceddba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7937)

  **Форма вызова [`glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7937):**

  ```lm2
  image.gpu\sdl\glTexCoord2i(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1082) · [LMX adapter: image.lm2:7929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7929) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22cc9ece256010d5).

  <a id="reading-method-capi_22cc9ece256010d5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L47795)

  **Форма вызова [`glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L47795):**

  ```lm2
  image.gpu\sdl\glTexCoord2iv(input_v)
  ```

  Источник: [SDL_opengl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1102) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb024cf6a9f42673).

  <a id="reading-method-capi_fb024cf6a9f42673"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L8237)

  **Форма вызова [`glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L8237):**

  ```lm2
  image.gpu\sdl\glTexCoord2s(input_s input_t)
  ```

  Источник: [SDL_opengl.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1083) · [LMX adapter: image.lm2:8229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8229) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_883605b6d77afd86).

  <a id="reading-method-capi_883605b6d77afd86"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L47963)

  **Форма вызова [`glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L47963):**

  ```lm2
  image.gpu\sdl\glTexCoord2sv(input_v)
  ```

  Источник: [SDL_opengl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1103) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d89eb2b067d0875f).

  <a id="reading-method-capi_d89eb2b067d0875f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6554)

  **Форма вызова [`glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6554):**

  ```lm2
  image.gpu\sdl\glTexCoord2xOES(input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5614) · [LMX adapter: image.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_101bf85dbffc0255).

  <a id="reading-method-capi_101bf85dbffc0255"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47189)

  **Форма вызова [`glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47189):**

  ```lm2
  image.gpu\sdl\glTexCoord2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5615) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec4cb99488c41401).

  <a id="reading-method-capi_ec4cb99488c41401"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L4939)

  **Форма вызова [`glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L4939):**

  ```lm2
  image.gpu\sdl\glTexCoord3bOES(input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5390) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_354466c2d4283774).

  <a id="reading-method-capi_354466c2d4283774"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46799)

  **Форма вызова [`glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46799):**

  ```lm2
  image.gpu\sdl\glTexCoord3bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5391) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee9fd2638ec075e3).

  <a id="reading-method-capi_ee9fd2638ec075e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L5258)

  **Форма вызова [`glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L5258):**

  ```lm2
  image.gpu\sdl\glTexCoord3d(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1085) · [LMX adapter: image.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5248) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c5ed0081a214e4e).

  <a id="reading-method-capi_6c5ed0081a214e4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L47093)

  **Форма вызова [`glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L47093):**

  ```lm2
  image.gpu\sdl\glTexCoord3dv(input_v)
  ```

  Источник: [SDL_opengl.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1105) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32f553076ab66b95).

  <a id="reading-method-capi_32f553076ab66b95"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L7185)

  **Форма вызова [`glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L7185):**

  ```lm2
  image.gpu\sdl\glTexCoord3f(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1086) · [LMX adapter: image.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7175) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3ae6fb3221cb07f).

  <a id="reading-method-capi_f3ae6fb3221cb07f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L47546)

  **Форма вызова [`glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L47546):**

  ```lm2
  image.gpu\sdl\glTexCoord3fv(input_v)
  ```

  Источник: [SDL_opengl.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1106) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6848dd4985aeeaa).

  <a id="reading-method-capi_a6848dd4985aeeaa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L7554)

  **Форма вызова [`glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L7554):**

  ```lm2
  image.gpu\sdl\glTexCoord3hNV(input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10601) · [LMX adapter: image.lm2:7547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29b1d945d285e5dd).

  <a id="reading-method-capi_29b1d945d285e5dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47628)

  **Форма вызова [`glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47628):**

  ```lm2
  image.gpu\sdl\glTexCoord3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10602) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7ac431143aa1f0c).

  <a id="reading-method-capi_f7ac431143aa1f0c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7951)

  **Форма вызова [`glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7951):**

  ```lm2
  image.gpu\sdl\glTexCoord3i(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1087) · [LMX adapter: image.lm2:7941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7941) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c4efa9f694dff25).

  <a id="reading-method-capi_3c4efa9f694dff25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L47801)

  **Форма вызова [`glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L47801):**

  ```lm2
  image.gpu\sdl\glTexCoord3iv(input_v)
  ```

  Источник: [SDL_opengl.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1107) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f16a4d7a8be60638).

  <a id="reading-method-capi_f16a4d7a8be60638"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L8251)

  **Форма вызова [`glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L8251):**

  ```lm2
  image.gpu\sdl\glTexCoord3s(input_s input_t input_r)
  ```

  Источник: [SDL_opengl.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1088) · [LMX adapter: image.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8241) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19348523590a1645).

  <a id="reading-method-capi_19348523590a1645"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L47969)

  **Форма вызова [`glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L47969):**

  ```lm2
  image.gpu\sdl\glTexCoord3sv(input_v)
  ```

  Источник: [SDL_opengl.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1108) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_081abacb34de6814).

  <a id="reading-method-capi_081abacb34de6814"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L6565)

  **Форма вызова [`glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L6565):**

  ```lm2
  image.gpu\sdl\glTexCoord3xOES(input_s input_t input_r)
  ```

  Источник: [SDL_opengl_glext.h:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5616) · [LMX adapter: image.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad72431690868880).

  <a id="reading-method-capi_ad72431690868880"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47194)

  **Форма вызова [`glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47194):**

  ```lm2
  image.gpu\sdl\glTexCoord3xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5617) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_182254344440b7b2).

  <a id="reading-method-capi_182254344440b7b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L4951)

  **Форма вызова [`glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L4951):**

  ```lm2
  image.gpu\sdl\glTexCoord4bOES(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5392) · [LMX adapter: image.lm2:4943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4943)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0f1febe07c8d575).

  <a id="reading-method-capi_f0f1febe07c8d575"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46804)

  **Форма вызова [`glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46804):**

  ```lm2
  image.gpu\sdl\glTexCoord4bvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5393) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdedb01c3279fcae).

  <a id="reading-method-capi_cdedb01c3279fcae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L5274)

  **Форма вызова [`glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L5274):**

  ```lm2
  image.gpu\sdl\glTexCoord4d(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1090) · [LMX adapter: image.lm2:5262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5262) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_788e4d9d71d5650d).

  <a id="reading-method-capi_788e4d9d71d5650d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L47099)

  **Форма вызова [`glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L47099):**

  ```lm2
  image.gpu\sdl\glTexCoord4dv(input_v)
  ```

  Источник: [SDL_opengl.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1110) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bfb6411866442f9).

  <a id="reading-method-capi_7bfb6411866442f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L7217)

  **Форма вызова [`glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L7217):**

  ```lm2
  image.gpu\sdl\glTexCoord4f(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1091) · [LMX adapter: image.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7205) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5df7e811300eda7).

  <a id="reading-method-capi_f5df7e811300eda7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7104)

  **Форма вызова [`glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7104):**

  ```lm2
  image.gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fSUN(input_s input_t input_p input_q input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:13177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13177) · [LMX adapter: image.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7085) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7938fe1e00f1913f).

  <a id="reading-method-capi_7938fe1e00f1913f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47359)

  **Форма вызова [`glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47359):**

  ```lm2
  image.gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fvSUN(input_tc input_c input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:13178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13178) · [LMX adapter: image.lm2:47343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c84b349ac7bcf92).

  <a id="reading-method-capi_4c84b349ac7bcf92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7171)

  **Форма вызова [`glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7171):**

  ```lm2
  image.gpu\sdl\glTexCoord4fVertex4fSUN(input_s input_t input_p input_q input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:13167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13167) · [LMX adapter: image.lm2:7159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7159) · [gl.xml:24292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_066e07a6379561ab).

  <a id="reading-method-capi_066e07a6379561ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47397)

  **Форма вызова [`glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47397):**

  ```lm2
  image.gpu\sdl\glTexCoord4fVertex4fvSUN(input_tc input_v)
  ```

  Источник: [SDL_opengl_glext.h:13168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13168) · [LMX adapter: image.lm2:47385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47385) · [gl.xml:24303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1172e46b79b62729).

  <a id="reading-method-capi_1172e46b79b62729"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L47552)

  **Форма вызова [`glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L47552):**

  ```lm2
  image.gpu\sdl\glTexCoord4fv(input_v)
  ```

  Источник: [SDL_opengl.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1111) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f293756f84c058c).

  <a id="reading-method-capi_2f293756f84c058c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L7566)

  **Форма вызова [`glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L7566):**

  ```lm2
  image.gpu\sdl\glTexCoord4hNV(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10603) · [LMX adapter: image.lm2:7558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71491e66aa5d0a58).

  <a id="reading-method-capi_71491e66aa5d0a58"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47633)

  **Форма вызова [`glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47633):**

  ```lm2
  image.gpu\sdl\glTexCoord4hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10604) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_764e3cb1bd87677f).

  <a id="reading-method-capi_764e3cb1bd87677f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7967)

  **Форма вызова [`glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7967):**

  ```lm2
  image.gpu\sdl\glTexCoord4i(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1092) · [LMX adapter: image.lm2:7955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7955) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b781ada12008e91).

  <a id="reading-method-capi_3b781ada12008e91"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L47807)

  **Форма вызова [`glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L47807):**

  ```lm2
  image.gpu\sdl\glTexCoord4iv(input_v)
  ```

  Источник: [SDL_opengl.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1112) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32effadda6f6bf87).

  <a id="reading-method-capi_32effadda6f6bf87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L8267)

  **Форма вызова [`glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L8267):**

  ```lm2
  image.gpu\sdl\glTexCoord4s(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1093) · [LMX adapter: image.lm2:8255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8255) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e73931b6d5cbb44).

  <a id="reading-method-capi_4e73931b6d5cbb44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L47975)

  **Форма вызова [`glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L47975):**

  ```lm2
  image.gpu\sdl\glTexCoord4sv(input_v)
  ```

  Источник: [SDL_opengl.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1113) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dc7c1392f79f69f).

  <a id="reading-method-capi_9dc7c1392f79f69f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L6577)

  **Форма вызова [`glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L6577):**

  ```lm2
  image.gpu\sdl\glTexCoord4xOES(input_s input_t input_r input_q)
  ```

  Источник: [SDL_opengl_glext.h:5618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5618) · [LMX adapter: image.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3046765843728de).

  <a id="reading-method-capi_a3046765843728de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47199)

  **Форма вызова [`glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47199):**

  ```lm2
  image.gpu\sdl\glTexCoord4xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5619) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b42defe9d3af586).

  <a id="reading-method-capi_3b42defe9d3af586"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26434)

  **Форма вызова [`glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26434):**

  ```lm2
  image.gpu\sdl\glTexCoordFormatNV(input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11922) · [LMX adapter: image.lm2:26411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26411) · [gl.xml:24363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8fddf68fb03fd0e).

  <a id="reading-method-capi_f8fddf68fb03fd0e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L22580)

  **Форма вызова [`glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L22580):**

  ```lm2
  image.gpu\sdl\glTexCoordP1ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1902) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c1e059ecefc75dc).

  <a id="reading-method-capi_7c1e059ecefc75dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L25952)

  **Форма вызова [`glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L25952):**

  ```lm2
  image.gpu\sdl\glTexCoordP1uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1903) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5e45a445b615665).

  <a id="reading-method-capi_a5e45a445b615665"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L22586)

  **Форма вызова [`glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L22586):**

  ```lm2
  image.gpu\sdl\glTexCoordP2ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1904) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca097969e67209c6).

  <a id="reading-method-capi_ca097969e67209c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25958)

  **Форма вызова [`glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25958):**

  ```lm2
  image.gpu\sdl\glTexCoordP2uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1905) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71d90f370dc98990).

  <a id="reading-method-capi_71d90f370dc98990"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L22592)

  **Форма вызова [`glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L22592):**

  ```lm2
  image.gpu\sdl\glTexCoordP3ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1906) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_557c28dfc1242d80).

  <a id="reading-method-capi_557c28dfc1242d80"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25964)

  **Форма вызова [`glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25964):**

  ```lm2
  image.gpu\sdl\glTexCoordP3uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1907) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c1d4ba0ef69ece7).

  <a id="reading-method-capi_3c1d4ba0ef69ece7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L22598)

  **Форма вызова [`glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L22598):**

  ```lm2
  image.gpu\sdl\glTexCoordP4ui(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1908) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d875dafe8dd0d3).

  <a id="reading-method-capi_52d875dafe8dd0d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25970)

  **Форма вызова [`glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25970):**

  ```lm2
  image.gpu\sdl\glTexCoordP4uiv(input_type input_coords)
  ```

  Источник: [SDL_opengl_glext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1909) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_462a6dd39a7e732c).

  <a id="reading-method-capi_462a6dd39a7e732c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L26564)

  **Форма вызова [`glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L26564):**

  ```lm2
  image.gpu\sdl\glTexCoordPointer(input_size input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1175) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26537) · [glTexCoordPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoordPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54f3ac2561559cf1).

  <a id="reading-method-capi_54f3ac2561559cf1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26467)

  **Форма вызова [`glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26467):**

  ```lm2
  image.gpu\sdl\glTexCoordPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9083) · [LMX adapter: image.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26446) · [gl.xml:24416](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_294568361e48371b).

  <a id="reading-method-capi_294568361e48371b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26397)

  **Форма вызова [`glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26397):**

  ```lm2
  image.gpu\sdl\glTexCoordPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9526) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26366) · [gl.xml:24424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24424)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2047797bb87904d6).

  <a id="reading-method-capi_2047797bb87904d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26597)

  **Форма вызова [`glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26597):**

  ```lm2
  image.gpu\sdl\glTexCoordPointervINTEL(input_size input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9609) · [LMX adapter: image.lm2:26581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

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

- [`image.gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12945)

  **Форма вызова [`glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12945):**

  ```lm2
  image.gpu\sdl\glMultiTexEnvfEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7394) · [LMX adapter: image.lm2:12936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_693cbc107edb33c6).

  <a id="reading-method-capi_693cbc107edb33c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13691)

  **Форма вызова [`glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13691):**

  ```lm2
  image.gpu\sdl\glMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7395) · [LMX adapter: image.lm2:13682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f581126dfe74ae3).

  <a id="reading-method-capi_9f581126dfe74ae3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12980)

  **Форма вызова [`glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12980):**

  ```lm2
  image.gpu\sdl\glMultiTexEnviEXT(input_texunit input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7396) · [LMX adapter: image.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12971) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f871c26c99ae455).

  <a id="reading-method-capi_9f871c26c99ae455"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13726)

  **Форма вызова [`glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13726):**

  ```lm2
  image.gpu\sdl\glMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7397) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13717) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6225074f9acdcb18).

  <a id="reading-method-capi_6225074f9acdcb18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L29623)

  **Форма вызова [`glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L29623):**

  ```lm2
  image.gpu\sdl\glPrioritizeTextures(input_n input_textures input_priorities)
  ```

  Источник: [SDL_opengl.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1352) · [LMX adapter: image.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29613) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_419a705cf2fa5b2c).

  <a id="reading-method-capi_419a705cf2fa5b2c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29609)

  **Форма вызова [`glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29609):**

  ```lm2
  image.gpu\sdl\glPrioritizeTexturesEXT(input_n input_textures input_priorities)
  ```

  Источник: [SDL_opengl_glext.h:8865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8865) · [LMX adapter: image.lm2:29599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29599) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3737182e00aa17b6).

  <a id="reading-method-capi_3737182e00aa17b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L29637)

  **Форма вызова [`glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L29637):**

  ```lm2
  image.gpu\sdl\glPrioritizeTexturesxOES(input_n input_textures input_priorities)
  ```

  Источник: [SDL_opengl_glext.h:5603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5603) · [LMX adapter: image.lm2:29628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29628) · [gl.xml:20654](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_defd266a66d437c9).

  <a id="reading-method-capi_defd266a66d437c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21919)

  **Форма вызова [`glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21919):**

  ```lm2
  image.gpu\sdl\glSharpenTexFuncSGIS(input_target input_n input_points)
  ```

  Источник: [SDL_opengl_glext.h:12481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12481) · [LMX adapter: image.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21903) · [gl.xml:23523](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23523)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3faef8b2329dec4).

  <a id="reading-method-capi_c3faef8b2329dec4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13931)

  **Форма вызова [`glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13931):**

  ```lm2
  image.gpu\sdl\glTexEnvf(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1298) · [LMX adapter: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13918) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63a85b311b951b11).

  <a id="reading-method-capi_63a85b311b951b11"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17073)

  **Форма вызова [`glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17073):**

  ```lm2
  image.gpu\sdl\glTexEnvfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1301) · [LMX adapter: image.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17041) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1fd513832531a59).

  <a id="reading-method-capi_f1fd513832531a59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14107)

  **Форма вызова [`glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14107):**

  ```lm2
  image.gpu\sdl\glTexEnvi(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1299) · [LMX adapter: image.lm2:14094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14094) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d9b21bad33feb61).

  <a id="reading-method-capi_1d9b21bad33feb61"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17274)

  **Форма вызова [`glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17274):**

  ```lm2
  image.gpu\sdl\glTexEnviv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1302) · [LMX adapter: image.lm2:17242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17242) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dfbb02deaddcbe8).

  <a id="reading-method-capi_9dfbb02deaddcbe8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13819)

  **Форма вызова [`glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13819):**

  ```lm2
  image.gpu\sdl\glTexEnvxOES(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5555) · [LMX adapter: image.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13804) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4c10751d1472199).

  <a id="reading-method-capi_f4c10751d1472199"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16898)

  **Форма вызова [`glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16898):**

  ```lm2
  image.gpu\sdl\glTexEnvxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5556) · [LMX adapter: image.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fd8b432dd08312e).

  <a id="reading-method-capi_4fd8b432dd08312e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L4807)

  **Форма вызова [`glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L4807):**

  ```lm2
  image.gpu\sdl\glTextureColorMaskSGIS(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:12516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12516) · [LMX adapter: image.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4799)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9afd767ce62d8e5).

  <a id="reading-method-capi_c9afd767ce62d8e5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5946)

  **Форма вызова [`glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5946):**

  ```lm2
  image.gpu\sdl\glTextureLightEXT(input_pname)
  ```

  <a id="worked-capi_12b1b289fce08536"></a>
  **Пример на LMX · `glTextureLightEXT`**

  Посчитаем вызовы `glTextureLightEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTextureLightEXT(pname)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:8036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8036) · [LMX adapter: image.lm2:5941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5941)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12b1b289fce08536).

  <a id="reading-method-capi_12b1b289fce08536"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5552)

  **Форма вызова [`glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5552):**

  ```lm2
  image.gpu\sdl\glTextureMaterialEXT(input_face input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8037) · [LMX adapter: image.lm2:5534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d94da8ff031de45).

  <a id="reading-method-capi_6d94da8ff031de45"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L5783)

  **Форма вызова [`glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L5783):**

  ```lm2
  image.gpu\sdl\glTextureNormalEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8875) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5727) · [gl.xml:25292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25292)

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

- [`image.gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23357)

  **Форма вызова [`glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23357):**

  ```lm2
  image.gpu\sdl\glTexAttachMemoryNV(input_target input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10673) · [LMX adapter: image.lm2:23341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23341) · [gl.xml:23859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e00e40b61d67390).

  <a id="reading-method-capi_4e00e40b61d67390"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L15343)

  **Форма вызова [`glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L15343):**

  ```lm2
  image.gpu\sdl\glTexBuffer(input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_ae6da99d240e383e"></a>
  **Пример на LMX · `glTexBuffer`**

  Посчитаем вызовы `glTexBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexBuffer(target internalformat buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1667) · [LMX adapter: image.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15334) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae6da99d240e383e).

  <a id="reading-method-capi_ae6da99d240e383e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L15351)

  **Форма вызова [`glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L15351):**

  ```lm2
  image.gpu\sdl\glTexBufferARB(input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4641) · [LMX adapter: image.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15334) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99be46fab6a9f73f).

  <a id="reading-method-capi_99be46fab6a9f73f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15359)

  **Форма вызова [`glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15359):**

  ```lm2
  image.gpu\sdl\glTexBufferEXT(input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:8676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8676) · [LMX adapter: image.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15334) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbcf3fcd52458039).

  <a id="reading-method-capi_bbcf3fcd52458039"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L15372)

  **Форма вызова [`glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L15372):**

  ```lm2
  image.gpu\sdl\glTexBufferOES(input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengles2_gl2ext.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-640) · [LMX adapter: image.lm2:15363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15363) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2464cf8570a31a38).

  <a id="reading-method-capi_2464cf8570a31a38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L15679)

  **Форма вызова [`glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L15679):**

  ```lm2
  image.gpu\sdl\glTexBufferRange(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2792) · [LMX adapter: image.lm2:15666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15666) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83d8327f0b6f2f38).

  <a id="reading-method-capi_83d8327f0b6f2f38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L15696)

  **Форма вызова [`glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L15696):**

  ```lm2
  image.gpu\sdl\glTexBufferRangeEXT(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2144) · [LMX adapter: image.lm2:15683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15683) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3230678b8f666c59).

  <a id="reading-method-capi_3230678b8f666c59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L15706)

  **Форма вызова [`glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L15706):**

  ```lm2
  image.gpu\sdl\glTexBufferRangeOES(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-641) · [LMX adapter: image.lm2:15683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15683) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e67d38843023f644).

  <a id="reading-method-capi_e67d38843023f644"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L19305)

  **Форма вызова [`glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L19305):**

  ```lm2
  image.gpu\sdl\glTexPageCommitmentARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Источник: [SDL_opengl_glext.h:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4595) · [LMX adapter: image.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19289) · [gl.xml:24721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6890ea4727e780fc).

  <a id="reading-method-capi_6890ea4727e780fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L19325)

  **Форма вызова [`glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L19325):**

  ```lm2
  image.gpu\sdl\glTexPageCommitmentEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2037) · [LMX adapter: image.lm2:19309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19309) · [gl.xml:24733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49f8d142de4b5cde).

  <a id="reading-method-capi_49f8d142de4b5cde"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L19221)

  **Форма вызова [`glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L19221):**

  ```lm2
  image.gpu\sdl\glTexPageCommitmentMemNV(input_target input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Источник: [SDL_opengl_glext.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10688) · [LMX adapter: image.lm2:19200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19200) · [gl.xml:24746](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e9a56e84e3d284d).

  <a id="reading-method-capi_6e9a56e84e3d284d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41493)

  **Форма вызова [`glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41493):**

  ```lm2
  image.gpu\sdl\glTextureAttachMemoryNV(input_texture input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:10675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10675) · [LMX adapter: image.lm2:41485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41485) · [gl.xml:25138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a08cae8686404cd).

  <a id="reading-method-capi_1a08cae8686404cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32642)

  **Форма вызова [`glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32642):**

  ```lm2
  image.gpu\sdl\glTextureBuffer(input_texture input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3062) · [LMX adapter: image.lm2:32633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32633) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a352a1e41192642).

  <a id="reading-method-capi_5a352a1e41192642"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31147)

  **Форма вызова [`glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31147):**

  ```lm2
  image.gpu\sdl\glTextureBufferEXT(input_texture input_target input_internalformat input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:7489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7489) · [LMX adapter: image.lm2:31137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31137) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb605ad52aaeabd2).

  <a id="reading-method-capi_cb605ad52aaeabd2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L32888)

  **Форма вызова [`glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L32888):**

  ```lm2
  image.gpu\sdl\glTextureBufferRange(input_texture input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3063) · [LMX adapter: image.lm2:32875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32875) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1456d801956b84ac).

  <a id="reading-method-capi_1456d801956b84ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L31210)

  **Форма вызова [`glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L31210):**

  ```lm2
  image.gpu\sdl\glTextureBufferRangeEXT(input_texture input_target input_internalformat input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:7595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7595) · [LMX adapter: image.lm2:31196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31196) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_489bab85539d7e00).

  <a id="reading-method-capi_489bab85539d7e00"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L36520)

  **Форма вызова [`glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L36520):**

  ```lm2
  image.gpu\sdl\glTexturePageCommitmentEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Источник: [SDL_opengl_glext.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7608) · [LMX adapter: image.lm2:36504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36504) · [gl.xml:25296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19ed3d408d666f76).

  <a id="reading-method-capi_19ed3d408d666f76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L36462)

  **Форма вызова [`glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L36462):**

  ```lm2
  image.gpu\sdl\glTexturePageCommitmentMemNV(input_texture input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Источник: [SDL_opengl_glext.h:10690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10690) · [LMX adapter: image.lm2:36441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36441) · [gl.xml:25308](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25308)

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

- [`image.gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9577)

  **Форма вызова [`glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9577):**

  ```lm2
  image.gpu\sdl\glTexEstimateMotionQCOM(input_ref input_target input_output)
  ```

  <a id="worked-capi_49592a9b0a733a34"></a>
  **Пример на LMX · `glTexEstimateMotionQCOM`**

  Посчитаем вызовы `glTexEstimateMotionQCOM` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexEstimateMotionQCOM(ref target output)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengles2_gl2ext.h:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3910) · [LMX adapter: image.lm2:9570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9570) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49592a9b0a733a34).

  <a id="reading-method-capi_49592a9b0a733a34"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9566)

  **Форма вызова [`glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9566):**

  ```lm2
  image.gpu\sdl\glTexEstimateMotionRegionsQCOM(input_ref input_target input_output input_mask)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3911) · [LMX adapter: image.lm2:9558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9558) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6974420eb79a3525).

  <a id="reading-method-capi_6974420eb79a3525"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `u`, `v` | Две текстурные координаты текущей вершины. Метод выбора матрицы текстуры аргументов не принимает. |

- [`image.gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L54354)

  эти function устанавливают только внутренний «текущий texcoord/цвет/размер точки» (действителен внутри или снаружи начала/конца)

  **Форма вызова [`sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L54354):**

  ```lm2
  image.gpu\sokol\sgl_t2f(input_u input_v)
  ```

  <a id="worked-capi_73998d482e47d47d"></a>
  **Пример на LMX · `sgl_t2f`**

  Посчитаем вызовы `sgl_t2f` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sokol\sgl_t2f(u v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4117) · [LMX adapter: image.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54347)

  Источник: [sokol_gl.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-897) · [LMX adapter: image.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54347) · [sokol_gl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-898) · [LMX adapter: image.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54347)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_73998d482e47d47d).

  <a id="reading-method-capi_73998d482e47d47d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
