# Кадровые буферы и render targets

Кадровые буферы и render targets — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56224) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-framebuffers"></a>
## Кадровые буферы и render targets

Framebuffer определяет, куда попадают цвет, глубина и stencil. Подключите изображения или renderbuffer, проверьте комплектность и начните проход рисования. После завершения результат можно показать, скопировать или использовать как текстуру.

Например, первый проход рисует сцену в текстуру, а второй использует её как входное изображение. Цель первого прохода и вход второго должны ссылаться на согласованный ресурс.

<a id="family-framebuffers-pass"></a>
### Начало прохода и выбор цели

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `fb`, `renderbuffer`, `renderbuffers`, `target`, `renderbuffertarget` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `renderer`, `command_buffer`, `render_pass`, `pass`, `desc` | Renderer/командный буфер и описание начинаемого графического прохода. |
| `color_target_infos`, `num_color_targets`, `depth_stencil_target_info` | Массив цветовых целей и его длина, отдельное описание цели depth/stencil. |
| `texture`, `image`, `attachment`, `texunit` | Изображение/текстура, точка подключения framebuffer и текстурный слот. |
| `width`, `height`, `internalformat`, `samples`, `colorSamples`, `coverageSamples`, `storageSamples` | Размеры и формат хранения; разные sample-параметры задают количество цветовых, coverage- или storage-отсчётов. |
| `n`, `maxRenderbuffers`, `numRenderbuffers`, `pname`, `params` | Количество объектов/ёмкость списка и выходное число либо выбранное свойство renderbuffer. |

- [`image\gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L45663)

  Начинает этап рендеринга командного buffer.

  **Результат:** handle прохода рендеринга.

  **Форма вызова [`SDL_BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L45663):**

  ```lm2
  image\gpu\sdl\BeginGPURenderPass(input_command_buffer input_color_target_infos input_num_color_targets input_depth_stencil_target_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проход рендеринга состоит из набора подресурсов texture (или срезов глубины в случае трехмерной texture), которые будут визуализированы во время прохода рендеринга, а также соответствующих значений очистки и операций загрузки/сохранения. Все операции, связанные с графическими конвейерами, должны выполняться внутри прохода рендеринга. Окно просмотра по умолчанию и состояние ножниц устанавливаются автоматически при вызове этого метода. Вы не можете начать следующий этап рендеринга, а также начать этап вычислений или копирования, пока не завершите этап рендеринга.

  Использование SDL_GPU_LOADOP_LOAD до того, как какое-либо содержимое будет записано в субресурс texture, приведет к неопределенному поведению. SDL_GPU_LOADOP_CLEAR установит для содержимого подресурса texture одно значение перед выполнением рендеринга. Можно выполнить пустой проход рендеринга с использованием SDL_GPU_STOREOP_STORE для очистки texture, но в целом лучше думать об очистке не как о независимой операции, а как о чем-то, что делается в начале прохода рендеринга.

  Проход рендеринга

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_EndGPURenderPass

  </details>

  **Реализация C:** [SDL_gpu.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1784)

  Источник: [SDL_gpu.c:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1782) · [SDL_gpu.h:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3251) · [Адаптер LMX: image.lm2:45648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45648)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb2725d3f8435997).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BeginGPURenderPass](https://wiki.libsdl.org/SDL3/SDL_BeginGPURenderPass) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L48707)

  Завершает данный проход рендеринга.

  **Форма вызова [`SDL_EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L48707):**

  ```lm2
  image\gpu\sdl\EndGPURenderPass(input_render_pass)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Состояние всей связанной графики в command buffer прохода рендеринга не установлено. handle прохода рендеринга теперь недействителен.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2433)

  Источник: [SDL_gpu.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3651) · [Адаптер LMX: image.lm2:48702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48702) · [SDL_gpu.h:3661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3661) · [Адаптер LMX: image.lm2:48702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de3cdba1bbe747e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_EndGPURenderPass](https://wiki.libsdl.org/SDL3/SDL_EndGPURenderPass) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L48822)

  Получите текущую render target.

  **Результат:** текущая render target или NULL для render target по умолчанию.

  **Форма вызова [`SDL_GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L48822):**

  ```lm2
  image\gpu\sdl\GetRenderTarget(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  render target по умолчанию является окно, для которого был создан модуль рендеринга, и здесь указывается NULL.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderTarget

  </details>

  **Реализация C:** [SDL_render.c:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2832)

  Источник: [SDL_render.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1514) · [Адаптер LMX: image.lm2:48815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48815) · [SDL_render.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1529) · [Адаптер LMX: image.lm2:48815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48815)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d82169afd5d03a4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderTarget](https://wiki.libsdl.org/SDL3/SDL_GetRenderTarget) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L46987)

  Установите texture в качестве текущей цели рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L46987):**

  ```lm2
  image\gpu\sdl\SetRenderTarget(input_renderer input_texture)
  ```

  <a id="worked-capi_deab1c7bf09c9096"></a>
  **Пример на LMX · `SDL_SetRenderTarget`**

  Сохраним ответ `SetRenderTarget` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetRenderTarget(renderer texture)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  render target по умолчанию является окно, для которого был создан модуль рендеринга.
  Чтобы остановить рендеринг в texture и снова рендерить в окне, вызовите эту function с NULL `texture`.

  Viewport, клипрект, масштаб и логическое представление уникальны для каждой render target. function получения и установки для этих состояний применяются к текущей render target, установленной этой function, и эти состояния сохраняются для каждой цели при изменении текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderTarget

  </details>

  **Реализация C:** [SDL_render.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2776)

  Источник: [SDL_render.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1487) · [Адаптер LMX: image.lm2:46977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46977) · [SDL_render.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1512) · [Адаптер LMX: image.lm2:46977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46977)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_deab1c7bf09c9096).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderTarget](https://wiki.libsdl.org/SDL3/SDL_SetRenderTarget) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L48183)

  **Форма вызова [`glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L48183):**

  ```lm2
  image\gpu\sdl\glApplyFramebufferAttachmentCMAAINTEL()
  ```

  Источник: [SDL_opengl_glext.h:9574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9574) · [Адаптер LMX: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15e5e6b92e77abd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23546)

  **Форма вызова [`glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23546):**

  ```lm2
  image\gpu\sdl\glBindFramebuffer(input_target input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1567) · [Адаптер LMX: image.lm2:23539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23539) · [glBindFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d410ff438b9f0b2).

  **По теме:** [DevDocs: glBindFramebuffer](https://devdocs.io/opengl~4/glbindframebuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23552)

  **Форма вызова [`glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23552):**

  ```lm2
  image\gpu\sdl\glBindFramebufferEXT(input_target input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:7783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7783) · [Адаптер LMX: image.lm2:23539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23539) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d91064ebe619ae00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L23739)

  **Форма вызова [`glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L23739):**

  ```lm2
  image\gpu\sdl\glBindRenderbuffer(input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1561) · [Адаптер LMX: image.lm2:23732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23732) · [glBindRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfb31b79733a37ce).

  **По теме:** [DevDocs: glBindRenderbuffer](https://devdocs.io/opengl~4/glbindrenderbuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23745)

  **Форма вызова [`glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23745):**

  ```lm2
  image\gpu\sdl\glBindRenderbufferEXT(input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7777) · [Адаптер LMX: image.lm2:23732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23732) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e37919db508bf8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30501)

  **Форма вызова [`glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30501):**

  ```lm2
  image\gpu\sdl\glCreateRenderbuffers(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3057) · [Адаптер LMX: image.lm2:30494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30494) · [glCreateRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateRenderbuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61e1148682aa8049).

  **По теме:** [DevDocs: glCreateRenderbuffers](https://devdocs.io/opengl~4/glcreaterenderbuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30934)

  **Форма вызова [`glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30934):**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffers(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1562) · [Адаптер LMX: image.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30927) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a8c86fb9fb45894).

  **По теме:** [DevDocs: glDeleteRenderbuffers](https://devdocs.io/opengl~4/gldeleterenderbuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30940)

  **Форма вызова [`glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30940):**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:7778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7778) · [Адаптер LMX: image.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30927) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a285cccb48e9b768).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13363)

  **Форма вызова [`glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13363):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetRenderbufferStorageOES(input_target input_image)
  ```

  Источник: [SDL_opengles2_gl2ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:13356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13356) · [gl.xml:11707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11daae99cf22dae7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45505)

  **Форма вызова [`glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45505):**

  ```lm2
  image\gpu\sdl\glExtGetRenderbuffersQCOM(input_renderbuffers input_maxRenderbuffers input_numRenderbuffers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3860) · [Адаптер LMX: image.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45496) · [gl.xml:12063](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a370732a1cccf40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L13832)

  **Форма вызова [`glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L13832):**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbuffer(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1574) · [Адаптер LMX: image.lm2:13820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13820) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb7a16abd73db056).

  **По теме:** [DevDocs: glFramebufferRenderbuffer](https://devdocs.io/opengl~4/glframebufferrenderbuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13841)

  **Форма вызова [`glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13841):**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbufferEXT(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7790) · [Адаптер LMX: image.lm2:13820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13820) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7645fef67e635d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30507)

  **Форма вызова [`glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30507):**

  ```lm2
  image\gpu\sdl\glGenRenderbuffers(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1563) · [Адаптер LMX: image.lm2:30494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30494) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab76b35e3537b92b).

  **По теме:** [DevDocs: glGenRenderbuffers](https://devdocs.io/opengl~4/glgenrenderbuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30513)

  **Форма вызова [`glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30513):**

  ```lm2
  image\gpu\sdl\glGenRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:7779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7779) · [Адаптер LMX: image.lm2:30494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30494) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a6a784dfea33f57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35688)

  **Форма вызова [`glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35688):**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameteriv(input_renderbuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3060) · [Адаптер LMX: image.lm2:35679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35679) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c1e56c8f69a7a5).

  **По теме:** [DevDocs: glGetNamedRenderbufferParameteriv](https://devdocs.io/opengl~4/glgetrenderbufferparameter.xhtml#glGetNamedRenderbufferParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35695)

  **Форма вызова [`glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35695):**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameterivEXT(input_renderbuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7531) · [Адаптер LMX: image.lm2:35679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35679) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2376ec75da21ba18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17461)

  **Форма вызова [`glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17461):**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1565) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dc0d4376e58fff8).

  **По теме:** [DevDocs: glGetRenderbufferParameteriv](https://devdocs.io/opengl~4/glgetrenderbufferparameter.xhtml#glGetRenderbufferParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17469)

  **Форма вызова [`glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17469):**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7781) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feb5d18af20bddde).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9260)

  **Форма вызова [`glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9260):**

  ```lm2
  image\gpu\sdl\glIsRenderbuffer(input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1560) · [Адаптер LMX: image.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9255) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa0dbb3d948562b3).

  **По теме:** [DevDocs: glIsRenderbuffer](https://devdocs.io/opengl~4/glisrenderbuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9265)

  **Форма вызова [`glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9265):**

  ```lm2
  image\gpu\sdl\glIsRenderbufferEXT(input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7776) · [Адаптер LMX: image.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9255) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454134f2d5cf9138).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16284)

  **Форма вызова [`glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16284):**

  ```lm2
  image\gpu\sdl\glMultiTexRenderbufferEXT(input_texunit input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7551) · [Адаптер LMX: image.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16275) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3074d3ee1d53c075).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L32657)

  **Форма вызова [`glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L32657):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbuffer(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3040) · [Адаптер LMX: image.lm2:32645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32645) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67891de8bd60849c).

  **По теме:** [DevDocs: glNamedFramebufferRenderbuffer](https://devdocs.io/opengl~4/glframebufferrenderbuffer.xhtml#glNamedFramebufferRenderbuffer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32665)

  **Форма вызова [`glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32665):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbufferEXT(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7538) · [Адаптер LMX: image.lm2:32645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32645) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_453b54ddd9663c97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L34097)

  **Форма вызова [`glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L34097):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorage(input_renderbuffer input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3058) · [Адаптер LMX: image.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34086) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23f028ba61f256f4).

  **По теме:** [DevDocs: glNamedRenderbufferStorage](https://devdocs.io/opengl~4/glrenderbufferstorage.xhtml#glNamedRenderbufferStorage) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L34105)

  **Форма вызова [`glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L34105):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageEXT(input_renderbuffer input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7530) · [Адаптер LMX: image.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34086) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74a05c04367e4f76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L40653)

  **Форма вызова [`glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L40653):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisample(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3059) · [Адаптер LMX: image.lm2:40639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40639) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c1cd5b7a90cfc27).

  **По теме:** [DevDocs: glNamedRenderbufferStorageMultisample](https://devdocs.io/opengl~4/glrenderbufferstoragemultisample.xhtml#glNamedRenderbufferStorageMultisample) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L40936)

  **Форма вызова [`glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L40936):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleAdvancedAMD(input_renderbuffer input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:5756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5756) · [Адаптер LMX: image.lm2:40921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40921) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cf164f3fd41b4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L40917)

  **Форма вызова [`glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L40917):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleCoverageEXT(input_renderbuffer input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7533) · [Адаптер LMX: image.lm2:40902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40902) · [gl.xml:19661](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b777fff750bfe05e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40662)

  **Форма вызова [`glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40662):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleEXT(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7532) · [Адаптер LMX: image.lm2:40639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40639) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c5d5bcc8c0bfd66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15889)

  **Форма вызова [`glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15889):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorage(input_target input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1564) · [Адаптер LMX: image.lm2:15877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15877) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dcd404eb1a53d4c).

  **По теме:** [DevDocs: glRenderbufferStorage](https://devdocs.io/opengl~4/glrenderbufferstorage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15898)

  **Форма вызова [`glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15898):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageEXT(input_target input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7780) · [Адаптер LMX: image.lm2:15877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15877) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84dd07fdb67cade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L22039)

  **Форма вызова [`glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L22039):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisample(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1578) · [Адаптер LMX: image.lm2:22025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22025) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_349940d74f475a93).

  **По теме:** [DevDocs: glRenderbufferStorageMultisample](https://devdocs.io/opengl~4/glrenderbufferstoragemultisample.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L22066)

  **Форма вызова [`glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L22066):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleANGLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22053) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83c3db36d6f669c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22075)

  **Форма вызова [`glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22075):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAPPLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-973) · [Адаптер LMX: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22053) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f95e4535f09dffd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L22840)

  **Форма вызова [`glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L22840):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAdvancedAMD(input_target input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:5755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5755) · [Адаптер LMX: image.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22825) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e052a62bccc126a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22821)

  **Форма вызова [`glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22821):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:10400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10400) · [Адаптер LMX: image.lm2:22806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22806) · [gl.xml:22565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0039ba9b09bc1bf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22049)

  **Форма вызова [`glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22049):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleEXT(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7695) · [Адаптер LMX: image.lm2:22025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22025) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d1a19a632fe5c26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22084)

  **Форма вызова [`glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22084):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleIMG(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2419) · [Адаптер LMX: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22053) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc2c6704b9f4044c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L22094)

  **Форма вызова [`glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L22094):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleNV(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2919) · [Адаптер LMX: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22053) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d46056b5675678fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L23751)

  **Форма вызова [`glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L23751):**

  ```lm2
  image\gpu\sdl\glTexRenderbufferNV(input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10255) · [Адаптер LMX: image.lm2:23732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23732) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d611e9bba1b6bed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L34297)

  **Форма вызова [`glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L34297):**

  ```lm2
  image\gpu\sdl\glTextureRenderbufferEXT(input_texture input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7550) · [Адаптер LMX: image.lm2:34288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34288) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0e58fef7eac1821).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L59589)

  рисовать содержимое фреймбуфера с помощью shader по умолчанию (должен вызываться внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sfb_render`](../../docs/core_catalog/bindings/image.lm2#L59589):**

  ```lm2
  image\gpu\sokol\sfb_render(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5708) · [Адаптер LMX: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

  Источник: [sokol_framebuffer.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578) · [sokol_framebuffer.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-545) · [Адаптер LMX: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_28e1fb3c968a5a5c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L57671)

  отрисовать содержимое фреймбуфера с помощью внедренного shader (должен вызываться внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L57671):**

  ```lm2
  image\gpu\sokol\sfb_render_ex(input_fb input_desc)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5714) · [Адаптер LMX: image.lm2:57663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663)

  Источник: [sokol_framebuffer.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:57663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663) · [sokol_framebuffer.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:57663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bfc15723a39ef88a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L59027)

  function рендеринга и вычисления

  **Форма вызова [`sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L59027):**

  ```lm2
  image\gpu\sokol\sg_begin_pass(input_pass)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29521) · [Адаптер LMX: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022)

  Источник: [sokol_gfx.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6310) · [Адаптер LMX: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022) · [sokol_gfx.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6311) · [Адаптер LMX: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083a7f9f856384e9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6311 (sokol: sg_begin_pass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6311) · [Адаптер LMX: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022)

- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L58659)

  **Форма вызова [`sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L58659):**

  ```lm2
  image\gpu\sokol\sg_end_pass()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29843) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_gfx.h:6324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6324) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5820b1e798b883c5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6324 (sokol: sg_end_pass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6324) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58094)

  WebGPU: возвращает WGPURenderPassEncoder текущего прохода (возвращает 0 при внешнем проходе или в вычислительном проходе)

  **Форма вызова [`sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58094):**

  ```lm2
  image\gpu\sokol\sg_wgpu_render_pass_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30834) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_gfx.h:6588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6588) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6589) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a400a586145299da).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6589 (sokol: sg_wgpu_render_pass_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6589) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

<a id="family-framebuffers-lifetime"></a>
### Создание и освобождение

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer либо массив идентификаторов и его длина; desc описывает подключаемые изображения. Создание заполняет идентификаторы, удаление читает их. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30342)

  **Форма вызова [`glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30342):**

  ```lm2
  image\gpu\sdl\glCreateFramebuffers(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3039) · [Адаптер LMX: image.lm2:30335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30335) · [glCreateFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateFramebuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1b073e7cfad99bf).

  **По теме:** [DevDocs: glCreateFramebuffers](https://devdocs.io/opengl~4/glcreateframebuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30804)

  **Форма вызова [`glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30804):**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffers(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1568) · [Адаптер LMX: image.lm2:30797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa3a0354b6b87513).

  **По теме:** [DevDocs: glDeleteFramebuffers](https://devdocs.io/opengl~4/gldeleteframebuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30810)

  **Форма вызова [`glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30810):**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffersEXT(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7784) · [Адаптер LMX: image.lm2:30797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07e743ddd14a871).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30348)

  **Форма вызова [`glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30348):**

  ```lm2
  image\gpu\sdl\glGenFramebuffers(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1569) · [Адаптер LMX: image.lm2:30335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30335) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68cacafd18f74040).

  **По теме:** [DevDocs: glGenFramebuffers](https://devdocs.io/opengl~4/glgenframebuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30354)

  **Форма вызова [`glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30354):**

  ```lm2
  image\gpu\sdl\glGenFramebuffersEXT(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:7785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7785) · [Адаптер LMX: image.lm2:30335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30335) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d5323b29b8d33f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L59583)

  уничтожить object фреймбуфера

  **Форма вызова [`sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L59583):**

  ```lm2
  image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5539) · [Адаптер LMX: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

  Источник: [sokol_framebuffer.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-538) · [Адаптер LMX: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578) · [sokol_framebuffer.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-539) · [Адаптер LMX: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_14f001ecf379b527).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L58905)

  создать object фреймбуфера

  **Форма вызова [`sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L58905):**

  ```lm2
  image\gpu\sokol\sfb_make_framebuffer(input_desc)
  ```

  <a id="worked-capi_4bb429fb25b09e58"></a>
  **Пример на LMX · `sfb_make_framebuffer`**

  Соберём входные данные для `sfb_make_framebuffer` в одном описании метода.

  ```lm2
  ReadSfbMakeFramebuffer:
      const: @image\gpu\sokol\sfb_framebuffer_desc: desc
      return: image\gpu\sokol\sfb_framebuffer
      run:
          return: image\gpu\sokol\sfb_make_framebuffer(desc)
  ```

  При вызове `run` получим значение типа `sfb_framebuffer`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_framebuffer.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5526) · [Адаптер LMX: image.lm2:58899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899)

  Источник: [sokol_framebuffer.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-536) · [Адаптер LMX: image.lm2:58899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899) · [sokol_framebuffer.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:58899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4bb429fb25b09e58).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-framebuffers-attachments"></a>
### Подключение изображений и память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Точка подключения, текстура, mip-уровень и слой/грань изображения. |
| `baseViewIndex`, `numViews`, `samples` | Первый слой многовидового изображения, число видов и отсчётов multisampling. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Выбранное свойство подключения, выходные данные и масштаб разрешения по осям. |

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L40617)

  **Форма вызова [`glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L40617):**

  ```lm2
  image\gpu\sdl\glFramebufferPixelLocalStorageSizeEXT(input_target input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1998) · [Адаптер LMX: image.lm2:40610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40610) · [gl.xml:12488](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12488)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aedcf9b03effc25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L16363)

  **Форма вызова [`glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L16363):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1783) · [Адаптер LMX: image.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16351) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3826ee458a136488).

  **По теме:** [DevDocs: glFramebufferTexture](https://devdocs.io/opengl~4/glframebuffertexture.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L13877)

  **Форма вызова [`glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L13877):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1571) · [Адаптер LMX: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecc6fcfa79913b08).

  **По теме:** [DevDocs: glFramebufferTexture1D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture1D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13889)

  **Форма вызова [`glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13889):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7787) · [Адаптер LMX: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cf31bc7a4587823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L13901)

  **Форма вызова [`glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L13901):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1572) · [Адаптер LMX: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e250a6fea8d5bcef).

  **По теме:** [DevDocs: glFramebufferTexture2D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture2D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13990)

  **Форма вызова [`glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13990):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DDownsampleIMG(input_target input_attachment input_textarget input_texture input_level input_xscale input_yscale)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2405) · [Адаптер LMX: image.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13973) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77d276355b9f8b21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13913)

  **Форма вызова [`glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13913):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7788) · [Адаптер LMX: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e57a11504a1729e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L14010)

  **Форма вызова [`glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L14010):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleEXT(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1651) · [Адаптер LMX: image.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13995) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc157224accddf4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14020)

  **Форма вызова [`glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14020):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleIMG(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2420) · [Адаптер LMX: image.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13995) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5898e0194d2ff3dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L13936)

  **Форма вызова [`glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L13936):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3D(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengl_glext.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1573) · [Адаптер LMX: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13918) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99b61d961615e5b5).

  **По теме:** [DevDocs: glFramebufferTexture3D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture3D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13949)

  **Форма вызова [`glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13949):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DEXT(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengl_glext.h:7789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7789) · [Адаптер LMX: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13918) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faad4380b694fb31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L13968)

  **Форма вызова [`glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L13968):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DOES(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengles2_gl2ext.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13953) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e0b15a83a52a457).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L16372)

  **Форма вызова [`glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L16372):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureARB(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3652) · [Адаптер LMX: image.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16351) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80ea5709b4ee424f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16381)

  **Форма вызова [`glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16381):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureEXT(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:10414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10414) · [Адаптер LMX: image.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16351) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ac122339fda5983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L16415)

  **Форма вызова [`glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L16415):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceARB(input_target input_attachment input_texture input_level input_face)
  ```

  Источник: [SDL_opengl_glext.h:3654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3654) · [Адаптер LMX: image.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16402) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb0442e797962152).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L16424)

  **Форма вызова [`glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L16424):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceEXT(input_target input_attachment input_texture input_level input_face)
  ```

  Источник: [SDL_opengl_glext.h:10415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10415) · [Адаптер LMX: image.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16402) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_317c120d1a27c914).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L16442)

  **Форма вызова [`glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L16442):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayer(input_target input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1579) · [Адаптер LMX: image.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16429) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95eaa78787891861).

  **По теме:** [DevDocs: glFramebufferTextureLayer](https://devdocs.io/opengl~4/glframebuffertexturelayer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L16451)

  **Форма вызова [`glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L16451):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerARB(input_target input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3653) · [Адаптер LMX: image.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16429) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_726750e701884316).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L16482)

  **Форма вызова [`glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L16482):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerDownsampleIMG(input_target input_attachment input_texture input_level input_layer input_xscale input_yscale)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2406) · [Адаптер LMX: image.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d6ca449ac9ba50c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L16460)

  **Форма вызова [`glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L16460):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerEXT(input_target input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:8663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8663) · [Адаптер LMX: image.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16429) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cfd2d5337ef2dd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16524)

  **Форма вызова [`glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16524):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultisampleMultiviewOVR(input_target input_attachment input_texture input_level input_samples input_baseViewIndex input_numViews)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3795) · [Адаптер LMX: image.lm2:16507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16507) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb043b6b89af7e5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16502)

  **Форма вызова [`glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16502):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultiviewOVR(input_target input_attachment input_texture input_level input_baseViewIndex input_numViews)
  ```

  Источник: [SDL_opengl_glext.h:12283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12283) · [Адаптер LMX: image.lm2:16487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16487) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51d1ae792b7b78dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L16397)

  **Форма вызова [`glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L16397):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureOES(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengles2_gl2ext.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-396) · [Адаптер LMX: image.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16385) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d550ba00b464756).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L14174)

  **Форма вызова [`glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L14174):**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameteriv(input_target input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1575) · [Адаптер LMX: image.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14162) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e923888abf3539aa).

  **По теме:** [DevDocs: glGetFramebufferAttachmentParameteriv](https://devdocs.io/opengl~4/glgetframebufferattachmentparameter.xhtml#glGetFramebufferAttachmentParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14183)

  **Форма вызова [`glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14183):**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameterivEXT(input_target input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7791) · [Адаптер LMX: image.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14162) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f356f767cc5905c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9355)

  **Форма вызова [`glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9355):**

  ```lm2
  image\gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(input_target)
  ```

  <a id="worked-capi_7575af0b4711a8d3"></a>
  **Пример на LMX · `glGetFramebufferPixelLocalStorageSizeEXT`**

  Соберём входные данные для `glGetFramebufferPixelLocalStorageSizeEXT` в одном описании метода.

  ```lm2
  ReadGlGetFramebufferPixelLocalStorageSizeEXT:
      image\gpu\sdl\GLuint: target
      return: image\gpu\sdl\GL_APICALL_GLsizei_GL_APIENTRY
      run:
          return: image\gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(target)
  ```

  При вызове `run` получим значение типа `GL_APICALL_GLsizei_GL_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengles2_gl2ext.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1999) · [Адаптер LMX: image.lm2:9350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9350) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7575af0b4711a8d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L32796)

  **Форма вызова [`glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L32796):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameteriv(input_framebuffer input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3056) · [Адаптер LMX: image.lm2:32784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32784) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5b258eddae45763).

  **По теме:** [DevDocs: glGetNamedFramebufferAttachmentParameteriv](https://devdocs.io/opengl~4/glgetframebufferattachmentparameter.xhtml#glGetNamedFramebufferAttachmentParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32804)

  **Форма вызова [`glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32804):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameterivEXT(input_framebuffer input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7539) · [Адаптер LMX: image.lm2:32784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19d6ca7be758b23b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L34453)

  **Форма вызова [`glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L34453):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture(input_framebuffer input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3042) · [Адаптер LMX: image.lm2:34442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34442) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b838611eb4b6ce3d).

  **По теме:** [DevDocs: glNamedFramebufferTexture](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glNamedFramebufferTexture) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32698)

  **Форма вызова [`glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32698):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture1DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7535) · [Адаптер LMX: image.lm2:32685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32685) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_daa7a58492b56c2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32707)

  **Форма вызова [`glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32707):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture2DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7536) · [Адаптер LMX: image.lm2:32685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32685) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6201677da73c7661).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32727)

  **Форма вызова [`glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32727):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture3DEXT(input_framebuffer input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengl_glext.h:7537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7537) · [Адаптер LMX: image.lm2:32712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32712) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f47f2d1c28e5000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L34461)

  **Форма вызова [`glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L34461):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureEXT(input_framebuffer input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7547) · [Адаптер LMX: image.lm2:34442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18ea8661c3c1d2af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L34479)

  **Форма вызова [`glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L34479):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureFaceEXT(input_framebuffer input_attachment input_texture input_level input_face)
  ```

  Источник: [SDL_opengl_glext.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7549) · [Адаптер LMX: image.lm2:34466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34466) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4309377ce62db64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L34497)

  **Форма вызова [`glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L34497):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayer(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3043) · [Адаптер LMX: image.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34484) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d509ba196b2757f5).

  **По теме:** [DevDocs: glNamedFramebufferTextureLayer](https://devdocs.io/opengl~4/glframebuffertexturelayer.xhtml#glNamedFramebufferTextureLayer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L34506)

  **Форма вызова [`glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L34506):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayerEXT(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7548) · [Адаптер LMX: image.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34484) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd30b5d1f0a3fd78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-copy"></a>
### Копирование и очистка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `readFramebuffer`, `drawFramebuffer`, `srcGpu`, `dstGpu` | Исходный и целевой framebuffer; для межустройственного копирования — номера GPU. |
| `srcX0`, `srcY0`, `srcX1`, `srcY1`, `dstX0`, `dstY0`, `dstX1`, `dstY1`, `x`, `y`, `width`, `height` | Исходный и целевой прямоугольники либо область, содержимое которой становится ненужным. |
| `mask`, `filter` | Маска color/depth/stencil и фильтр масштабирования при переносе. |
| `buffer`, `drawbuffer`, `value`, `depth`, `stencil` | Выбранный цветовой/служебный буфер и значения очистки. |
| `attachments`, `numAttachments` | Массив ненужных attachment и их количество при invalidate. |

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L28272)

  **Форма вызова [`glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L28272):**

  ```lm2
  image\gpu\sdl\glBlitFramebuffer(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1577) · [Адаптер LMX: image.lm2:28243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28243) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6437362a866cf4b5).

  **По теме:** [DevDocs: glBlitFramebuffer](https://devdocs.io/opengl~4/glblitframebuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L28319)

  **Форма вызова [`glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L28319):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferANGLE(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengles2_gl2ext.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:28296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28296) · [gl.xml:8207](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bddaac11276d021).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28292)

  **Форма вызова [`glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28292):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferEXT(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7684) · [Адаптер LMX: image.lm2:28243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28243) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52edab2bddc0e578).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L28339)

  **Форма вызова [`glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L28339):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferNV(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2888) · [Адаптер LMX: image.lm2:28296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28296) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df3f682bb50e900a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L43134)

  **Форма вызова [`glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L43134):**

  ```lm2
  image\gpu\sdl\glBlitNamedFramebuffer(input_readFramebuffer input_drawFramebuffer input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3053) · [Адаптер LMX: image.lm2:43101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43101) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e272eae3adc496f).

  **По теме:** [DevDocs: glBlitNamedFramebuffer](https://devdocs.io/opengl~4/glblitframebuffer.xhtml#glBlitNamedFramebuffer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L33360)

  **Форма вызова [`glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L33360):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfi(input_framebuffer input_buffer input_drawbuffer input_depth input_stencil)
  ```

  Источник: [SDL_opengl_glext.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3052) · [Адаптер LMX: image.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33347) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f1a15e0aa44920).

  **По теме:** [DevDocs: glClearNamedFramebufferfi](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferfi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L33869)

  **Форма вызова [`glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L33869):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3051) · [Адаптер LMX: image.lm2:33858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33858) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84090ab20f515197).

  **По теме:** [DevDocs: glClearNamedFramebufferfv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L33885)

  **Форма вызова [`glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L33885):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3049) · [Адаптер LMX: image.lm2:33874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33874) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88cc57da3cb373d).

  **По теме:** [DevDocs: glClearNamedFramebufferiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L33901)

  **Форма вызова [`glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L33901):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferuiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:3050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3050) · [Адаптер LMX: image.lm2:33890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33890) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dfd50e1389106be).

  **По теме:** [DevDocs: glClearNamedFramebufferuiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23111)

  **Форма вызова [`glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23111):**

  ```lm2
  image\gpu\sdl\glDiscardFramebufferEXT(input_target input_numAttachments input_attachments)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1270) · [Адаптер LMX: image.lm2:23102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23102) · [gl.xml:11159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c51cc7fa06892cb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23098)

  **Форма вызова [`glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23098):**

  ```lm2
  image\gpu\sdl\glInvalidateFramebuffer(input_target input_numAttachments input_attachments)
  ```

  Источник: [SDL_opengl_glext.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2781) · [Адаптер LMX: image.lm2:23089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23089) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4936adecbb1d5b).

  **По теме:** [DevDocs: glInvalidateFramebuffer](https://devdocs.io/opengl~4/glinvalidateframebuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L41425)

  **Форма вызова [`glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L41425):**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferData(input_framebuffer input_numAttachments input_attachments)
  ```

  Источник: [SDL_opengl_glext.h:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3047) · [Адаптер LMX: image.lm2:41416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41416) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e8d0c285c80c430).

  **По теме:** [DevDocs: glInvalidateNamedFramebufferData](https://devdocs.io/opengl~4/glinvalidateframebuffer.xhtml#glInvalidateNamedFramebufferData) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41447)

  **Форма вызова [`glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41447):**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferSubData(input_framebuffer input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3048) · [Адаптер LMX: image.lm2:41430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41430) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_691422a392dd75e2).

  **По теме:** [DevDocs: glInvalidateNamedFramebufferSubData](https://devdocs.io/opengl~4/glinvalidatesubframebuffer.xhtml#glInvalidateNamedFramebufferSubData) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23133)

  **Форма вызова [`glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23133):**

  ```lm2
  image\gpu\sdl\glInvalidateSubFramebuffer(input_target input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2782) · [Адаптер LMX: image.lm2:23116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23116) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e20bc738e083fe04).

  **По теме:** [DevDocs: glInvalidateSubFramebuffer](https://devdocs.io/opengl~4/glinvalidatesubframebuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L43165)

  **Форма вызова [`glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L43165):**

  ```lm2
  image\gpu\sdl\glMulticastBlitFramebufferNV(input_srcGpu input_dstGpu input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:10451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10451) · [Адаптер LMX: image.lm2:43138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43138) · [gl.xml:19180](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24271bf5f5a444ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L3700)

  **Форма вызова [`glClear`](../../docs/core_catalog/bindings/image.lm2#L3700):**

  ```lm2
  image\gpu\sdl\glClear(input_mask)
  ```

  <a id="worked-capi_86d23852989ac87d"></a>
  **Пример на LMX · `glClear`**

  Вызовем `glClear` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glClear(mask)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-791) · [Адаптер LMX: image.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3694) · [glClear.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClear.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86d23852989ac87d).

  **По теме:** [DevDocs: glClear](https://devdocs.io/opengl~4/glclear.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-query"></a>
### Комплектность и свойства

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `pname`, `param`, `params`, `values` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Выходной массив framebuffer, его ёмкость и фактическое число объектов. |
| `numsamples`, `pixelindex`, `size` | Число отсчётов, номер пикселя и размер выходного массива положений отсчётов. |

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L5353)

  **Форма вызова [`glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L5353):**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatus(input_target)
  ```

  <a id="worked-capi_f26ac26ea7d3a7ec"></a>
  **Пример на LMX · `glCheckFramebufferStatus`**

  Соберём входные данные для `glCheckFramebufferStatus` в одном описании метода.

  ```lm2
  ReadGlCheckFramebufferStatus:
      image\gpu\sdl\GLenum: target
      return: image\gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image\gpu\sdl\glCheckFramebufferStatus(target)
  ```

  При вызове `run` получим значение типа `GLAPI_GLenum_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1570) · [Адаптер LMX: image.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5347) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f26ac26ea7d3a7ec).

  **По теме:** [DevDocs: glCheckFramebufferStatus](https://devdocs.io/opengl~4/glcheckframebufferstatus.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L5359)

  **Форма вызова [`glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L5359):**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatusEXT(input_target)
  ```

  Источник: [SDL_opengl_glext.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7786) · [Адаптер LMX: image.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5347) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbb464985aa3cade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L32037)

  **Форма вызова [`glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L32037):**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatus(input_framebuffer input_target)
  ```

  Источник: [SDL_opengl_glext.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3054) · [Адаптер LMX: image.lm2:32029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32029) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ae876df4820a6c5).

  **По теме:** [DevDocs: glCheckNamedFramebufferStatus](https://devdocs.io/opengl~4/glcheckframebufferstatus.xhtml#glCheckNamedFramebufferStatus) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L32043)

  **Форма вызова [`glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L32043):**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatusEXT(input_framebuffer input_target)
  ```

  Источник: [SDL_opengl_glext.h:7534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7534) · [Адаптер LMX: image.lm2:32029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32029) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_999313e5d669c2ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45479)

  **Форма вызова [`glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45479):**

  ```lm2
  image\gpu\sdl\glExtGetFramebuffersQCOM(input_framebuffers input_maxFramebuffers input_numFramebuffers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3861) · [Адаптер LMX: image.lm2:45470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45470) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34196e9df991ab4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L16631)

  **Форма вызова [`glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L16631):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterfvAMD(input_target input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Источник: [SDL_opengl_glext.h:5773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5773) · [Адаптер LMX: image.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16616) · [gl.xml:13776](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f40a9557d309d9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17384)

  **Форма вызова [`glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17384):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2775) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fed1e87bcedb93e6).

  **По теме:** [DevDocs: glGetFramebufferParameteriv](https://devdocs.io/opengl~4/glgetframebufferparameter.xhtml#glGetFramebufferParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35422)

  **Форма вызова [`glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35422):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7545) · [Адаптер LMX: image.lm2:35413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35413) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82b00225c8e61512).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L17391)

  **Форма вызова [`glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L17391):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivMESA(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9681) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c6b148841715bfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L34724)

  **Форма вызова [`glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L34724):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterfvAMD(input_framebuffer input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Источник: [SDL_opengl_glext.h:5774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5774) · [Адаптер LMX: image.lm2:34709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34709) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_089bec03530768b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35409)

  **Форма вызова [`glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35409):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameteriv(input_framebuffer input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3055) · [Адаптер LMX: image.lm2:35400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35400) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44d4f70dcda31aa6).

  **По теме:** [DevDocs: glGetNamedFramebufferParameteriv](https://devdocs.io/opengl~4/glgetframebufferparameter.xhtml#glGetNamedFramebufferParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35429)

  **Форма вызова [`glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35429):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7577) · [Адаптер LMX: image.lm2:35413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35413) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff3dadc468f6bfa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8530)

  **Форма вызова [`glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8530):**

  ```lm2
  image\gpu\sdl\glIsFramebuffer(input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1566) · [Адаптер LMX: image.lm2:8525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8525) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca938d2ed3402a52).

  **По теме:** [DevDocs: glIsFramebuffer](https://devdocs.io/opengl~4/glisframebuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8535)

  **Форма вызова [`glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8535):**

  ```lm2
  image\gpu\sdl\glIsFramebufferEXT(input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:7782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7782) · [Адаптер LMX: image.lm2:8525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8525) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_258598cc8052d152).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L48458)

  **Форма вызова [`glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L48458):**

  ```lm2
  image\gpu\sdl\glResolveMultisampleFramebufferAPPLE()
  ```

  Источник: [SDL_opengles2_gl2ext.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-974) · [Адаптер LMX: image.lm2:48443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38e9237b79d7b6ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-destination"></a>
### Буферы чтения и записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `buf`, `bufs`, `n`, `src`, `mode` | Выбранный буфер чтения либо массив буферов записи и его длина. |
| `index`, `indices`, `location` | Индексы целей и соответствующие выходные позиции shader. |

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32007)

  **Форма вызова [`glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32007):**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBufferEXT(input_framebuffer input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7542) · [Адаптер LMX: image.lm2:32000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3182beffdc801336).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L41404)

  **Форма вызова [`glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L41404):**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBuffersEXT(input_framebuffer input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:7543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7543) · [Адаптер LMX: image.lm2:41395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41395) · [gl.xml:12451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4b61ad25b600104).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32013)

  **Форма вызова [`glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32013):**

  ```lm2
  image\gpu\sdl\glFramebufferReadBufferEXT(input_framebuffer input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7544) · [Адаптер LMX: image.lm2:32000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c2389d94413078).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L31996)

  **Форма вызова [`glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L31996):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffer(input_framebuffer input_buf)
  ```

  Источник: [SDL_opengl_glext.h:3044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3044) · [Адаптер LMX: image.lm2:31984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31984) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce4de7392485b800).

  **По теме:** [DevDocs: glNamedFramebufferDrawBuffer](https://devdocs.io/opengl~4/gldrawbuffer.xhtml#glNamedFramebufferDrawBuffer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L41412)

  **Форма вызова [`glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L41412):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffers(input_framebuffer input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3045) · [Адаптер LMX: image.lm2:41395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41395) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_279f374a86da918c).

  **По теме:** [DevDocs: glNamedFramebufferDrawBuffers](https://devdocs.io/opengl~4/gldrawbuffers.xhtml#glNamedFramebufferDrawBuffers) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L32025)

  **Форма вызова [`glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L32025):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferReadBuffer(input_framebuffer input_src)
  ```

  Источник: [SDL_opengl_glext.h:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3046) · [Адаптер LMX: image.lm2:32017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32017) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37910ce850dae511).

  **По теме:** [DevDocs: glNamedFramebufferReadBuffer](https://devdocs.io/opengl~4/glreadbuffer.xhtml#glNamedFramebufferReadBuffer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L4961)

  **Форма вызова [`glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L4961):**

  ```lm2
  image\gpu\sdl\glDrawBuffer(input_mode)
  ```

  <a id="worked-capi_13de91a395fb1122"></a>
  **Пример на LMX · `glDrawBuffer`**

  Посчитаем вызовы `glDrawBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glDrawBuffer(mode)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-831) · [Адаптер LMX: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13de91a395fb1122).

  **По теме:** [DevDocs: glDrawBuffer](https://devdocs.io/opengl~4/gldrawbuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L30617)

  **Форма вызова [`glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L30617):**

  ```lm2
  image\gpu\sdl\glDrawBuffers(input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1041) · [Адаптер LMX: image.lm2:30609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30609) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e775df1950ba7079).

  **По теме:** [DevDocs: glDrawBuffers](https://devdocs.io/opengl~4/gldrawbuffers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30624)

  **Форма вызова [`glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30624):**

  ```lm2
  image\gpu\sdl\glDrawBuffersARB(input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3421) · [Адаптер LMX: image.lm2:30609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30609) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ed70a8b26752d18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L30631)

  **Форма вызова [`glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L30631):**

  ```lm2
  image\gpu\sdl\glDrawBuffersATI(input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:6342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6342) · [Адаптер LMX: image.lm2:30609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30609) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8f6ef4de71c498e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30643)

  **Форма вызова [`glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30643):**

  ```lm2
  image\gpu\sdl\glDrawBuffersEXT(input_n input_bufs)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1349) · [Адаптер LMX: image.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30635) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a64f9d0272b82bea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L29679)

  **Форма вызова [`glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L29679):**

  ```lm2
  image\gpu\sdl\glDrawBuffersIndexedEXT(input_n input_location input_indices)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1671) · [Адаптер LMX: image.lm2:29670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29670) · [gl.xml:11290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b241c3ed9dca7b96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L30649)

  **Форма вызова [`glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L30649):**

  ```lm2
  image\gpu\sdl\glDrawBuffersNV(input_n input_bufs)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2794) · [Адаптер LMX: image.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30635) · [gl.xml:11296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_236d6b96d54ae3e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L4981)

  **Форма вызова [`glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L4981):**

  ```lm2
  image\gpu\sdl\glReadBuffer(input_mode)
  ```

  Источник: [SDL_opengl.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-833) · [Адаптер LMX: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b44cbc102276776d).

  **По теме:** [DevDocs: glReadBuffer](https://devdocs.io/opengl~4/glreadbuffer.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L19276)

  **Форма вызова [`glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L19276):**

  ```lm2
  image\gpu\sdl\glReadBufferIndexedEXT(input_src input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1670) · [Адаптер LMX: image.lm2:19269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19269) · [gl.xml:22346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b184d8aaa308abe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L4997)

  **Форма вызова [`glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L4997):**

  ```lm2
  image\gpu\sdl\glReadBufferNV(input_mode)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3539) · [Адаптер LMX: image.lm2:4992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4992) · [gl.xml:22351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d20b5e9513fdea60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-parameters"></a>
### Параметры framebuffer и положение отсчётов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `pname`, `param`, `values` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `count`, `start`, `numsamples`, `pixelindex`, `v`, `gpu` | Количество и начало диапазона положений отсчётов, номер пикселя/GPU и массив координат. |
| `numLayers`, `layer`, `focalPointsPerLayer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Слои и фокусы foveated-rendering: число фокусов, их координаты, усиление и площадь детальной области. |
| `requestedFeatures`, `providedFeatures` | Запрашиваемые и фактически доступные флаги foveated-rendering. |

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L43770)

  **Форма вызова [`glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L43770):**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationConfigQCOM(input_framebuffer input_numLayers input_focalPointsPerLayer input_requestedFeatures input_providedFeatures)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3898) · [Адаптер LMX: image.lm2:43757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43757) · [gl.xml:12463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5e128e5793bcab5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43590)

  **Форма вызова [`glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43590):**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationParametersQCOM(input_framebuffer input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3899) · [Адаптер LMX: image.lm2:43571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43571) · [gl.xml:12471](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2094848dcec659fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L14800)

  **Форма вызова [`glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L14800):**

  ```lm2
  image\gpu\sdl\glFramebufferParameteri(input_target input_pname input_param)
  ```

  <a id="worked-capi_90680d3989b4a9b6"></a>
  **Пример на LMX · `glFramebufferParameteri`**

  Посчитаем вызовы `glFramebufferParameteri` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glFramebufferParameteri(target pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2774) · [Адаптер LMX: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14784) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90680d3989b4a9b6).

  **По теме:** [DevDocs: glFramebufferParameteri](https://devdocs.io/opengl~4/glframebufferparameteri.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L14807)

  **Форма вызова [`glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L14807):**

  ```lm2
  image\gpu\sdl\glFramebufferParameteriMESA(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:9680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9680) · [Адаптер LMX: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e0872f26015be91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L24421)

  **Форма вызова [`glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L24421):**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvARB(input_target input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4300) · [Адаптер LMX: image.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24410) · [gl.xml:12522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e600877fee6cf0f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L24429)

  **Форма вызова [`glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L24429):**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvNV(input_target input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:11331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11331) · [Адаптер LMX: image.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24410) · [gl.xml:12529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96525ac64ebe77df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L25172)

  **Форма вызова [`glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L25172):**

  ```lm2
  image\gpu\sdl\glFramebufferSamplePositionsfvAMD(input_target input_numsamples input_pixelindex input_values)
  ```

  Источник: [SDL_opengl_glext.h:5771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5771) · [Адаптер LMX: image.lm2:25161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25161) · [gl.xml:12536](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66e67eec9cc59abf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43734)

  **Форма вызова [`glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43734):**

  ```lm2
  image\gpu\sdl\glMulticastFramebufferSampleLocationsfvNV(input_gpu input_framebuffer input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:10452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10452) · [Адаптер LMX: image.lm2:43721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43721) · [gl.xml:19233](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41fa525dde5377cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L33022)

  **Форма вызова [`glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L33022):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteri(input_framebuffer input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3041) · [Адаптер LMX: image.lm2:33013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33013) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06754e2b7740f89b).

  **По теме:** [DevDocs: glNamedFramebufferParameteri](https://devdocs.io/opengl~4/glframebufferparameteri.xhtml#glNamedFramebufferParameteri) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33029)

  **Форма вызова [`glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33029):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteriEXT(input_framebuffer input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7576) · [Адаптер LMX: image.lm2:33013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33013) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1367e4e21117c88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L43449)

  **Форма вызова [`glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L43449):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvARB(input_framebuffer input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4301) · [Адаптер LMX: image.lm2:43438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43438) · [gl.xml:19433](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6c4874ab1cc9e49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43457)

  **Форма вызова [`glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43457):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvNV(input_framebuffer input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:11332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11332) · [Адаптер LMX: image.lm2:43438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43438) · [gl.xml:19440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53390c638d86075).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L43847)

  **Форма вызова [`glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L43847):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSamplePositionsfvAMD(input_framebuffer input_numsamples input_pixelindex input_values)
  ```

  Источник: [SDL_opengl_glext.h:5772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5772) · [Адаптер LMX: image.lm2:43836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43836) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f757266491fe0bc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-managed"></a>
### Настройка и изменение framebuffer

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `desc` | Framebuffer и описание его подключений/состояния. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L57684)

  изменить размер внутренних изображений (без операций, если изменение размера не требуется), вернуть true, когда изображения необходимо создать заново

  **Форма вызова [`sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L57684):**

  ```lm2
  image\gpu\sokol\sfb_resize(input_fb input_desc)
  ```

  <a id="worked-capi_52e8da7ad0fd667e"></a>
  **Пример на LMX · `sfb_resize`**

  Сохраним ответ `sfb_resize` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sfb_resize(fb desc)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_framebuffer.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5612) · [Адаптер LMX: image.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676)

  Источник: [sokol_framebuffer.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676) · [sokol_framebuffer.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_52e8da7ad0fd667e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L58894)

  настройка сокол-фреймбуфера

  **Форма вызова [`sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L58894):**

  ```lm2
  image\gpu\sokol\sfb_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5506) · [Адаптер LMX: image.lm2:58889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889)

  Источник: [sokol_framebuffer.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:58889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889) · [sokol_framebuffer.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:58889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_11c4cd32053f073a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58626)

  выключение sokol-framebuffer

  **Форма вызова [`sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58626):**

  ```lm2
  image\gpu\sokol\sfb_shutdown()
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5517) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_framebuffer.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_framebuffer.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_277e5712b3f60aaa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L57696)

  обновить содержимое framebuffer и/или цветовой палитры (должен вызываться вне любого прохода sokol-gfx)

  **Форма вызова [`sfb_update`](../../docs/core_catalog/bindings/image.lm2#L57696):**

  ```lm2
  image\gpu\sokol\sfb_update(input_fb input_desc)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5648) · [Адаптер LMX: image.lm2:57689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689)

  Источник: [sokol_framebuffer.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-542) · [Адаптер LMX: image.lm2:57689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689) · [sokol_framebuffer.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:57689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_54a5499b232860c8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
