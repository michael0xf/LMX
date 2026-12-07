# Кадровые буферы и render targets

Кадровые буферы и render targets — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L41793)

  Начинает этап рендеринга командного buffer.

  **Результат:** handle прохода рендеринга.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\BeginGPURenderPass(command_buffer := input_command_buffer; color_target_infos := input_color_target_infos; num_color_targets := input_num_color_targets; depth_stencil_target_info := input_depth_stencil_target_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.c:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L1782) · [SDL_gpu.h:3251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb2725d3f8435997).

- [`image\gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L44651)

  Завершает данный проход рендеринга.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\EndGPURenderPass(render_pass := input_render_pass)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3651) · [SDL_gpu.h:3661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de3cdba1bbe747e).

- [`image\gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L44766)

  Получите текущую render target.

  **Результат:** текущая render target или NULL для render target по умолчанию.

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\GetRenderTarget(renderer := input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_render.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1514) · [SDL_render.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d82169afd5d03a4b).

- [`image\gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L43286)

  Установите texture в качестве текущей цели рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\SetRenderTarget(renderer := input_renderer; texture := input_texture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_render.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1487) · [SDL_render.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_deab1c7bf09c9096).

- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L44138)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glApplyFramebufferAttachmentCMAAINTEL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15e5e6b92e77abd6).

- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L20808)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindFramebuffer(target := input_target; framebuffer := input_framebuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d410ff438b9f0b2).

- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L20814)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindFramebufferEXT(target := input_target; framebuffer := input_framebuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7783)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d91064ebe619ae00).

- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L20998)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindRenderbuffer(target := input_target; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1561)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfb31b79733a37ce).

- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L21004)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBindRenderbufferEXT(target := input_target; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7777)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e37919db508bf8b).

- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L27922)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCreateRenderbuffers(n := input_n; renderbuffers := input_renderbuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3057)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61e1148682aa8049).

- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L27272)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffers(n := input_n; renderbuffers := input_renderbuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a8c86fb9fb45894).

- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L27278)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffersEXT(n := input_n; renderbuffers := input_renderbuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a285cccb48e9b768).

- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L11900)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEGLImageTargetRenderbufferStorageOES(target := input_target; image := input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11daae99cf22dae7).

- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41679)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glExtGetRenderbuffersQCOM(renderbuffers := input_renderbuffers; maxRenderbuffers := input_maxRenderbuffers; numRenderbuffers := input_numRenderbuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a370732a1cccf40).

- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L12343)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbuffer(target := input_target; attachment := input_attachment; renderbuffertarget := input_renderbuffertarget; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb7a16abd73db056).

- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L12351)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbufferEXT(target := input_target; attachment := input_attachment; renderbuffertarget := input_renderbuffertarget; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7645fef67e635d1).

- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L27928)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenRenderbuffers(n := input_n; renderbuffers := input_renderbuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab76b35e3537b92b).

- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L27934)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenRenderbuffersEXT(n := input_n; renderbuffers := input_renderbuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7779)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a6a784dfea33f57).

- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L32522)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameteriv(renderbuffer := input_renderbuffer; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3060)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c1e56c8f69a7a5).

- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32529)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameterivEXT(renderbuffer := input_renderbuffer; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2376ec75da21ba18).

- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16036)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameteriv(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dc0d4376e58fff8).

- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16043)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameterivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7781)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feb5d18af20bddde).

- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L7365)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsRenderbuffer(renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa0dbb3d948562b3).

- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L7370)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsRenderbufferEXT(renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454134f2d5cf9138).

- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L14495)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMultiTexRenderbufferEXT(texunit := input_texunit; target := input_target; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3074d3ee1d53c075).

- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L29311)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbuffer(framebuffer := input_framebuffer; attachment := input_attachment; renderbuffertarget := input_renderbuffertarget; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3040)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67891de8bd60849c).

- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29319)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbufferEXT(framebuffer := input_framebuffer; attachment := input_attachment; renderbuffertarget := input_renderbuffertarget; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_453b54ddd9663c97).

- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L30726)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorage(renderbuffer := input_renderbuffer; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23f028ba61f256f4).

- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L30734)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageEXT(renderbuffer := input_renderbuffer; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7530)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74a05c04367e4f76).

- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L36784)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisample(renderbuffer := input_renderbuffer; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c1cd5b7a90cfc27).

- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L37057)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleAdvancedAMD(renderbuffer := input_renderbuffer; samples := input_samples; storageSamples := input_storageSamples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cf164f3fd41b4b).

- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L37038)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleCoverageEXT(renderbuffer := input_renderbuffer; coverageSamples := input_coverageSamples; colorSamples := input_colorSamples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b777fff750bfe05e).

- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L36793)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleEXT(renderbuffer := input_renderbuffer; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c5d5bcc8c0bfd66).

- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L14163)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorage(target := input_target; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dcd404eb1a53d4c).

- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14171)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageEXT(target := input_target; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84dd07fdb67cade).

- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L19421)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisample(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_349940d74f475a93).

- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L19447)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleANGLE(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83c3db36d6f669c9).

- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19456)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAPPLE(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f95e4535f09dffd2).

- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L20147)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAdvancedAMD(target := input_target; samples := input_samples; storageSamples := input_storageSamples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5755)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e052a62bccc126a).

- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L20128)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleCoverageNV(target := input_target; coverageSamples := input_coverageSamples; colorSamples := input_colorSamples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0039ba9b09bc1bf1).

- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L19430)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleEXT(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d1a19a632fe5c26).

- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L19465)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleIMG(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc2c6704b9f4044c).

- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L19474)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleNV(target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d46056b5675678fc).

- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L21010)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTexRenderbufferNV(target := input_target; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d611e9bba1b6bed).

- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30924)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureRenderbufferEXT(texture := input_texture; target := input_target; renderbuffer := input_renderbuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0e58fef7eac1821).

- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L51413)

  рисовать содержимое фреймбуфера с помощью shader по умолчанию (должен вызываться внутри прохода рендеринга sokol-gfx)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_render(fb := input_fb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L544) · [sokol_framebuffer.h:545](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_28e1fb3c968a5a5c).

- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L53225)

  отрисовать содержимое фреймбуфера с помощью внедренного shader (должен вызываться внутри прохода рендеринга sokol-gfx)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_render_ex(fb := input_fb; desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L546) · [sokol_framebuffer.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bfc15723a39ef88a).

- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L51075)

  function рендеринга и вычисления

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_begin_pass(pass := input_pass)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6310](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6310) · [sokol_gfx.h:6311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083a7f9f856384e9).

- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L54608)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_end_pass()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6324](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5820b1e798b883c5).

- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L54110)

  WebGPU: возвращает WGPURenderPassEncoder текущего прохода (возвращает 0 при внешнем проходе или в вычислительном проходе)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_render_pass_encoder()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6588](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6588) · [sokol_gfx.h:6589](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a400a586145299da).

<a id="family-framebuffers-lifetime"></a>
### Создание и освобождение

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer либо массив идентификаторов и его длина; desc описывает подключаемые изображения. Создание заполняет идентификаторы, удаление читает их. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L27763)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCreateFramebuffers(n := input_n; framebuffers := input_framebuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3039)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1b073e7cfad99bf).

- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L27142)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffers(n := input_n; framebuffers := input_framebuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1568)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa3a0354b6b87513).

- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L27148)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffersEXT(n := input_n; framebuffers := input_framebuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07e743ddd14a871).

- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L27769)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenFramebuffers(n := input_n; framebuffers := input_framebuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68cacafd18f74040).

- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L27775)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenFramebuffersEXT(n := input_n; framebuffers := input_framebuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d5323b29b8d33f6).

- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L51407)

  уничтожить object фреймбуфера

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_destroy_framebuffer(fb := input_fb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:538](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L538) · [sokol_framebuffer.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_14f001ecf379b527).

- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L50958)

  создать object фреймбуфера

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_make_framebuffer(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L536) · [sokol_framebuffer.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4bb429fb25b09e58).

<a id="family-framebuffers-attachments"></a>
### Подключение изображений и память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Точка подключения, текстура, mip-уровень и слой/грань изображения. |
| `baseViewIndex`, `numViews`, `samples` | Первый слой многовидового изображения, число видов и отсчётов multisampling. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Выбранное свойство подключения, выходные данные и масштаб разрешения по осям. |

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L36750)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferPixelLocalStorageSizeEXT(target := input_target; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1998)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0aedcf9b03effc25).

- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L14573)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1783)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3826ee458a136488).

- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L12384)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1D(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1571)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecc6fcfa79913b08).

- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L12393)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1DEXT(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7787)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cf31bc7a4587823).

- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L12402)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2D(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e250a6fea8d5bcef).

- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L12482)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DDownsampleIMG(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; xscale := input_xscale; yscale := input_yscale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77d276355b9f8b21).

- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L12411)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DEXT(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e57a11504a1729e3).

- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L12502)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleEXT(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; samples := input_samples)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1651)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc157224accddf4e).

- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L12512)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleIMG(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; samples := input_samples)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5898e0194d2ff3dc).

- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L12450)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3D(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; zoffset := input_zoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1573)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99b61d961615e5b5).

- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L12460)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DEXT(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; zoffset := input_zoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faad4380b694fb31).

- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L12431)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DOES(target := input_target; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; zoffset := input_zoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e0b15a83a52a457).

- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L14581)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureARB(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3652)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80ea5709b4ee424f).

- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L14589)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureEXT(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10414)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ac122339fda5983).

- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L14622)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceARB(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; face := input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb0442e797962152).

- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L14631)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceEXT(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; face := input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10415)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_317c120d1a27c914).

- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L14649)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayer(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; layer := input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95eaa78787891861).

- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L14658)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerARB(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; layer := input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_726750e701884316).

- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14689)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerDownsampleIMG(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; layer := input_layer; xscale := input_xscale; yscale := input_yscale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d6ca449ac9ba50c).

- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L14667)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerEXT(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; layer := input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cfd2d5337ef2dd7).

- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L14731)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultisampleMultiviewOVR(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; samples := input_samples; baseViewIndex := input_baseViewIndex; numViews := input_numViews)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb043b6b89af7e5a).

- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L14709)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultiviewOVR(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level; baseViewIndex := input_baseViewIndex; numViews := input_numViews)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51d1ae792b7b78dd).

- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L14604)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferTextureOES(target := input_target; attachment := input_attachment; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d550ba00b464756).

- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L12812)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameteriv(target := input_target; attachment := input_attachment; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e923888abf3539aa).

- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L12820)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameterivEXT(target := input_target; attachment := input_attachment; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f356f767cc5905c2).

- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L7460)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1999)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7575af0b4711a8d3).

- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L29505)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameteriv(framebuffer := input_framebuffer; attachment := input_attachment; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5b258eddae45763).

- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L29513)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameterivEXT(framebuffer := input_framebuffer; attachment := input_attachment; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19d6ca7be758b23b).

- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L31077)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture(framebuffer := input_framebuffer; attachment := input_attachment; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3042)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b838611eb4b6ce3d).

- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L29352)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture1DEXT(framebuffer := input_framebuffer; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_daa7a58492b56c2a).

- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L29361)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture2DEXT(framebuffer := input_framebuffer; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6201677da73c7661).

- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L29381)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture3DEXT(framebuffer := input_framebuffer; attachment := input_attachment; textarget := input_textarget; texture := input_texture; level := input_level; zoffset := input_zoffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f47f2d1c28e5000).

- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L31085)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureEXT(framebuffer := input_framebuffer; attachment := input_attachment; texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18ea8661c3c1d2af).

- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L31103)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureFaceEXT(framebuffer := input_framebuffer; attachment := input_attachment; texture := input_texture; level := input_level; face := input_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4309377ce62db64).

- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L31121)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayer(framebuffer := input_framebuffer; attachment := input_attachment; texture := input_texture; level := input_level; layer := input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d509ba196b2757f5).

- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L31130)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayerEXT(framebuffer := input_framebuffer; attachment := input_attachment; texture := input_texture; level := input_level; layer := input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd30b5d1f0a3fd78).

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

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L25267)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBlitFramebuffer(srcX0 := input_srcX0; srcY0 := input_srcY0; srcX1 := input_srcX1; srcY1 := input_srcY1; dstX0 := input_dstX0; dstY0 := input_dstY0; dstX1 := input_dstX1; dstY1 := input_dstY1; mask := input_mask; filter := input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1577)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6437362a866cf4b5).

- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L25308)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBlitFramebufferANGLE(srcX0 := input_srcX0; srcY0 := input_srcY0; srcX1 := input_srcX1; srcY1 := input_srcY1; dstX0 := input_dstX0; dstY0 := input_dstY0; dstX1 := input_dstX1; dstY1 := input_dstY1; mask := input_mask; filter := input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L873)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bddaac11276d021).

- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L25281)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBlitFramebufferEXT(srcX0 := input_srcX0; srcY0 := input_srcY0; srcX1 := input_srcX1; srcY1 := input_srcY1; dstX0 := input_dstX0; dstY0 := input_dstY0; dstX1 := input_dstX1; dstY1 := input_dstY1; mask := input_mask; filter := input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52edab2bddc0e578).

- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L25322)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBlitFramebufferNV(srcX0 := input_srcX0; srcY0 := input_srcY0; srcX1 := input_srcX1; srcY1 := input_srcY1; dstX0 := input_dstX0; dstY0 := input_dstY0; dstX1 := input_dstX1; dstY1 := input_dstY1; mask := input_mask; filter := input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2888)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df3f682bb50e900a).

- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L39196)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBlitNamedFramebuffer(readFramebuffer := input_readFramebuffer; drawFramebuffer := input_drawFramebuffer; srcX0 := input_srcX0; srcY0 := input_srcY0; srcX1 := input_srcX1; srcY1 := input_srcY1; dstX0 := input_dstX0; dstY0 := input_dstY0; dstX1 := input_dstX1; dstY1 := input_dstY1; mask := input_mask; filter := input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3053)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e272eae3adc496f).

- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L29995)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfi(framebuffer := input_framebuffer; buffer := input_buffer; drawbuffer := input_drawbuffer; depth := input_depth; stencil := input_stencil)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3052)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f1a15e0aa44920).

- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L30488)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfv(framebuffer := input_framebuffer; buffer := input_buffer; drawbuffer := input_drawbuffer; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3051)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84090ab20f515197).

- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L30504)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferiv(framebuffer := input_framebuffer; buffer := input_buffer; drawbuffer := input_drawbuffer; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3049)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88cc57da3cb373d).

- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L30520)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferuiv(framebuffer := input_framebuffer; buffer := input_buffer; drawbuffer := input_drawbuffer; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3050)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dfd50e1389106be).

- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L20272)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDiscardFramebufferEXT(target := input_target; numAttachments := input_numAttachments; attachments := input_attachments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c51cc7fa06892cb0).

- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L20259)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glInvalidateFramebuffer(target := input_target; numAttachments := input_numAttachments; attachments := input_attachments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2781)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4936adecbb1d5b).

- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L37283)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferData(framebuffer := input_framebuffer; numAttachments := input_numAttachments; attachments := input_attachments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e8d0c285c80c430).

- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L37305)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferSubData(framebuffer := input_framebuffer; numAttachments := input_numAttachments; attachments := input_attachments; x := input_x; y := input_y; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_691422a392dd75e2).

- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L20294)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glInvalidateSubFramebuffer(target := input_target; numAttachments := input_numAttachments; attachments := input_attachments; x := input_x; y := input_y; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2782)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e20bc738e083fe04).

- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L39227)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMulticastBlitFramebufferNV(srcGpu := input_srcGpu; dstGpu := input_dstGpu; srcX0 := input_srcX0; srcY0 := input_srcY0; srcX1 := input_srcX1; srcY1 := input_srcY1; dstX0 := input_dstX0; dstY0 := input_dstY0; dstX1 := input_dstX1; dstY1 := input_dstY1; mask := input_mask; filter := input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24271bf5f5a444ec).

- [`image\gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L2453)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glClear(mask := input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86d23852989ac87d).

<a id="family-framebuffers-query"></a>
### Комплектность и свойства

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `pname`, `param`, `params`, `values` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Выходной массив framebuffer, его ёмкость и фактическое число объектов. |
| `numsamples`, `pixelindex`, `size` | Число отсчётов, номер пикселя и размер выходного массива положений отсчётов. |

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L3873)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatus(target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f26ac26ea7d3a7ec).

- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L3878)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatusEXT(target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7786)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbb464985aa3cade).

- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L28778)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatus(framebuffer := input_framebuffer; target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ae876df4820a6c5).

- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L28784)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatusEXT(framebuffer := input_framebuffer; target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_999313e5d669c2ee).

- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41653)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glExtGetFramebuffersQCOM(framebuffers := input_framebuffers; maxFramebuffers := input_maxFramebuffers; numFramebuffers := input_numFramebuffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3861)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34196e9df991ab4a).

- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L14835)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterfvAMD(target := input_target; pname := input_pname; numsamples := input_numsamples; pixelindex := input_pixelindex; size := input_size; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5773)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f40a9557d309d9cf).

- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L15966)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameteriv(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fed1e87bcedb93e6).

- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32295)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivEXT(framebuffer := input_framebuffer; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7545)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82b00225c8e61512).

- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L15973)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivMESA(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c6b148841715bfd).

- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L31341)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterfvAMD(framebuffer := input_framebuffer; pname := input_pname; numsamples := input_numsamples; pixelindex := input_pixelindex; size := input_size; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_089bec03530768b0).

- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L32282)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameteriv(framebuffer := input_framebuffer; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44d4f70dcda31aa6).

- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32302)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterivEXT(framebuffer := input_framebuffer; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7577)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff3dadc468f6bfa2).

- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L6645)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsFramebuffer(framebuffer := input_framebuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca938d2ed3402a52).

- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L6650)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsFramebufferEXT(framebuffer := input_framebuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7782)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_258598cc8052d152).

- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L44413)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glResolveMultisampleFramebufferAPPLE()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengles2_gl2ext.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38e9237b79d7b6ea).

<a id="family-framebuffers-destination"></a>
### Буферы чтения и записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `buf`, `bufs`, `n`, `src`, `mode` | Выбранный буфер чтения либо массив буферов записи и его длина. |
| `index`, `indices`, `location` | Индексы целей и соответствующие выходные позиции shader. |

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28750)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBufferEXT(framebuffer := input_framebuffer; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3182beffdc801336).

- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L37263)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBuffersEXT(framebuffer := input_framebuffer; n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7543)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4b61ad25b600104).

- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28756)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferReadBufferEXT(framebuffer := input_framebuffer; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7544)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c2389d94413078).

- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L28739)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffer(framebuffer := input_framebuffer; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce4de7392485b800).

- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L37270)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffers(framebuffer := input_framebuffer; n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_279f374a86da918c).

- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L28767)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferReadBuffer(framebuffer := input_framebuffer; src := input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3046)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37910ce850dae511).

- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L3525)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffer(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L831)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13de91a395fb1122).

- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L26961)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffers(n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1041)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e775df1950ba7079).

- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L26967)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffersARB(n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ed70a8b26752d18).

- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L26973)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffersATI(n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8f6ef4de71c498e).

- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L26984)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffersEXT(n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a64f9d0272b82bea).

- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L26502)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffersIndexedEXT(n := input_n; location := input_location; indices := input_indices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1671)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b241c3ed9dca7b96).

- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L26990)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDrawBuffersNV(n := input_n; bufs := input_bufs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_236d6b96d54ae3e7).

- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L3541)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReadBuffer(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L833)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b44cbc102276776d).

- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L17061)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReadBufferIndexedEXT(src := input_src; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1670)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b184d8aaa308abe).

- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L3556)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReadBufferNV(mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d20b5e9513fdea60).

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

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L39819)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationConfigQCOM(framebuffer := input_framebuffer; numLayers := input_numLayers; focalPointsPerLayer := input_focalPointsPerLayer; requestedFeatures := input_requestedFeatures; providedFeatures := input_providedFeatures)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5e128e5793bcab5).

- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L39640)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationParametersQCOM(framebuffer := input_framebuffer; layer := input_layer; focalPoint := input_focalPoint; focalX := input_focalX; focalY := input_focalY; gainX := input_gainX; gainY := input_gainY; foveaArea := input_foveaArea)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3899)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2094848dcec659fe).

- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L13225)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferParameteri(target := input_target; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90680d3989b4a9b6).

- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L13232)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferParameteriMESA(target := input_target; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e0872f26015be91).

- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L21633)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvARB(target := input_target; start := input_start; count := input_count; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e600877fee6cf0f3).

- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L21641)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvNV(target := input_target; start := input_start; count := input_count; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96525ac64ebe77df).

- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L22395)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFramebufferSamplePositionsfvAMD(target := input_target; numsamples := input_numsamples; pixelindex := input_pixelindex; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5771)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66e67eec9cc59abf).

- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L39783)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMulticastFramebufferSampleLocationsfvNV(gpu := input_gpu; framebuffer := input_framebuffer; start := input_start; count := input_count; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10452)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41fa525dde5377cd).

- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L29664)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteri(framebuffer := input_framebuffer; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3041)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06754e2b7740f89b).

- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L29671)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteriEXT(framebuffer := input_framebuffer; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1367e4e21117c88).

- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L39352)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvARB(framebuffer := input_framebuffer; start := input_start; count := input_count; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6c4874ab1cc9e49).

- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L39360)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvNV(framebuffer := input_framebuffer; start := input_start; count := input_count; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53390c638d86075).

- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L39866)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSamplePositionsfvAMD(framebuffer := input_framebuffer; numsamples := input_numsamples; pixelindex := input_pixelindex; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5772)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f757266491fe0bc5).

<a id="family-framebuffers-managed"></a>
### Настройка и изменение framebuffer

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `desc` | Framebuffer и описание его подключений/состояния. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L53238)

  изменить размер внутренних изображений (без операций, если изменение размера не требуется), вернуть true, когда изображения необходимо создать заново

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_resize(fb := input_fb; desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L540) · [sokol_framebuffer.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_52e8da7ad0fd667e).

- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L50947)

  настройка сокол-фреймбуфера

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_setup(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L531) · [sokol_framebuffer.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_11c4cd32053f073a).

- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L54575)

  выключение sokol-framebuffer

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_shutdown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_framebuffer.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L533) · [sokol_framebuffer.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_277e5712b3f60aaa).

- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L53250)

  обновить содержимое framebuffer и/или цветовой палитры (должен вызываться вне любого прохода sokol-gfx)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_update(fb := input_fb; desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L542) · [sokol_framebuffer.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_54a5499b232860c8).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
