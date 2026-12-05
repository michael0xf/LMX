# Кадровые буферы и render targets

Кадровые буферы и render targets — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `fb`, `renderbuffer`, `renderbuffers`, `target`, `renderbuffertarget` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `renderer`, `command_buffer`, `render_pass`, `pass`, `desc` | Renderer/командный буфер и описание начинаемого графического прохода. |
| `color_target_infos`, `num_color_targets`, `depth_stencil_target_info` | Массив цветовых целей и его длина, отдельное описание цели depth/stencil. |
| `texture`, `image`, `attachment`, `texunit` | Изображение/текстура, точка подключения framebuffer и текстурный слот. |
| `width`, `height`, `internalformat`, `samples`, `colorSamples`, `coverageSamples`, `storageSamples` | Размеры и формат хранения; разные sample-параметры задают количество цветовых, coverage- или storage-отсчётов. |
| `n`, `maxRenderbuffers`, `numRenderbuffers`, `pname`, `params` | Количество объектов/ёмкость списка и выходное число либо выбранное свойство renderbuffer. |

- [`image\gpu\SDL_BeginGPURenderPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43663) — Начать этап отрисовки в командном буфере.
- [`image\gpu\SDL_EndGPURenderPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45726) — Завершить указанный этап отрисовки.
- [`image\gpu\SDL_GetRenderTarget`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49482) — Получить текущую цель отрисовки.
- [`image\gpu\SDL_SetRenderTarget`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55004) — Сделать текстуру текущей целью рендеринга.
- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61264)
- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61951)
- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61964)
- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62129)
- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62142)
- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67216)
- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68033)
- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68046)
- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69699)
- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70599)
- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71631)
- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71646)
- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72429)
- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72442)
- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75530)
- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75544)
- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77076)
- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77090)
- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81041)
- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81053)
- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85272)
- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85845)
- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85860)
- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86243)
- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86258)
- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86273)
- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86289)
- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86306)
- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86323)
- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92111)
- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92126)
- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92141)
- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92157)
- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92173)
- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92189)
- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92206)
- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92223)
- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92239)
- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92255)
- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96888)
- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97901)
- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5638)
- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5650)
- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6010)
- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6440)
- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7745)

<a id="family-framebuffers-lifetime"></a>
### Создание и освобождение

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer либо массив идентификаторов и его длина; desc описывает подключаемые изображения. Создание заполняет идентификаторы, удаление читает их. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67117)
- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67775)
- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67788)
- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72235)
- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72248)
- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5578)
- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5590)

<a id="family-framebuffers-attachments"></a>
### Подключение изображений и память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Точка подключения, текстура, mip-уровень и слой/грань изображения. |
| `baseViewIndex`, `numViews`, `samples` | Первый слой многовидового изображения, число видов и отсчётов multisampling. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Выбранное свойство подключения, выходные данные и масштаб разрешения по осям. |

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71605)
- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71724)
- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71739)
- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71755)
- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71771)
- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71787)
- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71805)
- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71821)
- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71838)
- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71855)
- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71872)
- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71889)
- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71906)
- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71921)
- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71936)
- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71952)
- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71968)
- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71984)
- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72000)
- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72018)
- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72034)
- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72052)
- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72069)
- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74064)
- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74079)
- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74153)
- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75365)
- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75380)
- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85920)
- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85935)
- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85951)
- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85967)
- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85984)
- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85999)
- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86015)
- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86031)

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

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63063)
- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63084)
- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63105)
- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63126)
- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63147)
- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63813)
- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63829)
- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63844)
- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63859)
- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68719)
- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80513)
- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80527)
- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80541)
- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80559)
- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85360)
- [`image\gpu\glClear`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63480)

<a id="family-framebuffers-query"></a>
### Комплектность и свойства

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `pname`, `param`, `params`, `values` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Выходной массив framebuffer, его ёмкость и фактическое число объектов. |
| `numsamples`, `pixelindex`, `size` | Число отсчётов, номер пикселя и размер выходного массива положений отсчётов. |

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63404)
- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63416)
- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63428)
- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63441)
- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70556)
- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74094)
- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74111)
- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74125)
- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74139)
- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75395)
- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75412)
- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75426)
- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80770)
- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80782)
- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92721)

<a id="family-framebuffers-destination"></a>
### Буферы чтения и записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `buf`, `bufs`, `n`, `src`, `mode` | Выбранный буфер чтения либо массив буферов записи и его длина. |
| `index`, `indices`, `location` | Индексы целей и соответствующие выходные позиции shader. |

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71493)
- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71506)
- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71618)
- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85777)
- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85790)
- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85832)
- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68924)
- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68936)
- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68949)
- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68962)
- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68975)
- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68988)
- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69002)
- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91768)
- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91780)
- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91793)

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

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71542)
- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71558)
- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71577)
- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71591)
- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71661)
- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71676)
- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71691)
- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85445)
- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85804)
- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85818)
- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85875)
- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85890)
- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85905)

<a id="family-framebuffers-managed"></a>
### Настройка и изменение framebuffer

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `desc` | Framebuffer и описание его подключений/состояния. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5663)
- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5676)
- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5688)
- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5699)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
