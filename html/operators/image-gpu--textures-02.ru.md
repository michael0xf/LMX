# Текстуры, изображения и sampler — 2

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85029)
- [`image\gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85044)
- [`image\gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85059)
- [`image\gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85074)
- [`image\gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85089)
- [`image\gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85104)
- [`image\gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87398)
- [`image\gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87544)
- [`image\gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87557)
- [`image\gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87570)
- [`image\gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87583)
- [`image\gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87596)
- [`image\gpu\glTexGend`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96349)
- [`image\gpu\glTexGendv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96363)
- [`image\gpu\glTexGenf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96377)
- [`image\gpu\glTexGenfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96391)
- [`image\gpu\glTexGeni`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96405)
- [`image\gpu\glTexGeniv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96419)
- [`image\gpu\glTexGenxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96433)
- [`image\gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96447)
- [`image\gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96517)
- [`image\gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96595)
- [`image\gpu\glTexStorage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96901)
- [`image\gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96916)
- [`image\gpu\glTexStorage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96931)
- [`image\gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96947)
- [`image\gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96963)
- [`image\gpu\glTexStorage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96980)
- [`image\gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96997)
- [`image\gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97014)
- [`image\gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97032)
- [`image\gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97050)
- [`image\gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97067)
- [`image\gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97085)
- [`image\gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97102)
- [`image\gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97120)
- [`image\gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97139)
- [`image\gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97158)
- [`image\gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97178)
- [`image\gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97535)
- [`image\gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97594)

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

- [`image\gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85119)
- [`image\gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85139)
- [`image\gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85160)
- [`image\gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85286)
- [`image\gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85305)
- [`image\gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85326)
- [`image\gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85417)
- [`image\gpu\glTexImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96461)
- [`image\gpu\glTexImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96480)
- [`image\gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96500)
- [`image\gpu\glTexImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96535)
- [`image\gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96556)
- [`image\gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96577)
- [`image\gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96614)
- [`image\gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96635)
- [`image\gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97196)
- [`image\gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97214)
- [`image\gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97232)
- [`image\gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97252)
- [`image\gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97272)
- [`image\gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97294)
- [`image\gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97316)
- [`image\gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97338)
- [`image\gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97494)
- [`image\gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97514)
- [`image\gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97554)
- [`image\gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97572)
- [`image\gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97614)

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

- [`image\gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85182)
- [`image\gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85197)
- [`image\gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85212)
- [`image\gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85227)
- [`image\gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85242)
- [`image\gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85257)
- [`image\gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92915)
- [`image\gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92929)
- [`image\gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92943)
- [`image\gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92957)
- [`image\gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92971)
- [`image\gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92985)
- [`image\gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92999)
- [`image\gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93013)
- [`image\gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93027)
- [`image\gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93041)
- [`image\gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95062)
- [`image\gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95075)
- [`image\gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96334)
- [`image\gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96720)
- [`image\gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96734)
- [`image\gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96748)
- [`image\gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96762)
- [`image\gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96776)
- [`image\gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96790)
- [`image\gpu\glTexParameterf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96804)
- [`image\gpu\glTexParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96818)
- [`image\gpu\glTexParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96832)
- [`image\gpu\glTexParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96846)
- [`image\gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96860)
- [`image\gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96874)
- [`image\gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97475)
- [`image\gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97713)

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

- [`image\gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83985)
- [`image\gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83998)
- [`image\gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84012)
- [`image\gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84026)
- [`image\gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84039)
- [`image\gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84052)
- [`image\gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84066)
- [`image\gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84079)
- [`image\gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84093)
- [`image\gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84107)
- [`image\gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84120)
- [`image\gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84133)
- [`image\gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84147)
- [`image\gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84161)
- [`image\gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84174)
- [`image\gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84187)
- [`image\gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84201)
- [`image\gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84214)
- [`image\gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84229)
- [`image\gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84242)
- [`image\gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84257)
- [`image\gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84272)
- [`image\gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84285)
- [`image\gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84298)
- [`image\gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84313)
- [`image\gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84328)
- [`image\gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84341)
- [`image\gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84354)
- [`image\gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84369)
- [`image\gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84382)
- [`image\gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84397)
- [`image\gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84412)
- [`image\gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84425)
- [`image\gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84438)
- [`image\gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84453)
- [`image\gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84468)
- [`image\gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84481)
- [`image\gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84494)
- [`image\gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84509)
- [`image\gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84522)
- [`image\gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84538)
- [`image\gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84551)
- [`image\gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84567)
- [`image\gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84583)
- [`image\gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84596)
- [`image\gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84609)
- [`image\gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84625)
- [`image\gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84641)
- [`image\gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84654)
- [`image\gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84667)
- [`image\gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84683)
- [`image\gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84696)
- [`image\gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84712)
- [`image\gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84728)
- [`image\gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84741)
- [`image\gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84754)
- [`image\gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84770)
- [`image\gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84786)
- [`image\gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84799)
- [`image\gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84812)
- [`image\gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84828)
- [`image\gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84841)
- [`image\gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84855)
- [`image\gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84869)
- [`image\gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84883)
- [`image\gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84897)
- [`image\gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84911)
- [`image\gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84925)
- [`image\gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84939)
- [`image\gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84953)
- [`image\gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86993)
- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92455)
- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92479)
- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92495)
- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92515)
- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92530)
- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92547)
- [`image\gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95088)
- [`image\gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95100)
- [`image\gpu\glTexCoord1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95112)
- [`image\gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95124)
- [`image\gpu\glTexCoord1f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95136)
- [`image\gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95148)
- [`image\gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95160)
- [`image\gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95172)
- [`image\gpu\glTexCoord1i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95184)
- [`image\gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95196)
- [`image\gpu\glTexCoord1s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95208)
- [`image\gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95220)
- [`image\gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95232)
- [`image\gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95244)
- [`image\gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95256)
- [`image\gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95269)
- [`image\gpu\glTexCoord2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95281)
- [`image\gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95294)
- [`image\gpu\glTexCoord2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95306)
- [`image\gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95319)
- [`image\gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95338)
- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95352)
- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95375)
- [`image\gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95390)
- [`image\gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95410)
- [`image\gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95424)
- [`image\gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95443)
- [`image\gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95457)
- [`image\gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95473)
- [`image\gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95486)
- [`image\gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95498)
- [`image\gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95511)
- [`image\gpu\glTexCoord2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95523)
- [`image\gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95536)
- [`image\gpu\glTexCoord2s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95548)
- [`image\gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95561)
- [`image\gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95573)
- [`image\gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95586)
- [`image\gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95598)
- [`image\gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95612)
- [`image\gpu\glTexCoord3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95624)
- [`image\gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95638)
- [`image\gpu\glTexCoord3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95650)
- [`image\gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95664)
- [`image\gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95676)
- [`image\gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95690)
- [`image\gpu\glTexCoord3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95702)
- [`image\gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95716)
- [`image\gpu\glTexCoord3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95728)
- [`image\gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95742)
- [`image\gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95754)
- [`image\gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95768)
- [`image\gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95780)
- [`image\gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95795)
- [`image\gpu\glTexCoord4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95807)
- [`image\gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95822)
- [`image\gpu\glTexCoord4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95834)
- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95849)
- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95875)
- [`image\gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95890)
- [`image\gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95909)
- [`image\gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95922)
- [`image\gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95934)
- [`image\gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95949)
- [`image\gpu\glTexCoord4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95961)
- [`image\gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95976)
- [`image\gpu\glTexCoord4s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95988)
- [`image\gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96003)
- [`image\gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96015)
- [`image\gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96030)
- [`image\gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96042)
- [`image\gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96056)
- [`image\gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96069)
- [`image\gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96082)
- [`image\gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96095)
- [`image\gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96108)
- [`image\gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96121)
- [`image\gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96134)
- [`image\gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96147)
- [`image\gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96160)
- [`image\gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96175)
- [`image\gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96191)
- [`image\gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96207)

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

- [`image\gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84969)
- [`image\gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84984)
- [`image\gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L84999)
- [`image\gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85014)
- [`image\gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88285)
- [`image\gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88299)
- [`image\gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88313)
- [`image\gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94180)
- [`image\gpu\glTexEnvf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96221)
- [`image\gpu\glTexEnvfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96235)
- [`image\gpu\glTexEnvi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96249)
- [`image\gpu\glTexEnviv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96263)
- [`image\gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96277)
- [`image\gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96291)
- [`image\gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97460)
- [`image\gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97633)
- [`image\gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97645)
- [`image\gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97658)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `buffer`, `memory`, `offset`, `size` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Область sparse-текстуры и признак выделения либо освобождения её страниц. |

- [`image\gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94944)
- [`image\gpu\glTexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94958)
- [`image\gpu\glTexBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94972)
- [`image\gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94986)
- [`image\gpu\glTexBufferOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95000)
- [`image\gpu\glTexBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95014)
- [`image\gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95030)
- [`image\gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L95046)
- [`image\gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96657)
- [`image\gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96677)
- [`image\gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96697)
- [`image\gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97362)
- [`image\gpu\glTextureBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97398)
- [`image\gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97412)
- [`image\gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97427)
- [`image\gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97443)
- [`image\gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97670)
- [`image\gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97690)

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ref`, `target` | Входные изображения одинакового размера: GL_R8 либо EGLImage с плоскостью яркости. Размеры кратны размеру блока поиска движения. |
| `output` | Текстура GL_RGBA16F с одним текселем на блок поиска. Каналы R/G получают смещение по X/Y в пикселях. |
| `mask` | Текстура GL_R8UI того же размера, что output. Ноль исключает соответствующий блок из оценки, ненулевой тексель включает его. |

- [`image\gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96305)
- [`image\gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L96319)

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `u`, `v` | Две текстурные координаты текущей вершины. Метод выбора матрицы текстуры аргументов не принимает. |

- [`image\gpu\sgl_t2f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8532)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
