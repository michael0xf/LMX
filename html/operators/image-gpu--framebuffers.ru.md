# Кадровые буферы и render targets

Кадровые буферы и render targets — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-framebuffers"></a>
## Кадровые буферы и render targets

Framebuffer определяет, куда попадают цвет, глубина и stencil. Подключите изображения или renderbuffer, проверьте комплектность и начните проход рисования. После завершения результат можно показать, скопировать или использовать как текстуру.

Например, первый проход рисует сцену в текстуру, а второй использует её как входное изображение. Цель первого прохода и вход второго должны ссылаться на согласованный ресурс.

<a id="family-framebuffers-pass"></a>
### Начало прохода и выбор цели

- `image\gpu\SDL_BeginGPURenderPass` — Начать этап отрисовки в командном буфере.
- `image\gpu\SDL_EndGPURenderPass` — Завершить указанный этап отрисовки.
- `image\gpu\SDL_GetRenderTarget` — Получить текущую цель отрисовки.
- `image\gpu\SDL_SetRenderTarget` — Сделать текстуру текущей целью рендеринга.
- `image\gpu\glApplyFramebufferAttachmentCMAAINTEL`
- `image\gpu\glBindFramebuffer`
- `image\gpu\glBindFramebufferEXT`
- `image\gpu\glBindRenderbuffer`
- `image\gpu\glBindRenderbufferEXT`
- `image\gpu\glCreateRenderbuffers`
- `image\gpu\glDeleteRenderbuffers`
- `image\gpu\glDeleteRenderbuffersEXT`
- `image\gpu\glEGLImageTargetRenderbufferStorageOES`
- `image\gpu\glExtGetRenderbuffersQCOM`
- `image\gpu\glFramebufferRenderbuffer`
- `image\gpu\glFramebufferRenderbufferEXT`
- `image\gpu\glGenRenderbuffers`
- `image\gpu\glGenRenderbuffersEXT`
- `image\gpu\glGetNamedRenderbufferParameteriv`
- `image\gpu\glGetNamedRenderbufferParameterivEXT`
- `image\gpu\glGetRenderbufferParameteriv`
- `image\gpu\glGetRenderbufferParameterivEXT`
- `image\gpu\glIsRenderbuffer`
- `image\gpu\glIsRenderbufferEXT`
- `image\gpu\glMultiTexRenderbufferEXT`
- `image\gpu\glNamedFramebufferRenderbuffer`
- `image\gpu\glNamedFramebufferRenderbufferEXT`
- `image\gpu\glNamedRenderbufferStorage`
- `image\gpu\glNamedRenderbufferStorageEXT`
- `image\gpu\glNamedRenderbufferStorageMultisample`
- `image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`
- `image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`
- `image\gpu\glNamedRenderbufferStorageMultisampleEXT`
- `image\gpu\glRenderbufferStorage`
- `image\gpu\glRenderbufferStorageEXT`
- `image\gpu\glRenderbufferStorageMultisample`
- `image\gpu\glRenderbufferStorageMultisampleANGLE`
- `image\gpu\glRenderbufferStorageMultisampleAPPLE`
- `image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`
- `image\gpu\glRenderbufferStorageMultisampleCoverageNV`
- `image\gpu\glRenderbufferStorageMultisampleEXT`
- `image\gpu\glRenderbufferStorageMultisampleIMG`
- `image\gpu\glRenderbufferStorageMultisampleNV`
- `image\gpu\glTexRenderbufferNV`
- `image\gpu\glTextureRenderbufferEXT`
- `image\gpu\sfb_render`
- `image\gpu\sfb_render_ex`
- `image\gpu\sg_begin_pass`
- `image\gpu\sg_end_pass`
- `image\gpu\sg_wgpu_render_pass_encoder`

<a id="family-framebuffers-lifetime"></a>
### Создание и освобождение

- `image\gpu\glCreateFramebuffers`
- `image\gpu\glDeleteFramebuffers`
- `image\gpu\glDeleteFramebuffersEXT`
- `image\gpu\glGenFramebuffers`
- `image\gpu\glGenFramebuffersEXT`
- `image\gpu\sfb_destroy_framebuffer`
- `image\gpu\sfb_make_framebuffer`

<a id="family-framebuffers-attachments"></a>
### Подключение изображений и память

- `image\gpu\glFramebufferPixelLocalStorageSizeEXT`
- `image\gpu\glFramebufferTexture`
- `image\gpu\glFramebufferTexture1D`
- `image\gpu\glFramebufferTexture1DEXT`
- `image\gpu\glFramebufferTexture2D`
- `image\gpu\glFramebufferTexture2DDownsampleIMG`
- `image\gpu\glFramebufferTexture2DEXT`
- `image\gpu\glFramebufferTexture2DMultisampleEXT`
- `image\gpu\glFramebufferTexture2DMultisampleIMG`
- `image\gpu\glFramebufferTexture3D`
- `image\gpu\glFramebufferTexture3DEXT`
- `image\gpu\glFramebufferTexture3DOES`
- `image\gpu\glFramebufferTextureARB`
- `image\gpu\glFramebufferTextureEXT`
- `image\gpu\glFramebufferTextureFaceARB`
- `image\gpu\glFramebufferTextureFaceEXT`
- `image\gpu\glFramebufferTextureLayer`
- `image\gpu\glFramebufferTextureLayerARB`
- `image\gpu\glFramebufferTextureLayerDownsampleIMG`
- `image\gpu\glFramebufferTextureLayerEXT`
- `image\gpu\glFramebufferTextureMultisampleMultiviewOVR`
- `image\gpu\glFramebufferTextureMultiviewOVR`
- `image\gpu\glFramebufferTextureOES`
- `image\gpu\glGetFramebufferAttachmentParameteriv`
- `image\gpu\glGetFramebufferAttachmentParameterivEXT`
- `image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`
- `image\gpu\glGetNamedFramebufferAttachmentParameteriv`
- `image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`
- `image\gpu\glNamedFramebufferTexture`
- `image\gpu\glNamedFramebufferTexture1DEXT`
- `image\gpu\glNamedFramebufferTexture2DEXT`
- `image\gpu\glNamedFramebufferTexture3DEXT`
- `image\gpu\glNamedFramebufferTextureEXT`
- `image\gpu\glNamedFramebufferTextureFaceEXT`
- `image\gpu\glNamedFramebufferTextureLayer`
- `image\gpu\glNamedFramebufferTextureLayerEXT`

<a id="family-framebuffers-copy"></a>
### Копирование и очистка

- `image\gpu\glBlitFramebuffer`
- `image\gpu\glBlitFramebufferANGLE`
- `image\gpu\glBlitFramebufferEXT`
- `image\gpu\glBlitFramebufferNV`
- `image\gpu\glBlitNamedFramebuffer`
- `image\gpu\glClearNamedFramebufferfi`
- `image\gpu\glClearNamedFramebufferfv`
- `image\gpu\glClearNamedFramebufferiv`
- `image\gpu\glClearNamedFramebufferuiv`
- `image\gpu\glDiscardFramebufferEXT`
- `image\gpu\glInvalidateFramebuffer`
- `image\gpu\glInvalidateNamedFramebufferData`
- `image\gpu\glInvalidateNamedFramebufferSubData`
- `image\gpu\glInvalidateSubFramebuffer`
- `image\gpu\glMulticastBlitFramebufferNV`
- `image\gpu\glClear`

<a id="family-framebuffers-query"></a>
### Комплектность и свойства

- `image\gpu\glCheckFramebufferStatus`
- `image\gpu\glCheckFramebufferStatusEXT`
- `image\gpu\glCheckNamedFramebufferStatus`
- `image\gpu\glCheckNamedFramebufferStatusEXT`
- `image\gpu\glExtGetFramebuffersQCOM`
- `image\gpu\glGetFramebufferParameterfvAMD`
- `image\gpu\glGetFramebufferParameteriv`
- `image\gpu\glGetFramebufferParameterivEXT`
- `image\gpu\glGetFramebufferParameterivMESA`
- `image\gpu\glGetNamedFramebufferParameterfvAMD`
- `image\gpu\glGetNamedFramebufferParameteriv`
- `image\gpu\glGetNamedFramebufferParameterivEXT`
- `image\gpu\glIsFramebuffer`
- `image\gpu\glIsFramebufferEXT`
- `image\gpu\glResolveMultisampleFramebufferAPPLE`

<a id="family-framebuffers-destination"></a>
### Буферы чтения и записи

- `image\gpu\glFramebufferDrawBufferEXT`
- `image\gpu\glFramebufferDrawBuffersEXT`
- `image\gpu\glFramebufferReadBufferEXT`
- `image\gpu\glNamedFramebufferDrawBuffer`
- `image\gpu\glNamedFramebufferDrawBuffers`
- `image\gpu\glNamedFramebufferReadBuffer`
- `image\gpu\glDrawBuffer`
- `image\gpu\glDrawBuffers`
- `image\gpu\glDrawBuffersARB`
- `image\gpu\glDrawBuffersATI`
- `image\gpu\glDrawBuffersEXT`
- `image\gpu\glDrawBuffersIndexedEXT`
- `image\gpu\glDrawBuffersNV`
- `image\gpu\glReadBuffer`
- `image\gpu\glReadBufferIndexedEXT`
- `image\gpu\glReadBufferNV`

<a id="family-framebuffers-parameters"></a>
### Параметры framebuffer и положение отсчётов

- `image\gpu\glFramebufferFoveationConfigQCOM`
- `image\gpu\glFramebufferFoveationParametersQCOM`
- `image\gpu\glFramebufferParameteri`
- `image\gpu\glFramebufferParameteriMESA`
- `image\gpu\glFramebufferSampleLocationsfvARB`
- `image\gpu\glFramebufferSampleLocationsfvNV`
- `image\gpu\glFramebufferSamplePositionsfvAMD`
- `image\gpu\glMulticastFramebufferSampleLocationsfvNV`
- `image\gpu\glNamedFramebufferParameteri`
- `image\gpu\glNamedFramebufferParameteriEXT`
- `image\gpu\glNamedFramebufferSampleLocationsfvARB`
- `image\gpu\glNamedFramebufferSampleLocationsfvNV`
- `image\gpu\glNamedFramebufferSamplePositionsfvAMD`

<a id="family-framebuffers-managed"></a>
### Настройка и изменение framebuffer

- `image\gpu\sfb_resize`
- `image\gpu\sfb_setup`
- `image\gpu\sfb_shutdown`
- `image\gpu\sfb_update`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
