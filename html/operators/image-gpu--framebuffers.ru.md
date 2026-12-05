# Кадровые буферы и render targets

Кадровые буферы и render targets — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L77919) — Начать этап отрисовки в командном буфере.
- [`image\gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L77973) — Завершить указанный этап отрисовки.
- [`image\gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L78008) — Получить текущую цель отрисовки.
- [`image\gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L78091) — Сделать текстуру текущей целью рендеринга.
- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L78298)
- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L78347)
- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L78348)
- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L78360)
- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L78361)
- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L78692)
- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L78751)
- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L78752)
- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L78868)
- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L78940)
- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L79018)
- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79019)
- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L79072)
- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L79073)
- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79288)
- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79289)
- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79394)
- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79395)
- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L79677)
- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79678)
- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79978)
- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L80014)
- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L80015)
- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L80039)
- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L80040)
- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L80041)
- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L80042)
- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L80043)
- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L80044)
- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L80443)
- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L80444)
- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L80445)
- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L80446)
- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80447)
- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L80448)
- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L80449)
- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L80450)
- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L80451)
- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L80452)
- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L80781)
- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L80841)
- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L81618)
- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L81619)
- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L81652)
- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L81687)
- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L81796)

<a id="family-framebuffers-lifetime"></a>
### Создание и освобождение

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer либо массив идентификаторов и его длина; desc описывает подключаемые изображения. Создание заполняет идентификаторы, удаление читает их. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L78684)
- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L78731)
- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L78732)
- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L79057)
- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L79058)
- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L81613)
- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L81614)

<a id="family-framebuffers-attachments"></a>
### Подключение изображений и память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Точка подключения, текстура, mip-уровень и слой/грань изображения. |
| `baseViewIndex`, `numViews`, `samples` | Первый слой многовидового изображения, число видов и отсчётов multisampling. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Выбранное свойство подключения, выходные данные и масштаб разрешения по осям. |

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L79016)
- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L79024)
- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L79025)
- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L79026)
- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L79027)
- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L79028)
- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L79029)
- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L79030)
- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L79031)
- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L79032)
- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L79033)
- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L79034)
- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L79035)
- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L79036)
- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L79037)
- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L79038)
- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L79039)
- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L79040)
- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L79041)
- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L79042)
- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L79043)
- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L79044)
- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L79045)
- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79186)
- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79187)
- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L79192)
- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79277)
- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79278)
- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L80019)
- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L80020)
- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L80021)
- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L80022)
- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L80023)
- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L80024)
- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L80025)
- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L80026)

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

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L78428)
- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L78429)
- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L78430)
- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L78431)
- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L78432)
- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L78478)
- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L78479)
- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L78480)
- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L78481)
- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L78804)
- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L79636)
- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L79637)
- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79638)
- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L79639)
- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L79983)
- [`image\gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L78455)

<a id="family-framebuffers-query"></a>
### Комплектность и свойства

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer`, `target` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `pname`, `param`, `params`, `values` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Выходной массив framebuffer, его ёмкость и фактическое число объектов. |
| `numsamples`, `pixelindex`, `size` | Число отсчётов, номер пикселя и размер выходного массива положений отсчётов. |

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L78449)
- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L78450)
- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L78451)
- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L78452)
- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L78937)
- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L79188)
- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79189)
- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79190)
- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L79191)
- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L79279)
- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79280)
- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79281)
- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L79655)
- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79656)
- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80484)

<a id="family-framebuffers-destination"></a>
### Буферы чтения и записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `framebuffer` | Framebuffer или renderbuffer. target выбирает текущую привязку; именованные варианты получают объект непосредственно. |
| `buf`, `bufs`, `n`, `src`, `mode` | Выбранный буфер чтения либо массив буферов записи и его длина. |
| `index`, `indices`, `location` | Индексы целей и соответствующие выходные позиции shader. |

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79008)
- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L79009)
- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79017)
- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L80009)
- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L80010)
- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L80013)
- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L78818)
- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L78819)
- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L78820)
- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L78821)
- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L78822)
- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78823)
- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L78824)
- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L80419)
- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L80420)
- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L80421)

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

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L79012)
- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L79013)
- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L79014)
- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L79015)
- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L79020)
- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L79021)
- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L79022)
- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L79987)
- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L80011)
- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L80012)
- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L80016)
- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L80017)
- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L80018)

<a id="family-framebuffers-managed"></a>
### Настройка и изменение framebuffer

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fb`, `desc` | Framebuffer и описание его подключений/состояния. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L81620)
- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L81621)
- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81622)
- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L81623)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
