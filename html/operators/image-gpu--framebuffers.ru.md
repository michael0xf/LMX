# Кадровые буферы и render targets

Кадровые буферы и render targets — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image.gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L43557)

  Начинает этап рендеринга командного buffer.

  **Результат:** handle прохода рендеринга.

  **Форма вызова [`SDL_BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L43557):**

  ```lm2
  image.gpu\sdl\BeginGPURenderPass(input_command_buffer input_color_target_infos input_num_color_targets input_depth_stencil_target_info)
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

  Источник: [SDL_gpu.c:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1782) · [SDL_gpu.h:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3251) · [LMX adapter: image.lm2:43542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb2725d3f8435997).

  <a id="reading-method-capi_cb2725d3f8435997"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L46525)

  Завершает данный проход рендеринга.

  **Форма вызова [`SDL_EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L46525):**

  ```lm2
  image.gpu\sdl\EndGPURenderPass(input_render_pass)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Состояние всей связанной графики в command buffer прохода рендеринга не установлено. handle прохода рендеринга теперь недействителен.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2433)

  Источник: [SDL_gpu.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3651) · [LMX adapter: image.lm2:46520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46520) · [SDL_gpu.h:3661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3661) · [LMX adapter: image.lm2:46520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de3cdba1bbe747e).

  <a id="reading-method-capi_9de3cdba1bbe747e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L46640)

  Получите текущую render target.

  **Результат:** текущая render target или NULL для render target по умолчанию.

  **Форма вызова [`SDL_GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L46640):**

  ```lm2
  image.gpu\sdl\GetRenderTarget(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  render target по умолчанию является окно, для которого был создан модуль рендеринга, и здесь указывается NULL.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderTarget

  </details>

  **Реализация C:** [SDL_render.c:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2832)

  Источник: [SDL_render.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1514) · [LMX adapter: image.lm2:46633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46633) · [SDL_render.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1529) · [LMX adapter: image.lm2:46633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d82169afd5d03a4b).

  <a id="reading-method-capi_d82169afd5d03a4b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L44849)

  Установите texture в качестве текущей цели рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L44849):**

  ```lm2
  image.gpu\sdl\SetRenderTarget(input_renderer input_texture)
  ```

  <a id="worked-capi_deab1c7bf09c9096"></a>
  **Пример на LMX · `SDL_SetRenderTarget`**

  Сохраним ответ `SetRenderTarget` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\SetRenderTarget(renderer texture)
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

  Источник: [SDL_render.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1487) · [LMX adapter: image.lm2:44839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44839) · [SDL_render.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1512) · [LMX adapter: image.lm2:44839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44839)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_deab1c7bf09c9096).

  <a id="reading-method-capi_deab1c7bf09c9096"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L46001)

  **Форма вызова [`glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L46001):**

  ```lm2
  image.gpu\sdl\glApplyFramebufferAttachmentCMAAINTEL()
  ```

  Источник: [SDL_opengl_glext.h:9574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9574) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15e5e6b92e77abd6).

  <a id="reading-method-capi_15e5e6b92e77abd6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L22296)

  **Форма вызова [`glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L22296):**

  ```lm2
  image.gpu\sdl\glBindFramebuffer(input_target input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1567) · [LMX adapter: image.lm2:22289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22289) · [glBindFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d410ff438b9f0b2).

  <a id="reading-method-capi_6d410ff438b9f0b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L22302)

  **Форма вызова [`glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L22302):**

  ```lm2
  image.gpu\sdl\glBindFramebufferEXT(input_target input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:7783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7783) · [LMX adapter: image.lm2:22289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22289) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d91064ebe619ae00).

  <a id="reading-method-capi_d91064ebe619ae00"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L22489)

  **Форма вызова [`glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L22489):**

  ```lm2
  image.gpu\sdl\glBindRenderbuffer(input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1561) · [LMX adapter: image.lm2:22482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22482) · [glBindRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfb31b79733a37ce).

  <a id="reading-method-capi_dfb31b79733a37ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L22495)

  **Форма вызова [`glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L22495):**

  ```lm2
  image.gpu\sdl\glBindRenderbufferEXT(input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7777) · [LMX adapter: image.lm2:22482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22482) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e37919db508bf8b).

  <a id="reading-method-capi_4e37919db508bf8b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L29051)

  **Форма вызова [`glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L29051):**

  ```lm2
  image.gpu\sdl\glCreateRenderbuffers(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3057) · [LMX adapter: image.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29044) · [glCreateRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateRenderbuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61e1148682aa8049).

  <a id="reading-method-capi_61e1148682aa8049"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L29484)

  **Форма вызова [`glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L29484):**

  ```lm2
  image.gpu\sdl\glDeleteRenderbuffers(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1562) · [LMX adapter: image.lm2:29477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29477) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a8c86fb9fb45894).

  <a id="reading-method-capi_2a8c86fb9fb45894"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29490)

  **Форма вызова [`glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29490):**

  ```lm2
  image.gpu\sdl\glDeleteRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:7778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7778) · [LMX adapter: image.lm2:29477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29477) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a285cccb48e9b768).

  <a id="reading-method-capi_a285cccb48e9b768"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L12766)

  **Форма вызова [`glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L12766):**

  ```lm2
  image.gpu\sdl\glEGLImageTargetRenderbufferStorageOES(input_target input_image)
  ```

  Источник: [SDL_opengles2_gl2ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-244) · [LMX adapter: image.lm2:12759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12759) · [gl.xml:11707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11daae99cf22dae7).

  <a id="reading-method-capi_11daae99cf22dae7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43400)

  **Форма вызова [`glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43400):**

  ```lm2
  image.gpu\sdl\glExtGetRenderbuffersQCOM(input_renderbuffers input_maxRenderbuffers input_numRenderbuffers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3860) · [LMX adapter: image.lm2:43391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43391) · [gl.xml:12063](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a370732a1cccf40).

  <a id="reading-method-capi_0a370732a1cccf40"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L13186)

  **Форма вызова [`glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L13186):**

  ```lm2
  image.gpu\sdl\glFramebufferRenderbuffer(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1574) · [LMX adapter: image.lm2:13176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13176) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb7a16abd73db056).

  <a id="reading-method-capi_bb7a16abd73db056"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13195)

  **Форма вызова [`glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13195):**

  ```lm2
  image.gpu\sdl\glFramebufferRenderbufferEXT(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7790) · [LMX adapter: image.lm2:13176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13176) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7645fef67e635d1).

  <a id="reading-method-capi_f7645fef67e635d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L29057)

  **Форма вызова [`glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L29057):**

  ```lm2
  image.gpu\sdl\glGenRenderbuffers(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1563) · [LMX adapter: image.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29044) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab76b35e3537b92b).

  <a id="reading-method-capi_ab76b35e3537b92b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29063)

  **Форма вызова [`glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29063):**

  ```lm2
  image.gpu\sdl\glGenRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Источник: [SDL_opengl_glext.h:7779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7779) · [LMX adapter: image.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29044) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a6a784dfea33f57).

  <a id="reading-method-capi_7a6a784dfea33f57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34025)

  **Форма вызова [`glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34025):**

  ```lm2
  image.gpu\sdl\glGetNamedRenderbufferParameteriv(input_renderbuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3060) · [LMX adapter: image.lm2:34016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34016) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c1e56c8f69a7a5).

  <a id="reading-method-capi_06c1e56c8f69a7a5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L34032)

  **Форма вызова [`glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L34032):**

  ```lm2
  image.gpu\sdl\glGetNamedRenderbufferParameterivEXT(input_renderbuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7531) · [LMX adapter: image.lm2:34016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34016) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2376ec75da21ba18).

  <a id="reading-method-capi_2376ec75da21ba18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16528)

  **Форма вызова [`glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16528):**

  ```lm2
  image.gpu\sdl\glGetRenderbufferParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1565) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dc0d4376e58fff8).

  <a id="reading-method-capi_9dc0d4376e58fff8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16536)

  **Форма вызова [`glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16536):**

  ```lm2
  image.gpu\sdl\glGetRenderbufferParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7781) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feb5d18af20bddde).

  <a id="reading-method-capi_feb5d18af20bddde"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9586)

  **Форма вызова [`glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9586):**

  ```lm2
  image.gpu\sdl\glIsRenderbuffer(input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1560) · [LMX adapter: image.lm2:9581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9581) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa0dbb3d948562b3).

  <a id="reading-method-capi_aa0dbb3d948562b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9591)

  **Форма вызова [`glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9591):**

  ```lm2
  image.gpu\sdl\glIsRenderbufferEXT(input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7776) · [LMX adapter: image.lm2:9581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9581) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454134f2d5cf9138).

  <a id="reading-method-capi_454134f2d5cf9138"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15417)

  **Форма вызова [`glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15417):**

  ```lm2
  image.gpu\sdl\glMultiTexRenderbufferEXT(input_texunit input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7551) · [LMX adapter: image.lm2:15409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15409) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3074d3ee1d53c075).

  <a id="reading-method-capi_3074d3ee1d53c075"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L31125)

  **Форма вызова [`glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L31125):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferRenderbuffer(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3040) · [LMX adapter: image.lm2:31114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31114) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67891de8bd60849c).

  <a id="reading-method-capi_67891de8bd60849c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31133)

  **Форма вызова [`glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31133):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferRenderbufferEXT(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7538) · [LMX adapter: image.lm2:31114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31114) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_453b54ddd9663c97).

  <a id="reading-method-capi_453b54ddd9663c97"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L32463)

  **Форма вызова [`glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L32463):**

  ```lm2
  image.gpu\sdl\glNamedRenderbufferStorage(input_renderbuffer input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3058) · [LMX adapter: image.lm2:32453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32453) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23f028ba61f256f4).

  <a id="reading-method-capi_23f028ba61f256f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L32471)

  **Форма вызова [`glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L32471):**

  ```lm2
  image.gpu\sdl\glNamedRenderbufferStorageEXT(input_renderbuffer input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7530) · [LMX adapter: image.lm2:32453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32453) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74a05c04367e4f76).

  <a id="reading-method-capi_74a05c04367e4f76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L38766)

  **Форма вызова [`glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L38766):**

  ```lm2
  image.gpu\sdl\glNamedRenderbufferStorageMultisample(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3059) · [LMX adapter: image.lm2:38753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38753) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c1cd5b7a90cfc27).

  <a id="reading-method-capi_5c1cd5b7a90cfc27"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L39032)

  **Форма вызова [`glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L39032):**

  ```lm2
  image.gpu\sdl\glNamedRenderbufferStorageMultisampleAdvancedAMD(input_renderbuffer input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:5756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5756) · [LMX adapter: image.lm2:39019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39019) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cf164f3fd41b4b).

  <a id="reading-method-capi_b8cf164f3fd41b4b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L39015)

  **Форма вызова [`glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L39015):**

  ```lm2
  image.gpu\sdl\glNamedRenderbufferStorageMultisampleCoverageEXT(input_renderbuffer input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7533) · [LMX adapter: image.lm2:39002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39002) · [gl.xml:19661](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b777fff750bfe05e).

  <a id="reading-method-capi_b777fff750bfe05e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L38775)

  **Форма вызова [`glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L38775):**

  ```lm2
  image.gpu\sdl\glNamedRenderbufferStorageMultisampleEXT(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7532) · [LMX adapter: image.lm2:38753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38753) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c5d5bcc8c0bfd66).

  <a id="reading-method-capi_4c5d5bcc8c0bfd66"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15050)

  **Форма вызова [`glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15050):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorage(input_target input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1564) · [LMX adapter: image.lm2:15040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15040) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dcd404eb1a53d4c).

  <a id="reading-method-capi_5dcd404eb1a53d4c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15059)

  **Форма вызова [`glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15059):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageEXT(input_target input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7780) · [LMX adapter: image.lm2:15040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15040) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84dd07fdb67cade).

  <a id="reading-method-capi_a84dd07fdb67cade"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L20825)

  **Форма вызова [`glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L20825):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisample(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1578) · [LMX adapter: image.lm2:20812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20812) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_349940d74f475a93).

  <a id="reading-method-capi_349940d74f475a93"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L20851)

  **Форма вызова [`glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L20851):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleANGLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-884) · [LMX adapter: image.lm2:20839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83c3db36d6f669c9).

  <a id="reading-method-capi_83c3db36d6f669c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20860)

  **Форма вызова [`glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20860):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleAPPLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-973) · [LMX adapter: image.lm2:20839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f95e4535f09dffd2).

  <a id="reading-method-capi_f95e4535f09dffd2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L21598)

  **Форма вызова [`glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L21598):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleAdvancedAMD(input_target input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:5755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5755) · [LMX adapter: image.lm2:21585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21585) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e052a62bccc126a).

  <a id="reading-method-capi_8e052a62bccc126a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21581)

  **Форма вызова [`glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21581):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:10400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10400) · [LMX adapter: image.lm2:21568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21568) · [gl.xml:22565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0039ba9b09bc1bf1).

  <a id="reading-method-capi_0039ba9b09bc1bf1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20835)

  **Форма вызова [`glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20835):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleEXT(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7695) · [LMX adapter: image.lm2:20812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20812) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d1a19a632fe5c26).

  <a id="reading-method-capi_8d1a19a632fe5c26"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L20869)

  **Форма вызова [`glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L20869):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleIMG(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2419) · [LMX adapter: image.lm2:20839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc2c6704b9f4044c).

  <a id="reading-method-capi_bc2c6704b9f4044c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L20879)

  **Форма вызова [`glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L20879):**

  ```lm2
  image.gpu\sdl\glRenderbufferStorageMultisampleNV(input_target input_samples input_internalformat input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2919) · [LMX adapter: image.lm2:20839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20839) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d46056b5675678fc).

  <a id="reading-method-capi_d46056b5675678fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L22501)

  **Форма вызова [`glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L22501):**

  ```lm2
  image.gpu\sdl\glTexRenderbufferNV(input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10255) · [LMX adapter: image.lm2:22482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22482) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d611e9bba1b6bed).

  <a id="reading-method-capi_4d611e9bba1b6bed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32655)

  **Форма вызова [`glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32655):**

  ```lm2
  image.gpu\sdl\glTextureRenderbufferEXT(input_texture input_target input_renderbuffer)
  ```

  Источник: [SDL_opengl_glext.h:7550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7550) · [LMX adapter: image.lm2:32646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32646) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0e58fef7eac1821).

  <a id="reading-method-capi_f0e58fef7eac1821"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L57006)

  рисовать содержимое фреймбуфера с помощью shader по умолчанию (должен вызываться внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sfb_render`](../../docs/core_catalog/bindings/image.lm2#L57006):**

  ```lm2
  image.gpu\sokol\sfb_render(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5708) · [LMX adapter: image.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56995)

  Источник: [sokol_framebuffer.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-544) · [LMX adapter: image.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56995) · [sokol_framebuffer.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-545) · [LMX adapter: image.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56995)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_28e1fb3c968a5a5c).

  <a id="reading-method-capi_28e1fb3c968a5a5c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L55304)

  отрисовать содержимое фреймбуфера с помощью внедренного shader (должен вызываться внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L55304):**

  ```lm2
  image.gpu\sokol\sfb_render_ex(input_fb input_desc)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5714) · [LMX adapter: image.lm2:55296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55296)

  Источник: [sokol_framebuffer.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-546) · [LMX adapter: image.lm2:55296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55296) · [sokol_framebuffer.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-547) · [LMX adapter: image.lm2:55296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55296)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bfc15723a39ef88a).

  <a id="reading-method-capi_bfc15723a39ef88a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L56654)

  function рендеринга и вычисления

  **Форма вызова [`sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L56654):**

  ```lm2
  image.gpu\sokol\sg_begin_pass(input_pass)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29521) · [LMX adapter: image.lm2:56649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56649)

  Источник: [sokol_gfx.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6310) · [LMX adapter: image.lm2:56649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56649) · [sokol_gfx.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6311) · [LMX adapter: image.lm2:56649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56649)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083a7f9f856384e9).

  <a id="reading-method-capi_083a7f9f856384e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L56287)

  **Форма вызова [`sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L56287):**

  ```lm2
  image.gpu\sokol\sg_end_pass()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29843) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_gfx.h:6324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6324) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5820b1e798b883c5).

  <a id="reading-method-capi_5820b1e798b883c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L55722)

  WebGPU: возвращает WGPURenderPassEncoder текущего прохода (возвращает 0 при внешнем проходе или в вычислительном проходе)

  **Форма вызова [`sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L55722):**

  ```lm2
  image.gpu\sokol\sg_wgpu_render_pass_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30834) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_gfx.h:6588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6588) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_gfx.h:6589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6589) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a400a586145299da).

  <a id="reading-method-capi_a400a586145299da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-framebuffers-lifetime"></a>
### Создание и освобождение

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer либо массив идентификаторов и его длина; desc описывает подключаемые изображения. Создание заполняет идентификаторы, удаление читает их. |

- [`image.gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L28892)

  **Форма вызова [`glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L28892):**

  ```lm2
  image.gpu\sdl\glCreateFramebuffers(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3039) · [LMX adapter: image.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28885) · [glCreateFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateFramebuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1b073e7cfad99bf).

  <a id="reading-method-capi_e1b073e7cfad99bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L29354)

  **Форма вызова [`glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L29354):**

  ```lm2
  image.gpu\sdl\glDeleteFramebuffers(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1568) · [LMX adapter: image.lm2:29347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29347) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa3a0354b6b87513).

  <a id="reading-method-capi_aa3a0354b6b87513"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29360)

  **Форма вызова [`glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29360):**

  ```lm2
  image.gpu\sdl\glDeleteFramebuffersEXT(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7784) · [LMX adapter: image.lm2:29347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29347) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07e743ddd14a871).

  <a id="reading-method-capi_e07e743ddd14a871"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L28898)

  **Форма вызова [`glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L28898):**

  ```lm2
  image.gpu\sdl\glGenFramebuffers(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1569) · [LMX adapter: image.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28885) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68cacafd18f74040).

  <a id="reading-method-capi_68cacafd18f74040"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L28904)

  **Форма вызова [`glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L28904):**

  ```lm2
  image.gpu\sdl\glGenFramebuffersEXT(input_n input_framebuffers)
  ```

  Источник: [SDL_opengl_glext.h:7785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7785) · [LMX adapter: image.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28885) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d5323b29b8d33f6).

  <a id="reading-method-capi_9d5323b29b8d33f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L57000)

  уничтожить object фреймбуфера

  **Форма вызова [`sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L57000):**

  ```lm2
  image.gpu\sokol\sfb_destroy_framebuffer(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5539) · [LMX adapter: image.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56995)

  Источник: [sokol_framebuffer.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-538) · [LMX adapter: image.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56995) · [sokol_framebuffer.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-539) · [LMX adapter: image.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56995)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_14f001ecf379b527).

  <a id="reading-method-capi_14f001ecf379b527"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L56532)

  создать object фреймбуфера

  **Форма вызова [`sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L56532):**

  ```lm2
  image.gpu\sokol\sfb_make_framebuffer(input_desc)
  ```

  <a id="worked-capi_4bb429fb25b09e58"></a>
  **Пример на LMX · `sfb_make_framebuffer`**

  Соберём входные данные для `sfb_make_framebuffer` в одном описании метода.

  ```lm2
  ReadSfbMakeFramebuffer:
      const: desc :@image.gpu\sokol\sfb_framebuffer_desc
      return: image.gpu\sokol\sfb_framebuffer
      run:
          return: image.gpu\sokol\sfb_make_framebuffer(desc)
  ```

  При вызове `run` получим значение типа `sfb_framebuffer`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_framebuffer.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5526) · [LMX adapter: image.lm2:56526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56526)

  Источник: [sokol_framebuffer.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-536) · [LMX adapter: image.lm2:56526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56526) · [sokol_framebuffer.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-537) · [LMX adapter: image.lm2:56526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56526)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4bb429fb25b09e58).

  <a id="reading-method-capi_4bb429fb25b09e58"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-framebuffers-attachments"></a>
### Подключение изображений и память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Точка подключения, текстура, mip-уровень и слой/грань изображения. |
| `baseViewIndex`, `numViews`, `samples` | Первый слой многовидового изображения, число видов и отсчётов multisampling. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Выбранное свойство подключения, выходные данные и масштаб разрешения по осям. |

- [`image.gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L38731)

  **Форма вызова [`glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L38731):**

  ```lm2
  image.gpu\sdl\glFramebufferPixelLocalStorageSizeEXT(input_target input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1998) · [LMX adapter: image.lm2:38724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38724) · [gl.xml:12488](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12488)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aedcf9b03effc25).

  <a id="reading-method-capi_0aedcf9b03effc25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L15492)

  **Форма вызова [`glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L15492):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1783) · [LMX adapter: image.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15481) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3826ee458a136488).

  <a id="reading-method-capi_3826ee458a136488"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L13227)

  **Форма вызова [`glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L13227):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture1D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1571) · [LMX adapter: image.lm2:13213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13213) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecc6fcfa79913b08).

  <a id="reading-method-capi_ecc6fcfa79913b08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13239)

  **Форма вызова [`glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13239):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture1DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7787) · [LMX adapter: image.lm2:13213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13213) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cf31bc7a4587823).

  <a id="reading-method-capi_6cf31bc7a4587823"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L13251)

  **Форма вызова [`glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L13251):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture2D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1572) · [LMX adapter: image.lm2:13213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13213) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e250a6fea8d5bcef).

  <a id="reading-method-capi_e250a6fea8d5bcef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13330)

  **Форма вызова [`glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13330):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture2DDownsampleIMG(input_target input_attachment input_textarget input_texture input_level input_xscale input_yscale)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2405) · [LMX adapter: image.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13317) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77d276355b9f8b21).

  <a id="reading-method-capi_77d276355b9f8b21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13263)

  **Форма вызова [`glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13263):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture2DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7788) · [LMX adapter: image.lm2:13213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13213) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e57a11504a1729e3).

  <a id="reading-method-capi_e57a11504a1729e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L13348)

  **Форма вызова [`glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L13348):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture2DMultisampleEXT(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1651) · [LMX adapter: image.lm2:13335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13335) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc157224accddf4e).

  <a id="reading-method-capi_cc157224accddf4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13358)

  **Форма вызова [`glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13358):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture2DMultisampleIMG(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2420) · [LMX adapter: image.lm2:13335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13335) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5898e0194d2ff3dc).

  <a id="reading-method-capi_5898e0194d2ff3dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L13283)

  **Форма вызова [`glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L13283):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture3D(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengl_glext.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1573) · [LMX adapter: image.lm2:13268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13268) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99b61d961615e5b5).

  <a id="reading-method-capi_99b61d961615e5b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13296)

  **Форма вызова [`glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13296):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture3DEXT(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengl_glext.h:7789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7789) · [LMX adapter: image.lm2:13268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13268) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faad4380b694fb31).

  <a id="reading-method-capi_faad4380b694fb31"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L13312)

  **Форма вызова [`glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L13312):**

  ```lm2
  image.gpu\sdl\glFramebufferTexture3DOES(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengles2_gl2ext.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-593) · [LMX adapter: image.lm2:13300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13300) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e0b15a83a52a457).

  <a id="reading-method-capi_7e0b15a83a52a457"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L15501)

  **Форма вызова [`glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L15501):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureARB(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3652) · [LMX adapter: image.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15481) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80ea5709b4ee424f).

  <a id="reading-method-capi_80ea5709b4ee424f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L15510)

  **Форма вызова [`glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L15510):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureEXT(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:10414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10414) · [LMX adapter: image.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15481) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ac122339fda5983).

  <a id="reading-method-capi_8ac122339fda5983"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L15542)

  **Форма вызова [`glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L15542):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureFaceARB(input_target input_attachment input_texture input_level input_face)
  ```

  Источник: [SDL_opengl_glext.h:3654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3654) · [LMX adapter: image.lm2:15530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15530) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb0442e797962152).

  <a id="reading-method-capi_fb0442e797962152"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L15551)

  **Форма вызова [`glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L15551):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureFaceEXT(input_target input_attachment input_texture input_level input_face)
  ```

  Источник: [SDL_opengl_glext.h:10415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10415) · [LMX adapter: image.lm2:15530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15530) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_317c120d1a27c914).

  <a id="reading-method-capi_317c120d1a27c914"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L15567)

  **Форма вызова [`glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L15567):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureLayer(input_target input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1579) · [LMX adapter: image.lm2:15556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15556) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95eaa78787891861).

  <a id="reading-method-capi_95eaa78787891861"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L15576)

  **Форма вызова [`glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L15576):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureLayerARB(input_target input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3653) · [LMX adapter: image.lm2:15556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15556) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_726750e701884316).

  <a id="reading-method-capi_726750e701884316"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L15603)

  **Форма вызова [`glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L15603):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureLayerDownsampleIMG(input_target input_attachment input_texture input_level input_layer input_xscale input_yscale)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2406) · [LMX adapter: image.lm2:15590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15590) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d6ca449ac9ba50c).

  <a id="reading-method-capi_7d6ca449ac9ba50c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L15585)

  **Форма вызова [`glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L15585):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureLayerEXT(input_target input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:8663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8663) · [LMX adapter: image.lm2:15556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15556) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cfd2d5337ef2dd7).

  <a id="reading-method-capi_5cfd2d5337ef2dd7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L15642)

  **Форма вызова [`glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L15642):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureMultisampleMultiviewOVR(input_target input_attachment input_texture input_level input_samples input_baseViewIndex input_numViews)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3795) · [LMX adapter: image.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15626) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb043b6b89af7e5a).

  <a id="reading-method-capi_cb043b6b89af7e5a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L15621)

  **Форма вызова [`glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L15621):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureMultiviewOVR(input_target input_attachment input_texture input_level input_baseViewIndex input_numViews)
  ```

  Источник: [SDL_opengl_glext.h:12283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12283) · [LMX adapter: image.lm2:15608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15608) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51d1ae792b7b78dd).

  <a id="reading-method-capi_51d1ae792b7b78dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L15525)

  **Форма вызова [`glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L15525):**

  ```lm2
  image.gpu\sdl\glFramebufferTextureOES(input_target input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengles2_gl2ext.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-396) · [LMX adapter: image.lm2:15514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15514) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d550ba00b464756).

  <a id="reading-method-capi_3d550ba00b464756"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L13494)

  **Форма вызова [`glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L13494):**

  ```lm2
  image.gpu\sdl\glGetFramebufferAttachmentParameteriv(input_target input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1575) · [LMX adapter: image.lm2:13484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13484) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e923888abf3539aa).

  <a id="reading-method-capi_e923888abf3539aa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13503)

  **Форма вызова [`glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13503):**

  ```lm2
  image.gpu\sdl\glGetFramebufferAttachmentParameterivEXT(input_target input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7791) · [LMX adapter: image.lm2:13484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13484) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f356f767cc5905c2).

  <a id="reading-method-capi_f356f767cc5905c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9678)

  **Форма вызова [`glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9678):**

  ```lm2
  image.gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(input_target)
  ```

  <a id="worked-capi_7575af0b4711a8d3"></a>
  **Пример на LMX · `glGetFramebufferPixelLocalStorageSizeEXT`**

  Соберём входные данные для `glGetFramebufferPixelLocalStorageSizeEXT` в одном описании метода.

  ```lm2
  ReadGlGetFramebufferPixelLocalStorageSizeEXT:
      target :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GL_APICALL_GLsizei_GL_APIENTRY
      run:
          return: image.gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(target)
  ```

  При вызове `run` получим значение типа `GL_APICALL_GLsizei_GL_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengles2_gl2ext.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1999) · [LMX adapter: image.lm2:9673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9673) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7575af0b4711a8d3).

  <a id="reading-method-capi_7575af0b4711a8d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L31256)

  **Форма вызова [`glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L31256):**

  ```lm2
  image.gpu\sdl\glGetNamedFramebufferAttachmentParameteriv(input_framebuffer input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3056) · [LMX adapter: image.lm2:31245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31245) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5b258eddae45763).

  <a id="reading-method-capi_a5b258eddae45763"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31264)

  **Форма вызова [`glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31264):**

  ```lm2
  image.gpu\sdl\glGetNamedFramebufferAttachmentParameterivEXT(input_framebuffer input_attachment input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7539) · [LMX adapter: image.lm2:31245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31245) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19d6ca7be758b23b).

  <a id="reading-method-capi_19d6ca7be758b23b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L32799)

  **Форма вызова [`glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L32799):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTexture(input_framebuffer input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3042) · [LMX adapter: image.lm2:32788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32788) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b838611eb4b6ce3d).

  <a id="reading-method-capi_b838611eb4b6ce3d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31164)

  **Форма вызова [`glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31164):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTexture1DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7535) · [LMX adapter: image.lm2:31152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31152) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_daa7a58492b56c2a).

  <a id="reading-method-capi_daa7a58492b56c2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31173)

  **Форма вызова [`glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31173):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTexture2DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7536) · [LMX adapter: image.lm2:31152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31152) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6201677da73c7661).

  <a id="reading-method-capi_6201677da73c7661"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31191)

  **Форма вызова [`glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31191):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTexture3DEXT(input_framebuffer input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Источник: [SDL_opengl_glext.h:7537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7537) · [LMX adapter: image.lm2:31178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31178) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f47f2d1c28e5000).

  <a id="reading-method-capi_7f47f2d1c28e5000"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32807)

  **Форма вызова [`glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32807):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTextureEXT(input_framebuffer input_attachment input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:7547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7547) · [LMX adapter: image.lm2:32788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32788) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18ea8661c3c1d2af).

  <a id="reading-method-capi_18ea8661c3c1d2af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L32825)

  **Форма вызова [`glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L32825):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTextureFaceEXT(input_framebuffer input_attachment input_texture input_level input_face)
  ```

  Источник: [SDL_opengl_glext.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7549) · [LMX adapter: image.lm2:32812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32812) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4309377ce62db64).

  <a id="reading-method-capi_a4309377ce62db64"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L32842)

  **Форма вызова [`glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L32842):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTextureLayer(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3043) · [LMX adapter: image.lm2:32830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32830) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d509ba196b2757f5).

  <a id="reading-method-capi_d509ba196b2757f5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L32851)

  **Форма вызова [`glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L32851):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferTextureLayerEXT(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Источник: [SDL_opengl_glext.h:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7548) · [LMX adapter: image.lm2:32830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32830) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd30b5d1f0a3fd78).

  <a id="reading-method-capi_bd30b5d1f0a3fd78"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L26881)

  **Форма вызова [`glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L26881):**

  ```lm2
  image.gpu\sdl\glBlitFramebuffer(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1577) · [LMX adapter: image.lm2:26859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26859) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6437362a866cf4b5).

  <a id="reading-method-capi_6437362a866cf4b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L26921)

  **Форма вызова [`glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L26921):**

  ```lm2
  image.gpu\sdl\glBlitFramebufferANGLE(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengles2_gl2ext.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-873) · [LMX adapter: image.lm2:26905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26905) · [gl.xml:8207](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bddaac11276d021).

  <a id="reading-method-capi_6bddaac11276d021"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L26901)

  **Форма вызова [`glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L26901):**

  ```lm2
  image.gpu\sdl\glBlitFramebufferEXT(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7684) · [LMX adapter: image.lm2:26859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26859) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52edab2bddc0e578).

  <a id="reading-method-capi_52edab2bddc0e578"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L26941)

  **Форма вызова [`glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L26941):**

  ```lm2
  image.gpu\sdl\glBlitFramebufferNV(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2888) · [LMX adapter: image.lm2:26905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26905) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df3f682bb50e900a).

  <a id="reading-method-capi_df3f682bb50e900a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L41120)

  **Форма вызова [`glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L41120):**

  ```lm2
  image.gpu\sdl\glBlitNamedFramebuffer(input_readFramebuffer input_drawFramebuffer input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3053) · [LMX adapter: image.lm2:41095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41095) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e272eae3adc496f).

  <a id="reading-method-capi_9e272eae3adc496f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L31805)

  **Форма вызова [`glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L31805):**

  ```lm2
  image.gpu\sdl\glClearNamedFramebufferfi(input_framebuffer input_buffer input_drawbuffer input_depth input_stencil)
  ```

  Источник: [SDL_opengl_glext.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3052) · [LMX adapter: image.lm2:31792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31792) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f1a15e0aa44920).

  <a id="reading-method-capi_c9f1a15e0aa44920"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L32246)

  **Форма вызова [`glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L32246):**

  ```lm2
  image.gpu\sdl\glClearNamedFramebufferfv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3051) · [LMX adapter: image.lm2:32235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32235) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84090ab20f515197).

  <a id="reading-method-capi_84090ab20f515197"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L32262)

  **Форма вызова [`glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L32262):**

  ```lm2
  image.gpu\sdl\glClearNamedFramebufferiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3049) · [LMX adapter: image.lm2:32251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32251) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88cc57da3cb373d).

  <a id="reading-method-capi_c88cc57da3cb373d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L32278)

  **Форма вызова [`glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L32278):**

  ```lm2
  image.gpu\sdl\glClearNamedFramebufferuiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:3050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3050) · [LMX adapter: image.lm2:32267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32267) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dfd50e1389106be).

  <a id="reading-method-capi_2dfd50e1389106be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L21863)

  **Форма вызова [`glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L21863):**

  ```lm2
  image.gpu\sdl\glDiscardFramebufferEXT(input_target input_numAttachments input_attachments)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1270) · [LMX adapter: image.lm2:21854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21854) · [gl.xml:11159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c51cc7fa06892cb0).

  <a id="reading-method-capi_c51cc7fa06892cb0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L21850)

  **Форма вызова [`glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L21850):**

  ```lm2
  image.gpu\sdl\glInvalidateFramebuffer(input_target input_numAttachments input_attachments)
  ```

  Источник: [SDL_opengl_glext.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2781) · [LMX adapter: image.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21841) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4936adecbb1d5b).

  <a id="reading-method-capi_4f4936adecbb1d5b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L39511)

  **Форма вызова [`glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L39511):**

  ```lm2
  image.gpu\sdl\glInvalidateNamedFramebufferData(input_framebuffer input_numAttachments input_attachments)
  ```

  Источник: [SDL_opengl_glext.h:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3047) · [LMX adapter: image.lm2:39502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39502) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e8d0c285c80c430).

  <a id="reading-method-capi_9e8d0c285c80c430"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L39531)

  **Форма вызова [`glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L39531):**

  ```lm2
  image.gpu\sdl\glInvalidateNamedFramebufferSubData(input_framebuffer input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3048) · [LMX adapter: image.lm2:39516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39516) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_691422a392dd75e2).

  <a id="reading-method-capi_691422a392dd75e2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L21883)

  **Форма вызова [`glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L21883):**

  ```lm2
  image.gpu\sdl\glInvalidateSubFramebuffer(input_target input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2782) · [LMX adapter: image.lm2:21868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21868) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e20bc738e083fe04).

  <a id="reading-method-capi_e20bc738e083fe04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L41143)

  **Форма вызова [`glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L41143):**

  ```lm2
  image.gpu\sdl\glMulticastBlitFramebufferNV(input_srcGpu input_dstGpu input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Источник: [SDL_opengl_glext.h:10451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10451) · [LMX adapter: image.lm2:41124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41124) · [gl.xml:19180](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24271bf5f5a444ec).

  <a id="reading-method-capi_24271bf5f5a444ec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L4749)

  **Форма вызова [`glClear`](../../docs/core_catalog/bindings/image.lm2#L4749):**

  ```lm2
  image.gpu\sdl\glClear(input_mask)
  ```

  <a id="worked-capi_86d23852989ac87d"></a>
  **Пример на LMX · `glClear`**

  Вызовем `glClear` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glClear(mask)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-791) · [LMX adapter: image.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4743) · [glClear.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClear.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86d23852989ac87d).

  <a id="reading-method-capi_86d23852989ac87d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-framebuffers-query"></a>
### Комплектность и свойства

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `pname`, `param`, `params`, `values` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Выходной массив framebuffer, его ёмкость и фактическое число объектов. |
| `numsamples`, `pixelindex`, `size` | Число отсчётов, номер пикселя и размер выходного массива положений отсчётов. |

- [`image.gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L6191)

  **Форма вызова [`glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L6191):**

  ```lm2
  image.gpu\sdl\glCheckFramebufferStatus(input_target)
  ```

  <a id="worked-capi_f26ac26ea7d3a7ec"></a>
  **Пример на LMX · `glCheckFramebufferStatus`**

  Соберём входные данные для `glCheckFramebufferStatus` в одном описании метода.

  ```lm2
  ReadGlCheckFramebufferStatus:
      target :image.gpu\sdl\GLenum
      return: image.gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image.gpu\sdl\glCheckFramebufferStatus(target)
  ```

  При вызове `run` получим значение типа `GLAPI_GLenum_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1570) · [LMX adapter: image.lm2:6185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6185) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f26ac26ea7d3a7ec).

  <a id="reading-method-capi_f26ac26ea7d3a7ec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L6197)

  **Форма вызова [`glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L6197):**

  ```lm2
  image.gpu\sdl\glCheckFramebufferStatusEXT(input_target)
  ```

  Источник: [SDL_opengl_glext.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7786) · [LMX adapter: image.lm2:6185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6185) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbb464985aa3cade).

  <a id="reading-method-capi_cbb464985aa3cade"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L30528)

  **Форма вызова [`glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L30528):**

  ```lm2
  image.gpu\sdl\glCheckNamedFramebufferStatus(input_framebuffer input_target)
  ```

  Источник: [SDL_opengl_glext.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3054) · [LMX adapter: image.lm2:30520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30520) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ae876df4820a6c5).

  <a id="reading-method-capi_3ae876df4820a6c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L30534)

  **Форма вызова [`glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L30534):**

  ```lm2
  image.gpu\sdl\glCheckNamedFramebufferStatusEXT(input_framebuffer input_target)
  ```

  Источник: [SDL_opengl_glext.h:7534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7534) · [LMX adapter: image.lm2:30520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30520) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_999313e5d669c2ee).

  <a id="reading-method-capi_999313e5d669c2ee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43374)

  **Форма вызова [`glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43374):**

  ```lm2
  image.gpu\sdl\glExtGetFramebuffersQCOM(input_framebuffers input_maxFramebuffers input_numFramebuffers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3861) · [LMX adapter: image.lm2:43365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34196e9df991ab4a).

  <a id="reading-method-capi_34196e9df991ab4a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L15741)

  **Форма вызова [`glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L15741):**

  ```lm2
  image.gpu\sdl\glGetFramebufferParameterfvAMD(input_target input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Источник: [SDL_opengl_glext.h:5773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5773) · [LMX adapter: image.lm2:15728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15728) · [gl.xml:13776](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f40a9557d309d9cf).

  <a id="reading-method-capi_f40a9557d309d9cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16451)

  **Форма вызова [`glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16451):**

  ```lm2
  image.gpu\sdl\glGetFramebufferParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2775) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fed1e87bcedb93e6).

  <a id="reading-method-capi_fed1e87bcedb93e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33759)

  **Форма вызова [`glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33759):**

  ```lm2
  image.gpu\sdl\glGetFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7545) · [LMX adapter: image.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33750) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82b00225c8e61512).

  <a id="reading-method-capi_82b00225c8e61512"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L16458)

  **Форма вызова [`glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L16458):**

  ```lm2
  image.gpu\sdl\glGetFramebufferParameterivMESA(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9681) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c6b148841715bfd).

  <a id="reading-method-capi_6c6b148841715bfd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L33065)

  **Форма вызова [`glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L33065):**

  ```lm2
  image.gpu\sdl\glGetNamedFramebufferParameterfvAMD(input_framebuffer input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Источник: [SDL_opengl_glext.h:5774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5774) · [LMX adapter: image.lm2:33051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33051) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_089bec03530768b0).

  <a id="reading-method-capi_089bec03530768b0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L33746)

  **Форма вызова [`glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L33746):**

  ```lm2
  image.gpu\sdl\glGetNamedFramebufferParameteriv(input_framebuffer input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3055) · [LMX adapter: image.lm2:33737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33737) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44d4f70dcda31aa6).

  <a id="reading-method-capi_44d4f70dcda31aa6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33766)

  **Форма вызова [`glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33766):**

  ```lm2
  image.gpu\sdl\glGetNamedFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7577) · [LMX adapter: image.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33750) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff3dadc468f6bfa2).

  <a id="reading-method-capi_ff3dadc468f6bfa2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8898)

  **Форма вызова [`glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8898):**

  ```lm2
  image.gpu\sdl\glIsFramebuffer(input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1566) · [LMX adapter: image.lm2:8893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8893) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca938d2ed3402a52).

  <a id="reading-method-capi_ca938d2ed3402a52"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8903)

  **Форма вызова [`glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8903):**

  ```lm2
  image.gpu\sdl\glIsFramebufferEXT(input_framebuffer)
  ```

  Источник: [SDL_opengl_glext.h:7782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7782) · [LMX adapter: image.lm2:8893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8893) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_258598cc8052d152).

  <a id="reading-method-capi_258598cc8052d152"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L46276)

  **Форма вызова [`glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L46276):**

  ```lm2
  image.gpu\sdl\glResolveMultisampleFramebufferAPPLE()
  ```

  Источник: [SDL_opengles2_gl2ext.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-974) · [LMX adapter: image.lm2:46261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46261)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38e9237b79d7b6ea).

  <a id="reading-method-capi_38e9237b79d7b6ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-framebuffers-destination"></a>
### Буферы чтения и записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `buf`, `bufs`, `n`, `src`, `mode` | Выбранный буфер чтения либо массив буферов записи и его длина. |
| `index`, `indices`, `location` | Индексы целей и соответствующие выходные позиции shader. |

- [`image.gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30498)

  **Форма вызова [`glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30498):**

  ```lm2
  image.gpu\sdl\glFramebufferDrawBufferEXT(input_framebuffer input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7542) · [LMX adapter: image.lm2:30491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30491) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3182beffdc801336).

  <a id="reading-method-capi_3182beffdc801336"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L39490)

  **Форма вызова [`glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L39490):**

  ```lm2
  image.gpu\sdl\glFramebufferDrawBuffersEXT(input_framebuffer input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:7543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7543) · [LMX adapter: image.lm2:39481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39481) · [gl.xml:12451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4b61ad25b600104).

  <a id="reading-method-capi_e4b61ad25b600104"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30504)

  **Форма вызова [`glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30504):**

  ```lm2
  image.gpu\sdl\glFramebufferReadBufferEXT(input_framebuffer input_mode)
  ```

  Источник: [SDL_opengl_glext.h:7544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7544) · [LMX adapter: image.lm2:30491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30491) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c2389d94413078).

  <a id="reading-method-capi_06c2389d94413078"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L30487)

  **Форма вызова [`glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L30487):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferDrawBuffer(input_framebuffer input_buf)
  ```

  Источник: [SDL_opengl_glext.h:3044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3044) · [LMX adapter: image.lm2:30475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30475) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce4de7392485b800).

  <a id="reading-method-capi_ce4de7392485b800"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L39498)

  **Форма вызова [`glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L39498):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferDrawBuffers(input_framebuffer input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3045) · [LMX adapter: image.lm2:39481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39481) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_279f374a86da918c).

  <a id="reading-method-capi_279f374a86da918c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L30516)

  **Форма вызова [`glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L30516):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferReadBuffer(input_framebuffer input_src)
  ```

  Источник: [SDL_opengl_glext.h:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3046) · [LMX adapter: image.lm2:30508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30508) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37910ce850dae511).

  <a id="reading-method-capi_37910ce850dae511"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L5816)

  **Форма вызова [`glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L5816):**

  ```lm2
  image.gpu\sdl\glDrawBuffer(input_mode)
  ```

  <a id="worked-capi_13de91a395fb1122"></a>
  **Пример на LMX · `glDrawBuffer`**

  Посчитаем вызовы `glDrawBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glDrawBuffer(mode)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-831) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5787) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13de91a395fb1122).

  <a id="reading-method-capi_13de91a395fb1122"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L29167)

  **Форма вызова [`glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L29167):**

  ```lm2
  image.gpu\sdl\glDrawBuffers(input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1041) · [LMX adapter: image.lm2:29159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29159) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e775df1950ba7079).

  <a id="reading-method-capi_e775df1950ba7079"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L29174)

  **Форма вызова [`glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L29174):**

  ```lm2
  image.gpu\sdl\glDrawBuffersARB(input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3421) · [LMX adapter: image.lm2:29159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29159) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ed70a8b26752d18).

  <a id="reading-method-capi_3ed70a8b26752d18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L29181)

  **Форма вызова [`glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L29181):**

  ```lm2
  image.gpu\sdl\glDrawBuffersATI(input_n input_bufs)
  ```

  Источник: [SDL_opengl_glext.h:6342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6342) · [LMX adapter: image.lm2:29159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29159) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8f6ef4de71c498e).

  <a id="reading-method-capi_a8f6ef4de71c498e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29193)

  **Форма вызова [`glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L29193):**

  ```lm2
  image.gpu\sdl\glDrawBuffersEXT(input_n input_bufs)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1349) · [LMX adapter: image.lm2:29185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29185) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a64f9d0272b82bea).

  <a id="reading-method-capi_a64f9d0272b82bea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L28248)

  **Форма вызова [`glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L28248):**

  ```lm2
  image.gpu\sdl\glDrawBuffersIndexedEXT(input_n input_location input_indices)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1671) · [LMX adapter: image.lm2:28239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28239) · [gl.xml:11290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b241c3ed9dca7b96).

  <a id="reading-method-capi_b241c3ed9dca7b96"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L29199)

  **Форма вызова [`glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L29199):**

  ```lm2
  image.gpu\sdl\glDrawBuffersNV(input_n input_bufs)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2794) · [LMX adapter: image.lm2:29185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29185) · [gl.xml:11296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_236d6b96d54ae3e7).

  <a id="reading-method-capi_236d6b96d54ae3e7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L5836)

  **Форма вызова [`glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L5836):**

  ```lm2
  image.gpu\sdl\glReadBuffer(input_mode)
  ```

  Источник: [SDL_opengl.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-833) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5787) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b44cbc102276776d).

  <a id="reading-method-capi_b44cbc102276776d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L18257)

  **Форма вызова [`glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L18257):**

  ```lm2
  image.gpu\sdl\glReadBufferIndexedEXT(input_src input_index)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1670) · [LMX adapter: image.lm2:18250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18250) · [gl.xml:22346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b184d8aaa308abe).

  <a id="reading-method-capi_1b184d8aaa308abe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L5852)

  **Форма вызова [`glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L5852):**

  ```lm2
  image.gpu\sdl\glReadBufferNV(input_mode)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3539) · [LMX adapter: image.lm2:5847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5847) · [gl.xml:22351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d20b5e9513fdea60).

  <a id="reading-method-capi_d20b5e9513fdea60"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L41696)

  **Форма вызова [`glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L41696):**

  ```lm2
  image.gpu\sdl\glFramebufferFoveationConfigQCOM(input_framebuffer input_numLayers input_focalPointsPerLayer input_requestedFeatures input_providedFeatures)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3898) · [LMX adapter: image.lm2:41686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41686) · [gl.xml:12463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5e128e5793bcab5).

  <a id="reading-method-capi_a5e128e5793bcab5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41538)

  **Форма вызова [`glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41538):**

  ```lm2
  image.gpu\sdl\glFramebufferFoveationParametersQCOM(input_framebuffer input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3899) · [LMX adapter: image.lm2:41525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41525) · [gl.xml:12471](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2094848dcec659fe).

  <a id="reading-method-capi_2094848dcec659fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L14069)

  **Форма вызова [`glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L14069):**

  ```lm2
  image.gpu\sdl\glFramebufferParameteri(input_target input_pname input_param)
  ```

  <a id="worked-capi_90680d3989b4a9b6"></a>
  **Пример на LMX · `glFramebufferParameteri`**

  Посчитаем вызовы `glFramebufferParameteri` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glFramebufferParameteri(target pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2774) · [LMX adapter: image.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14054) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90680d3989b4a9b6).

  <a id="reading-method-capi_90680d3989b4a9b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L14076)

  **Форма вызова [`glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L14076):**

  ```lm2
  image.gpu\sdl\glFramebufferParameteriMESA(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:9680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9680) · [LMX adapter: image.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14054) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e0872f26015be91).

  <a id="reading-method-capi_6e0872f26015be91"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L23158)

  **Форма вызова [`glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L23158):**

  ```lm2
  image.gpu\sdl\glFramebufferSampleLocationsfvARB(input_target input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4300) · [LMX adapter: image.lm2:23147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23147) · [gl.xml:12522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e600877fee6cf0f3).

  <a id="reading-method-capi_e600877fee6cf0f3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L23166)

  **Форма вызова [`glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L23166):**

  ```lm2
  image.gpu\sdl\glFramebufferSampleLocationsfvNV(input_target input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:11331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11331) · [LMX adapter: image.lm2:23147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23147) · [gl.xml:12529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96525ac64ebe77df).

  <a id="reading-method-capi_96525ac64ebe77df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L23837)

  **Форма вызова [`glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L23837):**

  ```lm2
  image.gpu\sdl\glFramebufferSamplePositionsfvAMD(input_target input_numsamples input_pixelindex input_values)
  ```

  Источник: [SDL_opengl_glext.h:5771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5771) · [LMX adapter: image.lm2:23827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23827) · [gl.xml:12536](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66e67eec9cc59abf).

  <a id="reading-method-capi_66e67eec9cc59abf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L41666)

  **Форма вызова [`glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L41666):**

  ```lm2
  image.gpu\sdl\glMulticastFramebufferSampleLocationsfvNV(input_gpu input_framebuffer input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:10452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10452) · [LMX adapter: image.lm2:41655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41655) · [gl.xml:19233](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41fa525dde5377cd).

  <a id="reading-method-capi_41fa525dde5377cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L31474)

  **Форма вызова [`glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L31474):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferParameteri(input_framebuffer input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3041) · [LMX adapter: image.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31465) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06754e2b7740f89b).

  <a id="reading-method-capi_06754e2b7740f89b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31481)

  **Форма вызова [`glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31481):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferParameteriEXT(input_framebuffer input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:7576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7576) · [LMX adapter: image.lm2:31465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1367e4e21117c88).

  <a id="reading-method-capi_f1367e4e21117c88"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L41412)

  **Форма вызова [`glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L41412):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferSampleLocationsfvARB(input_framebuffer input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4301) · [LMX adapter: image.lm2:41402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41402) · [gl.xml:19433](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6c4874ab1cc9e49).

  <a id="reading-method-capi_e6c4874ab1cc9e49"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L41420)

  **Форма вызова [`glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L41420):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferSampleLocationsfvNV(input_framebuffer input_start input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:11332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11332) · [LMX adapter: image.lm2:41402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41402) · [gl.xml:19440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53390c638d86075).

  <a id="reading-method-capi_e53390c638d86075"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L41762)

  **Форма вызова [`glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L41762):**

  ```lm2
  image.gpu\sdl\glNamedFramebufferSamplePositionsfvAMD(input_framebuffer input_numsamples input_pixelindex input_values)
  ```

  Источник: [SDL_opengl_glext.h:5772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5772) · [LMX adapter: image.lm2:41753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41753) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f757266491fe0bc5).

  <a id="reading-method-capi_f757266491fe0bc5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-framebuffers-managed"></a>
### Настройка и изменение framebuffer

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `desc` | Framebuffer и описание его подключений/состояния. |

- [`image.gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L55317)

  изменить размер внутренних изображений (без операций, если изменение размера не требуется), вернуть true, когда изображения необходимо создать заново

  **Форма вызова [`sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L55317):**

  ```lm2
  image.gpu\sokol\sfb_resize(input_fb input_desc)
  ```

  <a id="worked-capi_52e8da7ad0fd667e"></a>
  **Пример на LMX · `sfb_resize`**

  Сохраним ответ `sfb_resize` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sfb_resize(fb desc)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_framebuffer.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5612) · [LMX adapter: image.lm2:55309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55309)

  Источник: [sokol_framebuffer.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-540) · [LMX adapter: image.lm2:55309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55309) · [sokol_framebuffer.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-541) · [LMX adapter: image.lm2:55309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55309)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_52e8da7ad0fd667e).

  <a id="reading-method-capi_52e8da7ad0fd667e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L56521)

  настройка сокол-фреймбуфера

  **Форма вызова [`sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L56521):**

  ```lm2
  image.gpu\sokol\sfb_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5506) · [LMX adapter: image.lm2:56516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56516)

  Источник: [sokol_framebuffer.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-531) · [LMX adapter: image.lm2:56516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56516) · [sokol_framebuffer.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-532) · [LMX adapter: image.lm2:56516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56516)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_11c4cd32053f073a).

  <a id="reading-method-capi_11c4cd32053f073a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56254)

  выключение sokol-framebuffer

  **Форма вызова [`sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56254):**

  ```lm2
  image.gpu\sokol\sfb_shutdown()
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5517) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_framebuffer.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-533) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_framebuffer.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-534) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_277e5712b3f60aaa).

  <a id="reading-method-capi_277e5712b3f60aaa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L55329)

  обновить содержимое framebuffer и/или цветовой палитры (должен вызываться вне любого прохода sokol-gfx)

  **Форма вызова [`sfb_update`](../../docs/core_catalog/bindings/image.lm2#L55329):**

  ```lm2
  image.gpu\sokol\sfb_update(input_fb input_desc)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5648) · [LMX adapter: image.lm2:55322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55322)

  Источник: [sokol_framebuffer.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-542) · [LMX adapter: image.lm2:55322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55322) · [sokol_framebuffer.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-543) · [LMX adapter: image.lm2:55322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55322)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_54a5499b232860c8).

  <a id="reading-method-capi_54a5499b232860c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
