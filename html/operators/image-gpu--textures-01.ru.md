# Текстуры, изображения и sampler — 1

Текстуры, изображения и sampler — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-textures"></a>
## Текстуры, изображения и sampler

Текстура задаёт размеры и формат изображения, sampler — правила чтения, фильтрации и обработки границ. После выделения хранилища загрузите пиксели, настройте нужные уровни детализации и подключите ресурс к использующей его стадии.

Данные строки текстуры из двух RGBA8-пикселей. Размеры и формат передаются вместе с этими байтами при загрузке изображения.

```lmx
TextureRow:
    size_t: width 2
    size_t: height 1
    [2][4]u8: pixel [[255 0 0 255] [0 0 255 255]]
```

<a id="family-textures-lifetime"></a>
### Создание, размеры и хранилище

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `texture`, `textures`, `texunit`, `unit`, `sampler`, `samplers`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `width`, `height`, `depth_or_layer_count`, `sample_count` | Размеры текстуры, слои и mip-уровни. level/lod выбирает уровень; samples задаёт число отсчётов multisampling, fixedSampleLocations — фиксированность их расположения. В SDL depth_or_layer_count означает глубину 3D или число слоёв массива. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `createinfo`, `props`, `attrib_list`, `usage`, `access` | Описание текстуры/sampler, назначение хранения и разрешённый доступ. |
| `offset`, `vkImage`, `image`, `surface` | Объект внешней памяти со смещением в байтах либо существующее нативное изображение/поверхность. |
| `command_buffer`, `compute_pass`, `render_pass`, `storage_textures`, `num_bindings`, `first_slot`, `count`, `n` | Проход и массив storage-текстур с первым слотом и количеством; n также задаёт количество создаваемых объектов. |
| `coord`, `texCoordSet`, `params`, `pname`, `value`, `values` | Генерация координат или выбранное свойство текстуры: набор/компоненты, коэффициенты и значение. |
| `s0`, `t0`, `s1`, `t1`, `x0`, `y0`, `x1`, `y1`, `z`, `w`, `h` | Границы текстурной и экранной областей либо объект, подготовленный для управления изображением. |

- [`image\gpu\SDL_BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43748) — Привязать текстуры хранения к вычислительному конвейеру только для чтения.
- [`image\gpu\SDL_BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43793) — Привязать текстуры хранения к фрагментному шейдеру.
- [`image\gpu\SDL_BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43880) — Привязать текстуры хранения к вершинному шейдеру.
- [`image\gpu\SDL_CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44035) — Вычислить размер текстуры в байтах по формату и размерам.
- [`image\gpu\SDL_CreateGPUSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44715) — Создать сэмплер для привязки текстур в графическом конвейере.
- [`image\gpu\SDL_CreateGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44741) — Создать текстуру для графики или вычислений.
- [`image\gpu\SDL_CreateTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44983) — Создать текстуру для контекста отрисовки.
- [`image\gpu\SDL_CreateTextureFromSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44999) — Создать текстуру из существующей поверхности.
- [`image\gpu\SDL_CreateTextureWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45012) — Создать текстуру для контекста отрисовки с указанными свойствами.
- [`image\gpu\SDL_DestroyTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45415) — Уничтожить указанную текстуру.
- [`image\gpu\SDL_GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46145) — Получить размер блока текселей для указанного формата текстуры.
- [`image\gpu\SDL_GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46157) — Проверить поддержку формата текстуры для указанного типа и назначения.
- [`image\gpu\SDL_GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46172) — Проверить поддержку числа отсчётов для указанного формата текстуры.
- [`image\gpu\SDL_GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46275) — Создать уровни mipmap для текстуры.
- [`image\gpu\SDL_GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47384) — Получить формат текстуры GPU, соответствующий формату пикселей SDL.
- [`image\gpu\SDL_GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48958) — Получить формат пикселей SDL, соответствующий формату текстуры GPU.
- [`image\gpu\SDL_GetTextureSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50124) — Получить размеры текстуры как числа с плавающей точкой.
- [`image\gpu\SDL_ReleaseGPUSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52998) — Освободить сэмплер после завершения использующих его операций.
- [`image\gpu\SDL_ReleaseGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53024) — Освободить текстуру после завершения использующих её операций.
- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62194)
- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63874)
- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67229)
- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67347)
- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68059)
- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68134)
- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68147)
- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69677)
- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69712)
- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69739)
- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72455)
- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72496)
- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72509)
- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72599)
- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72611)
- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72623)
- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72636)
- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72648)
- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75069)
- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75084)
- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75099)
- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75942)
- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75956)
- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76184)
- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76197)
- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77573)
- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77587)
- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77601)
- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77615)

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `texture`, `textures`, `texunit`, `unit`, `first`, `sampler`, `img`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `x`, `y`, `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `srxY`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth`, `w`, `h` | Начало и размеры области в пикселях или текселях. src/dst относятся к исходному и целевому изображению; для 3D задаётся также глубина. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pixels`, `data`, `texels`, `image` | Пиксельная память: вход для Upload/Image/SubImage, выход для Get/Read. При подключённом pixel-buffer объекте адрес может задавать смещение в этом буфере. |
| `bufSize`, `imageSize`, `border` | Ёмкость readback-буфера в байтах, размер сжатого изображения, четвёртая размерность/смещение и border соответствующей операции. |
| `level`, `dstLevel`, `srcLevel`, `sourceBaseLevel`, `sourceLevelCount`, `lod`, `layer`, `layered`, `face` | Mip-уровень, слой или грань кубической текстуры; sourceBaseLevel/sourceLevelCount задают диапазон уровней. |
| `copy_pass`, `command_buffer`, `source`, `destination`, `sourceTexture`, `destinationTexture`, `srcName`, `dstName`, `srcTarget`, `dstTarget`, `sourceGpu`, `destinationGpuMask` | Проход копирования и исходное/целевое изображение либо описания областей; для нескольких GPU отдельно выбираются источник и маска назначения. |
| `cycle` | Разрешение SDL сменить занятое хранилище назначения при записи. |
| `filter`, `scaleMode`, `scale_mode` | Число и расположение отсчётов multisampling либо фильтр масштабирования при копировании. |
| `pname`, `param`, `params`, `info`, `index`, `count`, `numTextures`, `maxTextures`, `handle` | Селектор и значение свойства, индекс записи, количество объектов и ёмкость массива; handle — bindless-идентификатор. |
| `r`, `g`, `b`, `alpha`, `blendMode`, `u_mode`, `v_mode`, `weights`, `points`, `d`, `bits`, `access` | Цветовая модуляция, смешивание и адресация текстуры либо параметры фильтра/доступа выбранного метода. |

- [`image\gpu\SDL_BlitGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43895) — Перенести область исходной текстуры в область целевой текстуры.
- [`image\gpu\SDL_CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44474) — Скопировать данные из одной текстуры в другую.
- [`image\gpu\SDL_DownloadFromGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45541) — Запланировать на GPU копирование данных из текстуры в буфер передачи.
- [`image\gpu\SDL_GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47039) — Получить режим масштабирования текстур по умолчанию.
- [`image\gpu\SDL_GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49494) — Получить режим адресации текстур, используемый SDL_RenderGeometry().
- [`image\gpu\SDL_GetTextureAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50018) — Получить дополнительный множитель альфа-канала при копировании текстуры.
- [`image\gpu\SDL_GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50031) — Получить дополнительный множитель альфа-канала при копировании текстуры.
- [`image\gpu\SDL_GetTextureBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50044) — Получить режим смешивания при копировании текстуры.
- [`image\gpu\SDL_GetTextureColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50057) — Получить дополнительный цветовой множитель при копировании текстуры.
- [`image\gpu\SDL_GetTextureColorModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50072) — Получить дополнительный цветовой множитель при копировании текстуры.
- [`image\gpu\SDL_GetTexturePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50087) — Получить палитру текстуры.
- [`image\gpu\SDL_GetTextureProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50099) — Получить свойства текстуры.
- [`image\gpu\SDL_GetTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50111) — Получить режим масштабирования текстуры.
- [`image\gpu\SDL_UploadToGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56636) — Загрузить данные из передаточного буфера в текстуру.
- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61977)
- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61995)
- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62013)
- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63900)
- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63916)
- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63932)
- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63954)
- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65378)
- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65397)
- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65417)
- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65438)
- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65457)
- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65478)
- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65501)
- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65519)
- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65537)
- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65556)
- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65575)
- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65595)
- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65615)
- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65635)
- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65653)
- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65671)
- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65691)
- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65711)
- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65733)
- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65755)
- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65777)
- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65796)
- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65816)
- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65837)
- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65855)
- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65874)
- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65894)
- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65915)
- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65937)
- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66358)
- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66384)
- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66410)
- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66436)
- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66462)
- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66481)
- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66501)
- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66519)
- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66539)
- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66605)
- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66623)
- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66641)
- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66660)
- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66679)
- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66696)
- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66713)
- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66732)
- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66751)
- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66771)
- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66791)
- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66811)
- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66830)
- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66850)
- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66865)
- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66882)
- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66900)
- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66919)
- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66939)
- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66959)
- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69726)
- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70627)
- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70643)
- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70665)
- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73389)
- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73404)
- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73418)
- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73432)
- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73447)
- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73462)
- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73671)
- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74323)
- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74339)
- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74355)
- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74369)
- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75039)
- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75054)
- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75114)
- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75131)
- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75147)
- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75163)
- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75178)
- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75193)
- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75208)
- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77381)
- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77491)
- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77504)
- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77517)
- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77531)
- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77545)
- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77559)
- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77629)
- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77645)
- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77660)
- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77675)
- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77690)
- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77704)
- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77718)
- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77732)
- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77746)
- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77760)
- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77774)
- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77788)
- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77802)
- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77816)
- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77830)
- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77842)
- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77854)
- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77866)
- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77883)
- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77900)
- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77915)
- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77931)
- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77946)
- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77962)
- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77976)
- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77991)
- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78005)
- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78020)
- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78034)
- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78049)
- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78063)
- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78078)
- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78091)
- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78104)
- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78117)
- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79219)
- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79234)
- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79587)
- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79604)
- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80011)
- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80025)
- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80039)
- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80053)
- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80577)
- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80590)
- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80794)
- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80806)
- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81271)
- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81859)
- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81871)
- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81883)
- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81896)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `params`, `value` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Пары «текстура — sampler», проход, первый слот и количество привязок/объектов. |

- [`image\gpu\SDL_BindGPUComputeSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43718) — Привязать пары текстура–сэмплер к вычислительному шейдеру.
- [`image\gpu\SDL_BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43763) — Привязать пары текстура–сэмплер к фрагментному шейдеру.
- [`image\gpu\SDL_BindGPUVertexSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43850) — Привязать пары текстура–сэмплер к вершинному шейдеру.
- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62155)
- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62168)
- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62247)
- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77104)
- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77118)
- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77132)
- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77146)
- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77160)
- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77174)
- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77188)
- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77202)
- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81065)

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `count`, `n` | Количество последовательных привязок либо объектов для проверки. |
| `handle`, `residences` | Bindless-идентификатор и выходные признаки доступности текстур в памяти GPU. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61116)
- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61128)
- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61301)
- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61315)
- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62053)
- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62208)
- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62221)
- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62234)
- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62260)
- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63976)
- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63988)
- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81161)
- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81173)
- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81934)
- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81946)
- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81958)
- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81970)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `s`, `t`, `v`, `coords` | Компоненты текстурной координаты либо массив компонентов. Векторные варианты читают из массива число компонентов, указанное в имени метода. |
| `target`, `texture` | Текстурный слот или объект, для которого задаются/читаются координаты. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83631)
- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83644)
- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83657)
- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83670)
- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83683)
- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83696)
- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83709)
- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83722)
- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83735)
- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83748)
- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83761)
- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83774)
- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83787)
- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83800)
- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83813)
- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83826)
- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83839)
- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83852)
- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83865)
- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83878)
- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83891)
- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83904)
- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83917)
- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83931)
- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83944)
- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83958)
- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83972)

<a id="family-textures-drawing"></a>
### Рисование текстуры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `angle`, `center` | Поворот SDL_RenderTextureRotated в градусах по часовой стрелке и его центр; пустой center выбирает центр целевого прямоугольника. |
| `renderer`, `texture`, `sampler` | Renderer, исходная текстура и sampler фильтрации. |
| `srcrect`, `dstrect`, `x0`, `y0`, `x1`, `y1`, `z` | Исходный прямоугольник в текстуре и целевой прямоугольник/глубина. |
| `s0`, `t0`, `s1`, `t1` | Границы используемой области текстурных координат. |
| `flip`, `origin`, `right`, `down` | Поворот с центром, отражение либо три точки для аффинного размещения текстуры. |
| `top_height`, `bottom_height`, `left_width`, `right_width`, `scale`, `tileScale`, `u_mode`, `v_mode` | Ширины краёв девятичастного изображения, масштаб и режим повторения по осям. |

- [`image\gpu\SDL_RenderTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53453) — Скопировать часть текстуры в текущую цель отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderTexture9Grid`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53468) — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- [`image\gpu\SDL_RenderTexture9GridTiled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53488) — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- [`image\gpu\SDL_RenderTextureAffine`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53509) — Скопировать часть текстуры в текущую цель отрисовки с аффинным преобразованием и субпиксельной точностью.
- [`image\gpu\SDL_RenderTextureRotated`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53526) — Скопировать часть текстуры в текущую цель отрисовки с поворотом, отражением и субпиксельной точностью.
- [`image\gpu\SDL_RenderTextureTiled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53544) — Повторить часть текстуры плиткой в текущей цели рендеринга с субпиксельной точностью.
- [`image\gpu\SDL_SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55017) — Задать режим адресации текстуры для `SDL_RenderGeometry()`.
- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69559)

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |
| `pixels`, `pitch`, `stride` | Пиксельная память и шаг строки в байтах. Lock возвращает адрес/шаг, Update читает переданный буфер. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | Плоскости YUV и шаг каждой плоскости в байтах; UVplane хранит чередующиеся компоненты. |
| `access`, `layout` | Режим доступа к нативному ресурсу и требуемое размещение изображения. |

- [`image\gpu\SDL_LockTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51715) — Заблокировать область текстуры только для записи пикселей.
- [`image\gpu\SDL_LockTextureToSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51730) — Заблокировать область текстуры для записи пикселей и представить её как поверхность SDL.
- [`image\gpu\SDL_UnlockTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56492) — Разблокировать текстуру, при необходимости загрузив изменения в видеопамять.
- [`image\gpu\SDL_UpdateNVTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56544) — Обновить пиксели прямоугольной области плоскостной текстуры NV12 или NV21.
- [`image\gpu\SDL_UpdateTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56561) — Обновить пиксели заданной прямоугольной области текстуры.
- [`image\gpu\SDL_UpdateYUVTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56602) — Обновить пиксели прямоугольной области плоскостной текстуры YV12 или IYUV.
- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82373)

<a id="family-textures-settings"></a>
### Параметры цвета, чтения и окружения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `r`, `g`, `b`, `alpha` | Коэффициенты цветовой модуляции текстуры. |
| `blendMode`, `scaleMode`, `scale_mode` | Режим смешивания/масштабирования или выбираемая грань/режим текстурного окружения. |
| `n`, `palette`, `points`, `text` | Число текстур и их приоритеты, таблица цветов/контрольных точек либо отладочное имя текстуры. |

- [`image\gpu\SDL_SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54237) — Задать режим масштабирования новых текстур по умолчанию для данного рендерера.
- [`image\gpu\SDL_SetGPUTextureName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54440) — Задать произвольную строковую метку текстуры.
- [`image\gpu\SDL_SetTextureAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55219) — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- [`image\gpu\SDL_SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55232) — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- [`image\gpu\SDL_SetTextureBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55245) — Задать режим смешивания текстуры для `SDL_RenderTexture()`.
- [`image\gpu\SDL_SetTextureColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55258) — Задать дополнительный цветовой множитель для копирования при рендеринге.
- [`image\gpu\SDL_SetTextureColorModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55273) — Задать дополнительный цветовой множитель для копирования при рендеринге.
- [`image\gpu\SDL_SetTexturePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55288) — Задать палитру текстуры.
- [`image\gpu\SDL_SetTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55301) — Задать режим масштабирования текстуры.
- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68490)
- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70691)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `buffer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83616)

<a id="family-textures-state"></a>
### Состояние текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `mode` | Текстура для проверки/управления mipmap и выбранный режим подготовки. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61275)
- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81137)
- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81149)

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src1`, `src2`, `output` | Два предшествующих кадра в хронологическом порядке и текстура для вычисленного кадра. Все три текстуры имеют одинаковые размер и формат; используется базовый mip-уровень. |
| `scaleFactor` | Время прогноза относительно src2 в долях интервала между src1 и src2: 1.0 — ещё один такой интервал, 0.5 — половина интервала. Значение должно отличаться от нуля. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70719)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
