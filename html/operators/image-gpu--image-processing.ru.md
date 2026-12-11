# Обработка пикселей и свёртки

Обработка пикселей и свёртки — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-image-processing"></a>
## Обработка пикселей и свёртки

Операции обработки пикселей задают преобразование цветовых компонентов, таблицы значений и свёртки. Для свёртки отдельно задаются ядро и область данных; параметры обработки выбираются до команды, которая использует изображение.

<a id="family-image-processing-convolution"></a>
### Свёртки и фильтры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `image`, `row`, `column`, `span` | Ядро двумерной свёртки либо отдельные массивы строкового/столбцового ядра. Get записывает коэффициенты в выходные массивы. |
| `width`, `height`, `x`, `y` | Размеры ядра или область framebuffer, из которой оно копируется. |
| `bufSize`, `rowBufSize`, `columnBufSize` | Ёмкости выходных массивов в байтах. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15818)

  **Форма вызова [`glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15818):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter1D(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Источник: [SDL_opengl.h:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2439) · [Адаптер LMX: image.lm2:15790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15790) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40aff3262b07d807).

  **По теме:** [DevDocs: glConvolutionFilter1D](https://devdocs.io/opengl~2.1/glconvolutionfilter1d.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15752)

  **Форма вызова [`glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15752):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter1DEXT(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Источник: [SDL_opengl_glext.h:6947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6947) · [Адаптер LMX: image.lm2:15724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15724) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d65286cf25187603).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16008)

  **Форма вызова [`glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16008):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter2D(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Источник: [SDL_opengl.h:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2443) · [Адаптер LMX: image.lm2:15978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15978) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d04013a81cce44bf).

  **По теме:** [DevDocs: glConvolutionFilter2D](https://devdocs.io/opengl~2.1/glconvolutionfilter2d.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15933)

  **Форма вызова [`glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15933):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Источник: [SDL_opengl_glext.h:6948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6948) · [Адаптер LMX: image.lm2:15903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15903) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ddceb37c936c81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L14706)

  **Форма вызова [`glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L14706):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterf(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2447) · [Адаптер LMX: image.lm2:14691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14691) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f84a7c2d36311dde).

  **По теме:** [DevDocs: glConvolutionParameterf](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameterf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14687)

  **Форма вызова [`glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14687):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6949) · [Адаптер LMX: image.lm2:14672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14672) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_705e18a3c1f06665).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18021)

  **Форма вызова [`glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18021):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2450) · [Адаптер LMX: image.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17997) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb9e343117bffb09).

  **По теме:** [DevDocs: glConvolutionParameterfv](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17972)

  **Форма вызова [`glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17972):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6950) · [Адаптер LMX: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17948) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_929e63f51f3db604).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L14904)

  **Форма вызова [`glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L14904):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteri(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2453) · [Адаптер LMX: image.lm2:14889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14889) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc403473f719fa17).

  **По теме:** [DevDocs: glConvolutionParameteri](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameteri) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14885)

  **Форма вызова [`glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14885):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteriEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6951) · [Адаптер LMX: image.lm2:14870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14870) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e976906f544e5f71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18229)

  **Форма вызова [`glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18229):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2456) · [Адаптер LMX: image.lm2:18205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18205) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d4072e58145085c).

  **По теме:** [DevDocs: glConvolutionParameteriv](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18150)

  **Форма вызова [`glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18150):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6952) · [Адаптер LMX: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18126) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6289c0a44c065b7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14528)

  **Форма вызова [`glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14528):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterxOES(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5567) · [Адаптер LMX: image.lm2:14519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e8352fe355c8975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17840)

  **Форма вызова [`glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17840):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5568) · [Адаптер LMX: image.lm2:17831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17831)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8840d4e7a087860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15367)

  **Форма вызова [`glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15367):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter1D(input_target input_internalformat input_x input_y input_width)
  ```

  Источник: [SDL_opengl.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2459) · [Адаптер LMX: image.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15330) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cbd3a49d973ca3f).

  **По теме:** [DevDocs: glCopyConvolutionFilter1D](https://devdocs.io/opengl~2.1/glcopyconvolutionfilter1d.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15326)

  **Форма вызова [`glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15326):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter1DEXT(input_target input_internalformat input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:6953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6953) · [Адаптер LMX: image.lm2:15289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15289) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d446edd8910c021).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15492)

  **Форма вызова [`glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15492):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter2D(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2462) · [Адаптер LMX: image.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15471) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed0726e09e321f76).

  **По теме:** [DevDocs: glCopyConvolutionFilter2D](https://devdocs.io/opengl~2.1/glcopyconvolutionfilter2d.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15467)

  **Форма вызова [`glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15467):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter2DEXT(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6954) · [Адаптер LMX: image.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15446) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_849f3295877aab55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14267)

  **Форма вызова [`glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14267):**

  ```lm2
  image\gpu\sdl\glGetConvolutionFilter(input_target input_format input_type input_image)
  ```

  Источник: [SDL_opengl.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2466) · [Адаптер LMX: image.lm2:14250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14250) · [glGetConvolutionFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionFilter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_768535b0256e78aa).

  **По теме:** [DevDocs: glGetConvolutionFilter](https://devdocs.io/opengl~2.1/glgetconvolutionfilter.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14057)

  **Форма вызова [`glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14057):**

  ```lm2
  image\gpu\sdl\glGetConvolutionFilterEXT(input_target input_format input_type input_image)
  ```

  Источник: [SDL_opengl_glext.h:6955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6955) · [Адаптер LMX: image.lm2:14046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14046) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a17e5ea4ac650c63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17139)

  **Форма вызова [`glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17139):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterfv(input_target input_pname input_params)
  ```

  <a id="worked-capi_bc9cdc7cd83845ed"></a>
  **Пример на LMX · `glGetConvolutionParameterfv`**

  Посчитаем вызовы `glGetConvolutionParameterfv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetConvolutionParameterfv(target pname params)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2469) · [Адаптер LMX: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17115) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc9cdc7cd83845ed).

  **По теме:** [DevDocs: glGetConvolutionParameterfv](https://devdocs.io/opengl~2.1/glgetconvolutionparameter.xml#glGetConvolutionParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17076)

  **Форма вызова [`glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17076):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6956) · [Адаптер LMX: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c7cb6367c3cd4ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17533)

  **Форма вызова [`glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17533):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2472) · [Адаптер LMX: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17509) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5986d1467c9de350).

  **По теме:** [DevDocs: glGetConvolutionParameteriv](https://devdocs.io/opengl~2.1/glgetconvolutionparameter.xml#glGetConvolutionParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17376)

  **Форма вызова [`glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17376):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6957) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d166008647256215).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16885)

  **Форма вызова [`glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16885):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5574) · [Адаптер LMX: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16876)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a32c7f1052fbf2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14314)

  **Форма вызова [`glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14314):**

  ```lm2
  image\gpu\sdl\glGetSeparableFilter(input_target input_format input_type input_row input_column input_span)
  ```

  Источник: [SDL_opengl.h:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2479) · [Адаптер LMX: image.lm2:14293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14293) · [glGetSeparableFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetSeparableFilter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7266c7cf7b9aa8d0).

  **По теме:** [DevDocs: glGetSeparableFilter](https://devdocs.io/opengl~2.1/glgetseparablefilter.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14334)

  **Форма вызова [`glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14334):**

  ```lm2
  image\gpu\sdl\glGetSeparableFilterEXT(input_target input_format input_type input_row input_column input_span)
  ```

  Источник: [SDL_opengl_glext.h:6958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6958) · [Адаптер LMX: image.lm2:14319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14319) · [gl.xml:15289](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84cf2b8988aae0a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13633)

  **Форма вызова [`glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13633):**

  ```lm2
  image\gpu\sdl\glGetnConvolutionFilter(input_target input_format input_type input_bufSize input_image)
  ```

  Источник: [SDL_opengl_glext.h:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3134) · [Адаптер LMX: image.lm2:13620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13620) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09287445bf02503e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13642)

  **Форма вызова [`glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13642):**

  ```lm2
  image\gpu\sdl\glGetnConvolutionFilterARB(input_target input_format input_type input_bufSize input_image)
  ```

  Источник: [SDL_opengl_glext.h:4275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4275) · [Адаптер LMX: image.lm2:13620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13620) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e978c02a04888c77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13736)

  **Форма вызова [`glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13736):**

  ```lm2
  image\gpu\sdl\glGetnSeparableFilter(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Источник: [SDL_opengl_glext.h:3135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3135) · [Адаптер LMX: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13717) · [gl.xml:16388](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16388)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05bcda8aa4c316a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13748)

  **Форма вызова [`glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13748):**

  ```lm2
  image\gpu\sdl\glGetnSeparableFilterARB(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Источник: [SDL_opengl_glext.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4276) · [Адаптер LMX: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13717) · [gl.xml:16399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7c8d229ab5d70f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16048)

  **Форма вызова [`glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16048):**

  ```lm2
  image\gpu\sdl\glSeparableFilter2D(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Источник: [SDL_opengl.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2475) · [Адаптер LMX: image.lm2:16013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16013) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_313fef4d55f82327).

  **По теме:** [DevDocs: glSeparableFilter2D](https://devdocs.io/opengl~2.1/glseparablefilter2d.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15973)

  **Форма вызова [`glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15973):**

  ```lm2
  image\gpu\sdl\glSeparableFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Источник: [SDL_opengl_glext.h:6959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6959) · [Адаптер LMX: image.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15938) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04e50cdbafe31358).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-statistics"></a>
### Гистограммы и диапазоны

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `width` | Число столбцов гистограммы. |
| `sink`, `reset` | sink прекращает дальнейшую обработку после накопления статистики; reset очищает её после чтения. |
| `values`, `bufSize` | Выходные счётчики/минимумы/максимумы и ёмкость массива в байтах. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L12839)

  **Форма вызова [`glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L12839):**

  ```lm2
  image\gpu\sdl\glGetHistogram(input_target input_reset input_format input_type input_values)
  ```

  Источник: [SDL_opengl.h:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2414) · [Адаптер LMX: image.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12819) · [glGetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_939bea9051aaa795).

  **По теме:** [DevDocs: glGetHistogram](https://devdocs.io/opengl~2.1/glgethistogram.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L12805)

  **Форма вызова [`glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L12805):**

  ```lm2
  image\gpu\sdl\glGetHistogramEXT(input_target input_reset input_format input_type input_values)
  ```

  Источник: [SDL_opengl_glext.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7969) · [Адаптер LMX: image.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12792) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f5069c7c43b3b0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17148)

  **Форма вызова [`glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17148):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2418) · [Адаптер LMX: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17115) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c17ee84cddc64b60).

  **По теме:** [DevDocs: glGetHistogramParameterfv](https://devdocs.io/opengl~2.1/glgethistogramparameter.xml#glGetHistogramParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17083)

  **Форма вызова [`glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17083):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7970) · [Адаптер LMX: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41f3625c54cead90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17542)

  **Форма вызова [`glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17542):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2421) · [Адаптер LMX: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17509) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fe47eaa352910d1).

  **По теме:** [DevDocs: glGetHistogramParameteriv](https://devdocs.io/opengl~2.1/glgethistogramparameter.xml#glGetHistogramParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17398)

  **Форма вызова [`glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17398):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7971) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb9cc84a91766b04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16892)

  **Форма вызова [`glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16892):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5575) · [Адаптер LMX: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16876)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb7077d2a8c88bba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L12757)

  **Форма вызова [`glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L12757):**

  ```lm2
  image\gpu\sdl\glGetnHistogram(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3136) · [Адаптер LMX: image.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7172b5d1641f9bb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L12767)

  **Форма вызова [`glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L12767):**

  ```lm2
  image\gpu\sdl\glGetnHistogramARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:4277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4277) · [Адаптер LMX: image.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57b9f7c7f5b17350).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glHistogram`](../../docs/core_catalog/bindings/image.lm2#L21964)

  **Форма вызова [`glHistogram`](../../docs/core_catalog/bindings/image.lm2#L21964):**

  ```lm2
  image\gpu\sdl\glHistogram(input_target input_width input_internalformat input_sink)
  ```

  Источник: [SDL_opengl.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2409) · [Адаптер LMX: image.lm2:21947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21947) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fe9615a59bc5cb2).

  **По теме:** [DevDocs: glHistogram](https://devdocs.io/opengl~2.1/glhistogram.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L21943)

  **Форма вызова [`glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L21943):**

  ```lm2
  image\gpu\sdl\glHistogramEXT(input_target input_width input_internalformat input_sink)
  ```

  Источник: [SDL_opengl_glext.h:7975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7975) · [Адаптер LMX: image.lm2:21926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21926) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea3dfdc3552995d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinmax`](../../docs/core_catalog/bindings/image.lm2#L13420)

  **Форма вызова [`glMinmax`](../../docs/core_catalog/bindings/image.lm2#L13420):**

  ```lm2
  image\gpu\sdl\glMinmax(input_target input_internalformat input_sink)
  ```

  Источник: [SDL_opengl.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2424) · [Адаптер LMX: image.lm2:13406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13406) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0f256639ddb9fbe).

  **По теме:** [DevDocs: glMinmax](https://devdocs.io/opengl~2.1/glminmax.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L13402)

  **Форма вызова [`glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L13402):**

  ```lm2
  image\gpu\sdl\glMinmaxEXT(input_target input_internalformat input_sink)
  ```

  Источник: [SDL_opengl_glext.h:7976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7976) · [Адаптер LMX: image.lm2:13388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13388) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61398d2bfaa869c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L5423)

  **Форма вызова [`glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L5423):**

  ```lm2
  image\gpu\sdl\glResetHistogram(input_target)
  ```

  Источник: [SDL_opengl.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2412) · [Адаптер LMX: image.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5418) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4210f0808a6fbf7e).

  **По теме:** [DevDocs: glResetHistogram](https://devdocs.io/opengl~2.1/glresethistogram.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L5409)

  **Форма вызова [`glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L5409):**

  ```lm2
  image\gpu\sdl\glResetHistogramEXT(input_target)
  ```

  Источник: [SDL_opengl_glext.h:7977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7977) · [Адаптер LMX: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae788baa96c3548b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L5428)

  **Форма вызова [`glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L5428):**

  ```lm2
  image\gpu\sdl\glResetMinmax(input_target)
  ```

  <a id="worked-capi_bb0959f3bb3cfce5"></a>
  **Пример на LMX · `glResetMinmax`**

  Вызовем `glResetMinmax` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glResetMinmax(target)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2427) · [Адаптер LMX: image.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5418) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0959f3bb3cfce5).

  **По теме:** [DevDocs: glResetMinmax](https://devdocs.io/opengl~2.1/glresetminmax.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L5414)

  **Форма вызова [`glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L5414):**

  ```lm2
  image\gpu\sdl\glResetMinmaxEXT(input_target)
  ```

  Источник: [SDL_opengl_glext.h:7978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7978) · [Адаптер LMX: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76c5236f06ac26e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-lookup"></a>
### Таблицы компонентов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `map` | Выбираемая таблица отображения компонентов. |
| `values`, `mapsize`, `size`, `bufSize` | Массив значений и число элементов; bufSize ограничивает выходной буфер в байтах. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L26021)

  **Форма вызова [`glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L26021):**

  ```lm2
  image\gpu\sdl\glGetPixelMapfv(input_map input_values)
  ```

  <a id="worked-capi_45c673fec975d461"></a>
  **Пример на LMX · `glGetPixelMapfv`**

  Посчитаем вызовы `glGetPixelMapfv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetPixelMapfv(map values)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1245) · [Адаптер LMX: image.lm2:26012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26012) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45c673fec975d461).

  **По теме:** [DevDocs: glGetPixelMapfv](https://devdocs.io/opengl~2.1/glgetpixelmap.xml#glGetPixelMapfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L26187)

  **Форма вызова [`glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L26187):**

  ```lm2
  image\gpu\sdl\glGetPixelMapuiv(input_map input_values)
  ```

  Источник: [SDL_opengl.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1246) · [Адаптер LMX: image.lm2:26178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26178) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8700688760903394).

  **По теме:** [DevDocs: glGetPixelMapuiv](https://devdocs.io/opengl~2.1/glgetpixelmap.xml#glGetPixelMapuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L26213)

  **Форма вызова [`glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L26213):**

  ```lm2
  image\gpu\sdl\glGetPixelMapusv(input_map input_values)
  ```

  Источник: [SDL_opengl.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1247) · [Адаптер LMX: image.lm2:26204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26204) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98aec06c4b3813ff).

  **По теме:** [DevDocs: glGetPixelMapusv](https://devdocs.io/opengl~2.1/glgetpixelmap.xml#glGetPixelMapusv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L21363)

  **Форма вызова [`glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L21363):**

  ```lm2
  image\gpu\sdl\glGetPixelMapxv(input_map input_size input_values)
  ```

  Источник: [SDL_opengl_glext.h:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5579) · [Адаптер LMX: image.lm2:21354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21354) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1e8290b500a2a44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L22995)

  **Форма вызова [`glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L22995):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapfv(input_map input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3129) · [Адаптер LMX: image.lm2:22986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec15b63cadc7905b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L23002)

  **Форма вызова [`glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L23002):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapfvARB(input_map input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:4270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4270) · [Адаптер LMX: image.lm2:22986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1307e4bea448ae19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23016)

  **Форма вызова [`glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23016):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapuiv(input_map input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3130) · [Адаптер LMX: image.lm2:23007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23007) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bef97d82982a826).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L23023)

  **Форма вызова [`glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L23023):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapuivARB(input_map input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:4271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4271) · [Адаптер LMX: image.lm2:23007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23007) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54e6af7a3ad66d25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23063)

  **Форма вызова [`glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23063):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapusv(input_map input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:3131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3131) · [Адаптер LMX: image.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23054) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3d4dd8be23b211e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L23070)

  **Форма вызова [`glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L23070):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapusvARB(input_map input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4272) · [Адаптер LMX: image.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23054) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efaa756d2519c1ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23149)

  **Форма вызова [`glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23149):**

  ```lm2
  image\gpu\sdl\glPixelMapfv(input_map input_mapsize input_values)
  ```

  Источник: [SDL_opengl.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1238) · [Адаптер LMX: image.lm2:23138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23138) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bcb0527f88e3bab6).

  **По теме:** [DevDocs: glPixelMapfv](https://devdocs.io/opengl~2.1/glpixelmap.xml#glPixelMapfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23199)

  **Форма вызова [`glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23199):**

  ```lm2
  image\gpu\sdl\glPixelMapuiv(input_map input_mapsize input_values)
  ```

  Источник: [SDL_opengl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1240) · [Адаптер LMX: image.lm2:23188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23188) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c38cc7f025dd3a6).

  **По теме:** [DevDocs: glPixelMapuiv](https://devdocs.io/opengl~2.1/glpixelmap.xml#glPixelMapuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23244)

  **Форма вызова [`glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23244):**

  ```lm2
  image\gpu\sdl\glPixelMapusv(input_map input_mapsize input_values)
  ```

  Источник: [SDL_opengl.h:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1242) · [Адаптер LMX: image.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23233) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b54218d1b1750353).

  **По теме:** [DevDocs: glPixelMapusv](https://devdocs.io/opengl~2.1/glpixelmap.xml#glPixelMapusv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L21431)

  **Форма вызова [`glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L21431):**

  ```lm2
  image\gpu\sdl\glPixelMapx(input_map input_size input_values)
  ```

  Источник: [SDL_opengl_glext.h:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5599) · [Адаптер LMX: image.lm2:21422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9a92b29c4c85b5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L18692)

  **Форма вызова [`glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L18692):**

  ```lm2
  image\gpu\sdl\glPixelTransferf(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1235) · [Адаптер LMX: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18656) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_639f962e5343818d).

  **По теме:** [DevDocs: glPixelTransferf](https://devdocs.io/opengl~2.1/glpixeltransfer.xml#glPixelTransferf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L19228)

  **Форма вызова [`glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L19228):**

  ```lm2
  image\gpu\sdl\glPixelTransferi(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1236) · [Адаптер LMX: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19193) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f52509aa5460466).

  **По теме:** [DevDocs: glPixelTransferi](https://devdocs.io/opengl~2.1/glpixeltransfer.xml#glPixelTransferi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L18462)

  **Форма вызова [`glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L18462):**

  ```lm2
  image\gpu\sdl\glPixelTransferxOES(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5601) · [Адаптер LMX: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18437) · [gl.xml:20293](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20293)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc212fed5b1b98ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-combine"></a>
### Комбинирование и частота shading

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `stage`, `portion`, `variable`, `input`, `mapping`, `componentUsage` | Этап register-combiner, RGB/alpha-часть, входная переменная, источник и способ преобразования его компонентов. |
| `abOutput`, `cdOutput`, `sumOutput`, `abDotProduct`, `cdDotProduct`, `muxSum`, `scale`, `bias` | Регистры результатов AB/CD/суммы, включение скалярного произведения/выбора и масштаб/смещение результата. |
| `rate`, `rates`, `shadingRates`, `combinerOp0`, `combinerOp1` | Частота shading и операции её сочетания с другими источниками частоты. |
| `texture`, `target`, `attachment`, `baseLayer`, `numLayers`, `texelWidth`, `texelHeight` | Текстура частоты shading, её подключение/слои и размер экранной области, обслуживаемой одним текселем. |
| `first`, `count`, `maxCount`, `index`, `entry`, `viewport`, `samples`, `locations`, `location`, `order` | Диапазон записей таблицы частот/положений, viewport, число отсчётов и порядок их обработки. |
| `pname`, `param`, `params`, `synchronize` | Выбранный параметр и значение либо запрос синхронизации изменения частоты shading. |

- [`image\gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9424)

  **Форма вызова [`glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9424):**

  ```lm2
  image\gpu\sdl\glBindShadingRateImageNV(input_texture)
  ```

  Источник: [SDL_opengl_glext.h:11468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11468) · [Адаптер LMX: image.lm2:9419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b982f68bbef9f9a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5224)

  **Форма вызова [`glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5224):**

  ```lm2
  image\gpu\sdl\glCombinerInputNV(input_stage input_portion input_variable input_input input_mapping input_componentUsage)
  ```

  Источник: [SDL_opengl_glext.h:11284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11284) · [Адаптер LMX: image.lm2:5209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5209) · [gl.xml:9327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9327)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62d183c7a2e39294).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L13481)

  **Форма вызова [`glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L13481):**

  ```lm2
  image\gpu\sdl\glCombinerOutputNV(input_stage input_portion input_abOutput input_cdOutput input_sumOutput input_scale input_bias input_abDotProduct input_cdDotProduct input_muxSum)
  ```

  Источник: [SDL_opengl_glext.h:11285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11285) · [Адаптер LMX: image.lm2:13458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13458) · [gl.xml:9337](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9337)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1fd5cb6d9c29467).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18594)

  **Форма вызова [`glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18594):**

  ```lm2
  image\gpu\sdl\glCombinerParameterfNV(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:11281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11281) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64e9b6a94049f8ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L26594)

  **Форма вызова [`glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L26594):**

  ```lm2
  image\gpu\sdl\glCombinerParameterfvNV(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11280) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9643569bac36c28c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19127)

  **Форма вызова [`glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19127):**

  ```lm2
  image\gpu\sdl\glCombinerParameteriNV(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:11283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11283) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840088f3f84e6c0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26842)

  **Форма вызова [`glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26842):**

  ```lm2
  image\gpu\sdl\glCombinerParameterivNV(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11282) · [Адаптер LMX: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b50d6fc8c9590903).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17944)

  **Форма вызова [`glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17944):**

  ```lm2
  image\gpu\sdl\glCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11302) · [Адаптер LMX: image.lm2:17935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17935) · [gl.xml:9375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1a858cfaa05ed5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5550)

  **Форма вызова [`glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5550):**

  ```lm2
  image\gpu\sdl\glFinalCombinerInputNV(input_variable input_input input_mapping input_componentUsage)
  ```

  Источник: [SDL_opengl_glext.h:11286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11286) · [Адаптер LMX: image.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5539) · [gl.xml:12143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be47580ac1a5841b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L16546)

  **Форма вызова [`glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L16546):**

  ```lm2
  image\gpu\sdl\glFramebufferShadingRateEXT(input_target input_attachment input_texture input_baseLayer input_numLayers input_texelWidth input_texelHeight)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1458) · [Адаптер LMX: image.lm2:16529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af708810269fcf8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13519)

  **Форма вызова [`glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13519):**

  ```lm2
  image\gpu\sdl\glGetCombinerInputParameterfvNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11287) · [Адаптер LMX: image.lm2:13506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13506) · [gl.xml:13375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65527b1e15a0f5f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13537)

  **Форма вызова [`glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13537):**

  ```lm2
  image\gpu\sdl\glGetCombinerInputParameterivNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11288) · [Адаптер LMX: image.lm2:13524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13524) · [gl.xml:13384](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13384)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71fdaccbf436811b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L14104)

  **Форма вызова [`glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L14104):**

  ```lm2
  image\gpu\sdl\glGetCombinerOutputParameterfvNV(input_stage input_portion input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11289) · [Адаптер LMX: image.lm2:14093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14093) · [gl.xml:13393](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_477800a4ae851fe7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L14158)

  **Форма вызова [`glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L14158):**

  ```lm2
  image\gpu\sdl\glGetCombinerOutputParameterivNV(input_stage input_portion input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11290) · [Адаптер LMX: image.lm2:14147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14147) · [gl.xml:13401](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5fe6c3136cc2555).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17031)

  **Форма вызова [`glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17031):**

  ```lm2
  image\gpu\sdl\glGetCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11303) · [Адаптер LMX: image.lm2:17022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17022) · [gl.xml:13409](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05416912b76b5760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17229)

  **Форма вызова [`glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17229):**

  ```lm2
  image\gpu\sdl\glGetFinalCombinerInputParameterfvNV(input_variable input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11291) · [Адаптер LMX: image.lm2:17220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17220) · [gl.xml:13627](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a7fb044682ef5b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17654)

  **Форма вызова [`glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17654):**

  ```lm2
  image\gpu\sdl\glGetFinalCombinerInputParameterivNV(input_variable input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11292) · [Адаптер LMX: image.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17645) · [gl.xml:13634](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61feee5aa2ba2947).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L30097)

  **Форма вызова [`glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L30097):**

  ```lm2
  image\gpu\sdl\glGetFragmentShadingRatesEXT(input_samples input_maxCount input_count input_shadingRates)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1455) · [Адаптер LMX: image.lm2:30086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30086) · [gl.xml:13745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9894eda024408d28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43906)

  **Форма вызова [`glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43906):**

  ```lm2
  image\gpu\sdl\glGetShadingRateImagePaletteNV(input_viewport input_entry input_rate)
  ```

  Источник: [SDL_opengl_glext.h:11469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11469) · [Адаптер LMX: image.lm2:43897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43897) · [gl.xml:15336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_561bc821ce1409b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L25156)

  **Форма вызова [`glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L25156):**

  ```lm2
  image\gpu\sdl\glGetShadingRateSampleLocationivNV(input_rate input_samples input_index input_location)
  ```

  Источник: [SDL_opengl_glext.h:11470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11470) · [Адаптер LMX: image.lm2:25145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25145) · [gl.xml:15342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26255f9ccbabb0ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L4655)

  **Форма вызова [`glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L4655):**

  ```lm2
  image\gpu\sdl\glShadingRateCombinerOpsEXT(input_combinerOp0 input_combinerOp1)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1457) · [Адаптер LMX: image.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4648) · [gl.xml:23493](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a149192578203b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5121)

  **Форма вызова [`glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5121):**

  ```lm2
  image\gpu\sdl\glShadingRateEXT(input_rate)
  ```

  <a id="worked-capi_6bccf0425a7f1d97"></a>
  **Пример на LMX · `glShadingRateEXT`**

  Посчитаем вызовы `glShadingRateEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glShadingRateEXT(rate)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengles2_gl2ext.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1456) · [Адаптер LMX: image.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5116) · [gl.xml:23489](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23489)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bccf0425a7f1d97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L3799)

  **Форма вызова [`glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L3799):**

  ```lm2
  image\gpu\sdl\glShadingRateImageBarrierNV(input_synchronize)
  ```

  Источник: [SDL_opengl_glext.h:11471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11471) · [Адаптер LMX: image.lm2:3794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3794) · [gl.xml:23498](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb19b50f5ad21e88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43433)

  **Форма вызова [`glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43433):**

  ```lm2
  image\gpu\sdl\glShadingRateImagePaletteNV(input_viewport input_first input_count input_rates)
  ```

  Источник: [SDL_opengl_glext.h:11472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11472) · [Адаптер LMX: image.lm2:43422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43422) · [gl.xml:23506](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c018dd4d1ecd9026).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5126)

  **Форма вызова [`glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5126):**

  ```lm2
  image\gpu\sdl\glShadingRateQCOM(input_rate)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3949) · [Адаптер LMX: image.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5116) · [gl.xml:23502](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b24c7880724e3f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L25625)

  **Форма вызова [`glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L25625):**

  ```lm2
  image\gpu\sdl\glShadingRateSampleOrderCustomNV(input_rate input_samples input_locations)
  ```

  Источник: [SDL_opengl_glext.h:11474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11474) · [Адаптер LMX: image.lm2:25616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25616) · [gl.xml:23517](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e87cb3adc043e94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5037)

  **Форма вызова [`glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5037):**

  ```lm2
  image\gpu\sdl\glShadingRateSampleOrderNV(input_order)
  ```

  Источник: [SDL_opengl_glext.h:11473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11473) · [Адаптер LMX: image.lm2:5032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5032) · [gl.xml:23513](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23513)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_671f932b99c3ebd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-transfer"></a>
### Размещение, чтение и копирование пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pname`, `param` | Правило pixel-store, например выравнивание строк, и его значение. |
| `x`, `y`, `width`, `height` | Область исходного framebuffer. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Пиксельная память или адрес буфера и доступный размер в байтах. Read заполняет назначение; PixelDataRange описывает диапазон клиентской памяти. |

- [`image\gpu\glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L28405)

  **Форма вызова [`glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L28405):**

  ```lm2
  image\gpu\sdl\glCopyPixels(input_x input_y input_width input_height input_type)
  ```

  Источник: [SDL_opengl.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1263) · [Адаптер LMX: image.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28387) · [glCopyPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddd7d7463f7e591e).

  **По теме:** [DevDocs: glCopyPixels](https://devdocs.io/opengl~2.1/glcopypixels.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L22926)

  **Форма вызова [`glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L22926):**

  ```lm2
  image\gpu\sdl\glPixelDataRangeNV(input_target input_length input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:11129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11129) · [Адаптер LMX: image.lm2:22917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22917) · [gl.xml:20203](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_993043cf9982003b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L18683)

  **Форма вызова [`glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L18683):**

  ```lm2
  image\gpu\sdl\glPixelStoref(input_pname input_param)
  ```

  <a id="worked-capi_9876334cf0c2d219"></a>
  **Пример на LMX · `glPixelStoref`**

  Посчитаем вызовы `glPixelStoref` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPixelStoref(pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1232) · [Адаптер LMX: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18656) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9876334cf0c2d219).

  **По теме:** [DevDocs: glPixelStoref](https://devdocs.io/opengl~4/glpixelstore.xhtml#glPixelStoref) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L19219)

  **Форма вызова [`glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L19219):**

  ```lm2
  image\gpu\sdl\glPixelStorei(input_pname input_param)
  ```

  Источник: [SDL_opengl.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1233) · [Адаптер LMX: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19193) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c8c9a7d05d8bd2d).

  **По теме:** [DevDocs: glPixelStorei](https://devdocs.io/opengl~4/glpixelstore.xhtml#glPixelStorei) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L18456)

  **Форма вызова [`glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L18456):**

  ```lm2
  image\gpu\sdl\glPixelStorex(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5600) · [Адаптер LMX: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18437) · [gl.xml:20251](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41b219d463ccaf39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L28558)

  **Форма вызова [`glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L28558):**

  ```lm2
  image\gpu\sdl\glReadPixels(input_x input_y input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1254) · [Адаптер LMX: image.lm2:28529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28529) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86d327e64961b097).

  **По теме:** [DevDocs: glReadPixels](https://devdocs.io/opengl~4/glreadpixels.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L28441)

  **Форма вызова [`glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L28441):**

  ```lm2
  image\gpu\sdl\glReadnPixels(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:3125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3125) · [Адаптер LMX: image.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28410) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6875f23c624c554a).

  **По теме:** [DevDocs: glReadnPixels](https://devdocs.io/opengl~4/glreadpixels.xhtml#glReadnPixels) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L28465)

  **Форма вызова [`glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L28465):**

  ```lm2
  image\gpu\sdl\glReadnPixelsARB(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4261) · [Адаптер LMX: image.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28410) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abd22a11d5ddb20d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L28500)

  **Форма вызова [`glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L28500):**

  ```lm2
  image\gpu\sdl\glReadnPixelsEXT(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1777) · [Адаптер LMX: image.lm2:28469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28469) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66af7b5d8741ccd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L28524)

  **Форма вызова [`glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L28524):**

  ```lm2
  image\gpu\sdl\glReadnPixelsKHR(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:28469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28469) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_496d7d311e921bb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-transform"></a>
### Преобразования и масштаб пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `factor`, `xfactor`, `yfactor` | Коэффициент передачи компонента либо независимый масштаб пикселей по двум осям. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7137)

  **Форма вызова [`glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7137):**

  ```lm2
  image\gpu\sdl\glFrameZoomSGIX(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:12732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12732) · [Адаптер LMX: image.lm2:7132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7132) · [gl.xml:12441](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dd99b4e16c8c64a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17111)

  **Форма вызова [`glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17111):**

  ```lm2
  image\gpu\sdl\glGetPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8253) · [Адаптер LMX: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55daccdc90d9ab30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17426)

  **Форма вызова [`glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17426):**

  ```lm2
  image\gpu\sdl\glGetPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8252) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e89b2421ef0e9eaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14636)

  **Форма вызова [`glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14636):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterfEXT(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:8249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8249) · [Адаптер LMX: image.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14620)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25a7fe56e5a9e1a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17993)

  **Форма вызова [`glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17993):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8251) · [Адаптер LMX: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76a84020b9e8c75f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14821)

  **Форма вызова [`glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14821):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameteriEXT(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:8248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8248) · [Адаптер LMX: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c5afae256bc4a8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18171)

  **Форма вызова [`glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18171):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8250) · [Адаптер LMX: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b37831c45480ef1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L6684)

  Растровые function

  **Форма вызова [`glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L6684):**

  ```lm2
  image\gpu\sdl\glPixelZoom(input_xfactor input_yfactor)
  ```

  <a id="worked-capi_d7f39706bcc5ff65"></a>
  **Пример на LMX · `glPixelZoom`**

  Посчитаем вызовы `glPixelZoom` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPixelZoom(xfactor yfactor)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1226) · [Адаптер LMX: image.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6676) · [SDL_opengl.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1230) · [Адаптер LMX: image.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7f39706bcc5ff65).

  **По теме:** [DevDocs: glPixelZoom](https://devdocs.io/opengl~2.1/glpixelzoom.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L5852)

  **Форма вызова [`glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L5852):**

  ```lm2
  image\gpu\sdl\glPixelZoomxOES(input_xfactor input_yfactor)
  ```

  Источник: [SDL_opengl_glext.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5602) · [Адаптер LMX: image.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5845) · [gl.xml:20330](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ebfab6832e113a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
