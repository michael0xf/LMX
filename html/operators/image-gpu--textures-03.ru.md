# Текстуры, изображения и sampler — 3

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56224) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-textures"></a>
## Текстуры, изображения и sampler

Текстура задаёт размеры и формат изображения, sampler — правила чтения, фильтрации и обработки границ. После выделения хранилища загрузите пиксели, настройте нужные уровни детализации и подключите ресурс к использующей его стадии.

<a id="family-textures-lifetime"></a>
### Создание, размеры и хранилище

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `smg` | Sampler Sokol, ранее полученный через sg_alloc_sampler; sg_init_sampler заполняет его по desc. |
| `texture`, `img`, `smp`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Размеры текстуры, слои и mip-уровни. level/lod выбирает уровень; samples задаёт число отсчётов multisampling, fixedSampleLocations — фиксированность их расположения. В SDL depth_or_layer_count означает глубину 3D или число слоёв массива. |
| `internalformat`, `internalFormat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `desc`, `flags` | Описание текстуры/sampler, назначение хранения и разрешённый доступ. |
| `memory`, `offset` | Объект внешней памяти со смещением в байтах либо существующее нативное изображение/поверхность. |

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L40634)

  **Форма вызова [`glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L40634):**

  ```lm2
  image\gpu\sdl\glTextureStorage1D(input_texture input_levels input_internalformat input_width)
  ```

  Источник: [SDL_opengl_glext.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3064) · [Адаптер LMX: image.lm2:40622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40622) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a49067dc1ad50c47).

  **По теме:** [DevDocs: glTextureStorage1D](https://devdocs.io/opengl~4/gltexstorage1d.xhtml#glTextureStorage1D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33943)

  **Форма вызова [`glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33943):**

  ```lm2
  image\gpu\sdl\glTextureStorage1DEXT(input_texture input_target input_levels input_internalformat input_width)
  ```

  Источник: [SDL_opengl_glext.h:7596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7596) · [Адаптер LMX: image.lm2:33930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33930) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4ddb41512068800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L40680)

  **Форма вызова [`glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L40680):**

  ```lm2
  image\gpu\sdl\glTextureStorage2D(input_texture input_levels input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3065) · [Адаптер LMX: image.lm2:40666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40666) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fa120261c568fdc).

  **По теме:** [DevDocs: glTextureStorage2D](https://devdocs.io/opengl~4/gltexstorage2d.xhtml#glTextureStorage2D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33963)

  **Форма вызова [`glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33963):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DEXT(input_texture input_target input_levels input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7597) · [Адаптер LMX: image.lm2:33948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33948) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee300f0c4d16cb2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L40703)

  **Форма вызова [`glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L40703):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisample(input_texture input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3067) · [Адаптер LMX: image.lm2:40685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40685) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8f0931bd0eb2f01).

  **По теме:** [DevDocs: glTextureStorage2DMultisample](https://devdocs.io/opengl~4/gltexstorage2dmultisample.xhtml#glTextureStorage2DMultisample) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L33986)

  **Форма вызова [`glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L33986):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisampleEXT(input_texture input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:7599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7599) · [Адаптер LMX: image.lm2:33968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33968) · [gl.xml:25456](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25456)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b65c34763b513b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L40749)

  **Форма вызова [`glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L40749):**

  ```lm2
  image\gpu\sdl\glTextureStorage3D(input_texture input_levels input_internalformat input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3066) · [Адаптер LMX: image.lm2:40733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40733) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14cb2c6906b66861).

  **По теме:** [DevDocs: glTextureStorage3D](https://devdocs.io/opengl~4/gltexstorage3d.xhtml#glTextureStorage3D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L34008)

  **Форма вызова [`glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L34008):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DEXT(input_texture input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:7598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7598) · [Адаптер LMX: image.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33991) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_244b78ac088e02ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L40774)

  **Форма вызова [`glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L40774):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisample(input_texture input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3068) · [Адаптер LMX: image.lm2:40754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40754) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc8e671850650568).

  **По теме:** [DevDocs: glTextureStorage3DMultisample](https://devdocs.io/opengl~4/gltexstorage3dmultisample.xhtml#glTextureStorage3DMultisample) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L34033)

  **Форма вызова [`glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L34033):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisampleEXT(input_texture input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Источник: [SDL_opengl_glext.h:7600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7600) · [Адаптер LMX: image.lm2:34013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34013) · [gl.xml:25495](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e15853b3fc7097c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L40867)

  **Форма вызова [`glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L40867):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem1DEXT(input_texture input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8092) · [Адаптер LMX: image.lm2:40852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40852) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce3099a4527088ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L40847)

  **Форма вызова [`glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L40847):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DEXT(input_texture input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8086) · [Адаптер LMX: image.lm2:40830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40830) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28ff63d491eb7562).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40728)

  **Форма вызова [`glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40728):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DMultisampleEXT(input_texture input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8087) · [Адаптер LMX: image.lm2:40708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40708) · [gl.xml:25525](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d62abb6dfa20ba7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L40825)

  **Форма вызова [`glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L40825):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DEXT(input_texture input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8088) · [Адаптер LMX: image.lm2:40806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40806) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6382b4dd43a5736).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40801)

  **Форма вызова [`glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40801):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DMultisampleEXT(input_texture input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8089) · [Адаптер LMX: image.lm2:40779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40779) · [gl.xml:25547](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3abe885e6df743a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L32622)

  **Форма вызова [`glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L32622):**

  ```lm2
  image\gpu\sdl\glTextureStorageSparseAMD(input_texture input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Источник: [SDL_opengl_glext.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6055) · [Адаптер LMX: image.lm2:32603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32603) · [gl.xml:25559](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50bc7dd6092abd58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L58447)

  **Форма вызова [`sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L58447):**

  ```lm2
  image\gpu\sokol\sg_alloc_image()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28922) · [Адаптер LMX: image.lm2:58442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58442)

  Источник: [sokol_gfx.h:6392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6392) · [Адаптер LMX: image.lm2:58442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58442)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8c88be59670521a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6392 (sokol: sg_alloc_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6392) · [Адаптер LMX: image.lm2:58442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58442)

- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L58479)

  **Форма вызова [`sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L58479):**

  ```lm2
  image\gpu\sokol\sg_alloc_sampler()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28929) · [Адаптер LMX: image.lm2:58474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58474)

  Источник: [sokol_gfx.h:6393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6393) · [Адаптер LMX: image.lm2:58474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58474)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7a597791f21655cb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6393 (sokol: sg_alloc_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6393) · [Адаптер LMX: image.lm2:58474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58474)

- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L60257)

  **Форма вызова [`sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L60257):**

  ```lm2
  image\gpu\sokol\sg_dealloc_image(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28970) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  Источник: [sokol_gfx.h:6398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6398) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e64146c6302a9b9b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6398 (sokol: sg_dealloc_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6398) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L60649)

  **Форма вызова [`sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L60649):**

  ```lm2
  image\gpu\sokol\sg_dealloc_sampler(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28983) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  Источник: [sokol_gfx.h:6399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6399) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3c36098b6bbc2f48).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6399 (sokol: sg_dealloc_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6399) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L60262)

  **Форма вызова [`sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L60262):**

  ```lm2
  image\gpu\sokol\sg_destroy_image(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29441) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  Источник: [sokol_gfx.h:6304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6304) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_798d598ceb158854).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6304 (sokol: sg_destroy_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6304) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L60654)

  **Форма вызова [`sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L60654):**

  ```lm2
  image\gpu\sokol\sg_destroy_sampler(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29457) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  Источник: [sokol_gfx.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6305) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e462f309b0f61cec).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6305 (sokol: sg_destroy_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6305) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L60267)

  **Форма вызова [`sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L60267):**

  ```lm2
  image\gpu\sokol\sg_fail_image(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29228) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  Источник: [sokol_gfx.h:6416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6416) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b26ca9499806324).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6416 (sokol: sg_fail_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6416) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L60659)

  **Форма вызова [`sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L60659):**

  ```lm2
  image\gpu\sokol\sg_fail_sampler(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29241) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  Источник: [sokol_gfx.h:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6417) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c8deac8957defbb8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6417 (sokol: sg_fail_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6417) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L57748)

  **Форма вызова [`sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L57748):**

  ```lm2
  image\gpu\sokol\sg_init_image(input_img input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29051) · [Адаптер LMX: image.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57742)

  Источник: [sokol_gfx.h:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6404) · [Адаптер LMX: image.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57742)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf8bf5c38ced686b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6404 (sokol: sg_init_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6404) · [Адаптер LMX: image.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57742)

- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L57800)

  **Форма вызова [`sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L57800):**

  ```lm2
  image\gpu\sokol\sg_init_sampler(input_smg input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29067) · [Адаптер LMX: image.lm2:57794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57794)

  Источник: [sokol_gfx.h:6405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6405) · [Адаптер LMX: image.lm2:57794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57794)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_acf346912ad5c88d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6405 (sokol: sg_init_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6405) · [Адаптер LMX: image.lm2:57794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57794)

- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L59008)

  **Форма вызова [`sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L59008):**

  ```lm2
  image\gpu\sokol\sg_make_image(input_desc)
  ```

  <a id="worked-capi_cce7d56c35ad349b"></a>
  **Пример на LMX · `sg_make_image`**

  Соберём входные данные для `sg_make_image` в одном описании метода.

  ```lm2
  ReadSgMakeImage:
      const: @image\gpu\sokol\sg_image_desc: desc
      return: image\gpu\sokol\sg_image
      run:
          return: image\gpu\sokol\sg_make_image(desc)
  ```

  При вызове `run` получим значение типа `sg_image`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_gfx.h:29350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29350) · [Адаптер LMX: image.lm2:59003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59003)

  Источник: [sokol_gfx.h:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6298) · [Адаптер LMX: image.lm2:59003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59003)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cce7d56c35ad349b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6298 (sokol: sg_make_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6298) · [Адаптер LMX: image.lm2:59003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59003)

- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L59066)

  **Форма вызова [`sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L59066):**

  ```lm2
  image\gpu\sokol\sg_make_sampler(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29365) · [Адаптер LMX: image.lm2:59061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59061)

  Источник: [sokol_gfx.h:6299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6299) · [Адаптер LMX: image.lm2:59061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59061)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cbc97fa46b0773bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6299 (sokol: sg_make_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6299) · [Адаптер LMX: image.lm2:59061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59061)

- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L60277)

  **Форма вызова [`sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L60277):**

  ```lm2
  image\gpu\sokol\sg_uninit_image(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29145) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  Источник: [sokol_gfx.h:6410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6410) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_55480fb33cc4b4a7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6410 (sokol: sg_uninit_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6410) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L60664)

  **Форма вызова [`sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L60664):**

  ```lm2
  image\gpu\sokol\sg_uninit_sampler(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29159) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  Источник: [sokol_gfx.h:6411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6411) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf5c4c73be54a675).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6411 (sokol: sg_uninit_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6411) · [Адаптер LMX: image.lm2:60645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc` | Описание переноса/записи Sokol: исходный и целевой ресурс, область изображения и размещение данных. |
| `texture`, `img`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth` | Начало и размеры области в пикселях или текселях. src/dst относятся к исходному и целевому изображению; для 3D задаётся также глубина. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pixels` | Пиксельная память: вход для Upload/Image/SubImage, выход для Get/Read. При подключённом pixel-buffer объекте адрес может задавать смещение в этом буфере. |
| `level` | Mip-уровень, слой или грань кубической текстуры; sourceBaseLevel/sourceLevelCount задают диапазон уровней. |

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38628)

  **Форма вызова [`glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38628):**

  ```lm2
  image\gpu\sdl\glTextureSubImage1D(input_texture input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3069) · [Адаптер LMX: image.lm2:38603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38603) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_238befc4d7da98df).

  **По теме:** [DevDocs: glTextureSubImage1D](https://devdocs.io/opengl~4/gltexsubimage1d.xhtml#glTextureSubImage1D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33711)

  **Форма вызова [`glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33711):**

  ```lm2
  image\gpu\sdl\glTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7378) · [Адаптер LMX: image.lm2:33692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33692) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc5e2d2997732484).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38570)

  **Форма вызова [`glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38570):**

  ```lm2
  image\gpu\sdl\glTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3070) · [Адаптер LMX: image.lm2:38541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38541) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2bec1fa1a94467e).

  **По теме:** [DevDocs: glTextureSubImage2D](https://devdocs.io/opengl~4/gltexsubimage2d.xhtml#glTextureSubImage2D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33659)

  **Форма вызова [`glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33659):**

  ```lm2
  image\gpu\sdl\glTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7379) · [Адаптер LMX: image.lm2:33636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33636) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4531bd815a6bc28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38429)

  **Форма вызова [`glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38429):**

  ```lm2
  image\gpu\sdl\glTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3071) · [Адаптер LMX: image.lm2:38396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38396) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf682fa7f4514273).

  **По теме:** [DevDocs: glTextureSubImage3D](https://devdocs.io/opengl~4/gltexsubimage3d.xhtml#glTextureSubImage3D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33500)

  **Форма вызова [`glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33500):**

  ```lm2
  image\gpu\sdl\glTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7390) · [Адаптер LMX: image.lm2:33473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33473) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad69710383329f3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L58977)

  **Форма вызова [`sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L58977):**

  ```lm2
  image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30031) · [Адаптер LMX: image.lm2:58972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58972)

  Источник: [sokol_gfx.h:6335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6335) · [Адаптер LMX: image.lm2:58972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58972)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c78ffec26a83a3f8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6335 (sokol: sg_copy_buffer_to_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6335) · [Адаптер LMX: image.lm2:58972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58972)

- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L58987)

  **Форма вызова [`sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L58987):**

  ```lm2
  image\gpu\sokol\sg_copy_image_to_image(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30067) · [Адаптер LMX: image.lm2:58982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58982)

  Источник: [sokol_gfx.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6336) · [Адаптер LMX: image.lm2:58982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58982)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9ae0a1c3111dc8ee).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6336 (sokol: sg_copy_image_to_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6336) · [Адаптер LMX: image.lm2:58982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58982)

- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L60272)

  **Форма вызова [`sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L60272):**

  ```lm2
  image\gpu\sokol\sg_seal_image(input_img)
  ```

  <a id="worked-capi_1f2fd7aa907fe1c5"></a>
  **Пример на LMX · `sg_seal_image`**

  Посчитаем вызовы `sg_seal_image` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_seal_image(img)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gfx.h:29987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29987) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  Источник: [sokol_gfx.h:6333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6333) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f2fd7aa907fe1c5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6333 (sokol: sg_seal_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6333) · [Адаптер LMX: image.lm2:60253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L59149)

  **Форма вызова [`sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L59149):**

  ```lm2
  image\gpu\sokol\sg_write_image_transient(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29903) · [Адаптер LMX: image.lm2:59145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

  Источник: [sokol_gfx.h:6329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6329) · [Адаптер LMX: image.lm2:59145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3697aeb466c2e525).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6329 (sokol: sg_write_image_transient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6329) · [Адаптер LMX: image.lm2:59145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L59154)

  **Форма вызова [`sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L59154):**

  ```lm2
  image\gpu\sokol\sg_write_image_unsealed(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29952) · [Адаптер LMX: image.lm2:59145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

  Источник: [sokol_gfx.h:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6331) · [Адаптер LMX: image.lm2:59145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5682a9234617a733).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6331 (sokol: sg_write_image_unsealed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6331) · [Адаптер LMX: image.lm2:59145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32924)

  **Форма вызова [`glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32924):**

  ```lm2
  image\gpu\sdl\glTextureParameterIivEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7491) · [Адаптер LMX: image.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32913) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73f632c85379eb00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36546)

  **Форма вызова [`glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36546):**

  ```lm2
  image\gpu\sdl\glTextureParameterIuiv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3082) · [Адаптер LMX: image.lm2:36532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36532) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddb8099dd7330a88).

  **По теме:** [DevDocs: glTextureParameterIuiv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterIuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32948)

  **Форма вызова [`glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32948):**

  ```lm2
  image\gpu\sdl\glTextureParameterIuivEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7492) · [Адаптер LMX: image.lm2:32937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32937) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a5e192bc1902db8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L33008)

  **Форма вызова [`glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L33008):**

  ```lm2
  image\gpu\sdl\glTextureParameterf(input_texture input_pname input_param)
  ```

  <a id="worked-capi_98060faf93e8e81c"></a>
  **Пример на LMX · `glTextureParameterf`**

  Посчитаем вызовы `glTextureParameterf` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTextureParameterf(texture pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3078) · [Адаптер LMX: image.lm2:32995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32995) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98060faf93e8e81c).

  **По теме:** [DevDocs: glTextureParameterf](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L32582)

  **Форма вызова [`glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L32582):**

  ```lm2
  image\gpu\sdl\glTextureParameterfEXT(input_texture input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7372) · [Адаптер LMX: image.lm2:32571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32571) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_254d160454d5ae87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L36337)

  **Форма вызова [`glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L36337):**

  ```lm2
  image\gpu\sdl\glTextureParameterfv(input_texture input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3079) · [Адаптер LMX: image.lm2:36323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36323) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a046e2eb8223061).

  **По теме:** [DevDocs: glTextureParameterfv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L32908)

  **Форма вызова [`glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L32908):**

  ```lm2
  image\gpu\sdl\glTextureParameterfvEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7373) · [Адаптер LMX: image.lm2:32897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32897) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a83c529014e2891a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L33141)

  **Форма вызова [`glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L33141):**

  ```lm2
  image\gpu\sdl\glTextureParameteri(input_texture input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3080) · [Адаптер LMX: image.lm2:33128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33128) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c18d3d6875742974).

  **По теме:** [DevDocs: glTextureParameteri](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameteri) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L32598)

  **Форма вызова [`glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L32598):**

  ```lm2
  image\gpu\sdl\glTextureParameteriEXT(input_texture input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7374) · [Адаптер LMX: image.lm2:32587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32587) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f0ef095d9325bab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36464)

  **Форма вызова [`glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36464):**

  ```lm2
  image\gpu\sdl\glTextureParameteriv(input_texture input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3083) · [Адаптер LMX: image.lm2:36450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36450) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2db7bd4fd8ec7049).

  **По теме:** [DevDocs: glTextureParameteriv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32932)

  **Форма вызова [`glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32932):**

  ```lm2
  image\gpu\sdl\glTextureParameterivEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7375) · [Адаптер LMX: image.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32913) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2bf296c859957ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `smp` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `tex_view` | Представление текстуры, подключаемое к текущему слоту Sokol. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L58716)

  **Форма вызова [`sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L58716):**

  ```lm2
  image\gpu\sokol\sgl_disable_texture()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3957) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_gl.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_79db40655edb8ff9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:868 (sokol: sgl_disable_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L58727)

  **Форма вызова [`sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L58727):**

  ```lm2
  image\gpu\sokol\sgl_enable_texture()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3947) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_gl.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-867) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4c60d2dc2d5237eb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:867 (sokol: sgl_enable_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-867) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L57833)

  **Форма вызова [`sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L57833):**

  ```lm2
  image\gpu\sokol\sgl_texture(input_tex_view input_smp)
  ```

  <a id="worked-capi_63736a25f4896659"></a>
  **Пример на LMX · `sgl_texture`**

  Посчитаем вызовы `sgl_texture` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_texture(tex_view smp)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3967) · [Адаптер LMX: image.lm2:57827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57827)

  Источник: [sokol_gl.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:57827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57827)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_63736a25f4896659).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:869 (sokol: sgl_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:57827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57827)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit` | Текстурный слот или объект, для которого задаются/читаются координаты. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Массив координат либо буфер со смещением; size задаёт число компонентов, type — их тип, stride — шаг записи в байтах. vaobj выбирает vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42421)

  **Форма вызова [`glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42421):**

  ```lm2
  image\gpu\sdl\glVertexArrayMultiTexCoordOffsetEXT(input_vaobj input_buffer input_texunit input_size input_type input_stride input_offset)
  ```

  Источник: [SDL_opengl_glext.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7558) · [Адаптер LMX: image.lm2:42404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42404) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb5a66b9ca7cf6d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43039)

  **Форма вызова [`glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43039):**

  ```lm2
  image\gpu\sdl\glVertexArrayTexCoordOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  <a id="worked-capi_7a55b8dc5755e54f"></a>
  **Пример на LMX · `glVertexArrayTexCoordOffsetEXT`**

  Вызовем `glVertexArrayTexCoordOffsetEXT` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glVertexArrayTexCoordOffsetEXT(vaobj buffer size givenType stride offset)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:7557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7557) · [Адаптер LMX: image.lm2:43004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43004) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a55b8dc5755e54f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `level` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37143)

  **Форма вызова [`glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37143):**

  ```lm2
  image\gpu\sdl\glUnmapTexture2DINTEL(input_texture input_level)
  ```

  <a id="worked-capi_87136b564bbba322"></a>
  **Пример на LMX · `glUnmapTexture2DINTEL`**

  Посчитаем вызовы `glUnmapTexture2DINTEL` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glUnmapTexture2DINTEL(texture level)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:9589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9589) · [Адаптер LMX: image.lm2:37130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37130) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87136b564bbba322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `length`, `pointer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |
| `origtexture`, `minlevel`, `numlevels`, `minlayer`, `numlayers` | Исходная текстура и диапазоны mip-уровней/слоёв, доступные через новое представление. |

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22933)

  **Форма вызова [`glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22933):**

  ```lm2
  image\gpu\sdl\glTextureRangeAPPLE(input_target input_length input_pointer)
  ```

  <a id="worked-capi_b58885d84629ca16"></a>
  **Пример на LMX · `glTextureRangeAPPLE`**

  Посчитаем вызовы `glTextureRangeAPPLE` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTextureRangeAPPLE(target length pointer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:6244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6244) · [Адаптер LMX: image.lm2:22917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22917) · [gl.xml:25403](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b58885d84629ca16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/image.lm2#L34359)

  **Форма вызова [`glTextureView`](../../docs/core_catalog/bindings/image.lm2#L34359):**

  ```lm2
  image\gpu\sdl\glTextureView(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Источник: [SDL_opengl_glext.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2795) · [Адаптер LMX: image.lm2:34340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34340) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec77b60f321b6cf1).

  **По теме:** [DevDocs: glTextureView](https://devdocs.io/opengl~4/gltextureview.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L34382)

  **Форма вызова [`glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L34382):**

  ```lm2
  image\gpu\sdl\glTextureViewEXT(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2338) · [Адаптер LMX: image.lm2:34363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34363) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7adbfe4a5358e152).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L34394)

  **Форма вызова [`glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L34394):**

  ```lm2
  image\gpu\sdl\glTextureViewOES(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-731) · [Адаптер LMX: image.lm2:34363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34363) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40b7fa0519843a76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

**Аргументы**

Аргументов нет: метод выбирает стек матрицы текстуры для следующих матричных операций.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L58759)

  **Форма вызова [`sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L58759):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_texture()
  ```

  <a id="worked-capi_fe1209c2f68adfdf"></a>
  **Пример на LMX · `sgl_matrix_mode_texture`**

  Вызовем `sgl_matrix_mode_texture` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sokol\sgl_matrix_mode_texture()
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [sokol_gl.h:4344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4344) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_gl.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe1209c2f68adfdf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:881 (sokol: sgl_matrix_mode_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
