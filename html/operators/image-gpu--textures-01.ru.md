# Текстуры, изображения и sampler — 1

Текстуры, изображения и sampler — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L77923) — Привязать текстуры хранения к вычислительному конвейеру только для чтения.
- [`image\gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L77926) — Привязать текстуры хранения к фрагментному шейдеру.
- [`image\gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L77932) — Привязать текстуры хранения к вершинному шейдеру.
- [`image\gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L77934) — Вычислить размер текстуры в байтах по формату и размерам.
- [`image\gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L77948) — Создать сэмплер для привязки текстур в графическом конвейере.
- [`image\gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77950) — Создать текстуру для графики или вычислений.
- [`image\gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L77955) — Создать текстуру для контекста отрисовки.
- [`image\gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L77956) — Создать текстуру из существующей поверхности.
- [`image\gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L77957) — Создать текстуру для контекста отрисовки с указанными свойствами.
- [`image\gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L77962) — Уничтожить указанную текстуру.
- [`image\gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L77979) — Получить размер блока текселей для указанного формата текстуры.
- [`image\gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L77980) — Проверить поддержку формата текстуры для указанного типа и назначения.
- [`image\gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L77981) — Проверить поддержку числа отсчётов для указанного формата текстуры.
- [`image\gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77982) — Создать уровни mipmap для текстуры.
- [`image\gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L77991) — Получить формат текстуры GPU, соответствующий формату пикселей SDL.
- [`image\gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L77994) — Получить формат пикселей SDL, соответствующий формату текстуры GPU.
- [`image\gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L78025) — Получить размеры текстуры как числа с плавающей точкой.
- [`image\gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L78043) — Освободить сэмплер после завершения использующих его операций.
- [`image\gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L78045) — Освободить текстуру после завершения использующих её операций.
- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78365)
- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L78482)
- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L78693)
- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L78702)
- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L78753)
- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L78759)
- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L78760)
- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L78867)
- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L78869)
- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L78871)
- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L79074)
- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L79077)
- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L79078)
- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L79085)
- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L79086)
- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L79087)
- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L79088)
- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L79089)
- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L79257)
- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79258)
- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L79259)
- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L79316)
- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L79317)
- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L79332)
- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L79333)
- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L79429)
- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L79430)
- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L79431)
- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L79432)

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

- [`image\gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77933) — Перенести область исходной текстуры в область целевой текстуры.
- [`image\gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L77940) — Скопировать данные из одной текстуры в другую.
- [`image\gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77966) — Запланировать на GPU копирование данных из текстуры в буфер передачи.
- [`image\gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L77984) — Получить режим масштабирования текстур по умолчанию.
- [`image\gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L78009) — Получить режим адресации текстур, используемый SDL_RenderGeometry().
- [`image\gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L78017) — Получить дополнительный множитель альфа-канала при копировании текстуры.
- [`image\gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L78018) — Получить дополнительный множитель альфа-канала при копировании текстуры.
- [`image\gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L78019) — Получить режим смешивания при копировании текстуры.
- [`image\gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L78020) — Получить дополнительный цветовой множитель при копировании текстуры.
- [`image\gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L78021) — Получить дополнительный цветовой множитель при копировании текстуры.
- [`image\gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L78022) — Получить палитру текстуры.
- [`image\gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L78023) — Получить свойства текстуры.
- [`image\gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L78024) — Получить режим масштабирования текстуры.
- [`image\gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L78110) — Загрузить данные из передаточного буфера в текстуру.
- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L78349)
- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78350)
- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L78351)
- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L78484)
- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L78485)
- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L78486)
- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L78487)
- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78587)
- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78588)
- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78589)
- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78590)
- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78591)
- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78592)
- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L78593)
- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L78594)
- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L78595)
- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L78596)
- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L78597)
- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L78598)
- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L78599)
- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78600)
- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L78601)
- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78602)
- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L78603)
- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78604)
- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L78605)
- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L78606)
- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78607)
- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78608)
- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78609)
- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78610)
- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78611)
- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78612)
- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78613)
- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78614)
- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78615)
- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L78642)
- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L78643)
- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L78644)
- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L78645)
- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78646)
- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78647)
- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78648)
- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78649)
- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78650)
- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L78654)
- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78655)
- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L78656)
- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78657)
- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78658)
- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78659)
- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78660)
- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78661)
- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78662)
- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78663)
- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L78664)
- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78665)
- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78666)
- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78667)
- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78668)
- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78669)
- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78670)
- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78671)
- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78672)
- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78673)
- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L78870)
- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L78942)
- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L78943)
- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L78944)
- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79139)
- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L79140)
- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L79141)
- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L79142)
- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79143)
- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L79144)
- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79157)
- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79205)
- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L79206)
- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L79207)
- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L79208)
- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79255)
- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L79256)
- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79260)
- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79261)
- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79262)
- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79263)
- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79264)
- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79265)
- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79266)
- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79415)
- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L79423)
- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L79424)
- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L79425)
- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L79426)
- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L79427)
- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79428)
- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L79433)
- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79434)
- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79435)
- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L79436)
- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L79437)
- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79438)
- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L79439)
- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L79440)
- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79441)
- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L79442)
- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79443)
- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79444)
- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79445)
- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L79446)
- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79447)
- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L79448)
- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L79449)
- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L79450)
- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79451)
- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79452)
- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79453)
- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79454)
- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79455)
- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L79456)
- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79457)
- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L79458)
- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79459)
- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79460)
- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79461)
- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79462)
- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79463)
- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79464)
- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L79465)
- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L79466)
- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L79467)
- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L79544)
- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L79545)
- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L79568)
- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L79569)
- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L79598)
- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L79599)
- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L79600)
- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L79601)
- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L79640)
- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L79641)
- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79657)
- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79658)
- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L79696)
- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79740)
- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79741)
- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79742)
- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79743)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `params`, `value` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Пары «текстура — sampler», проход, первый слот и количество привязок/объектов. |

- [`image\gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L77921) — Привязать пары текстура–сэмплер к вычислительному шейдеру.
- [`image\gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L77924) — Привязать пары текстура–сэмплер к фрагментному шейдеру.
- [`image\gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L77930) — Привязать пары текстура–сэмплер к вершинному шейдеру.
- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L78362)
- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L78363)
- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78369)
- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L79396)
- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79397)
- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L79398)
- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L79399)
- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79400)
- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L79401)
- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79402)
- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79403)
- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L79679)

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `count`, `n` | Количество последовательных привязок либо объектов для проверки. |
| `handle`, `residences` | Bindless-идентификатор и выходные признаки доступности текстур в памяти GPU. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L78288)
- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L78289)
- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L78301)
- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L78302)
- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78354)
- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L78366)
- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78367)
- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L78368)
- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L78370)
- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L78488)
- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L78489)
- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79687)
- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79688)
- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79746)
- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79747)
- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79748)
- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79749)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `s`, `t`, `v`, `coords` | Компоненты текстурной координаты либо массив компонентов. Векторные варианты читают из массива число компонентов, указанное в имени метода. |
| `target`, `texture` | Текстурный слот или объект, для которого задаются/читаются координаты. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L79862)
- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L79863)
- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L79864)
- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L79865)
- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L79866)
- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L79867)
- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L79868)
- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L79869)
- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L79870)
- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L79871)
- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L79872)
- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L79873)
- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L79874)
- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L79875)
- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L79876)
- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L79877)
- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L79878)
- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L79879)
- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L79880)
- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L79881)
- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L79882)
- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L79883)
- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L79884)
- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L79885)
- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L79886)
- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L79887)
- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L79888)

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

- [`image\gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L78066) — Скопировать часть текстуры в текущую цель отрисовки с субпиксельной точностью.
- [`image\gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L78067) — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- [`image\gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L78068) — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- [`image\gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L78069) — Скопировать часть текстуры в текущую цель отрисовки с аффинным преобразованием и субпиксельной точностью.
- [`image\gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L78070) — Скопировать часть текстуры в текущую цель отрисовки с поворотом, отражением и субпиксельной точностью.
- [`image\gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L78071) — Повторить часть текстуры плиткой в текущей цели рендеринга с субпиксельной точностью.
- [`image\gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L78092) — Задать режим адресации текстуры для `SDL_RenderGeometry()`.
- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L78859)

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |
| `pixels`, `pitch`, `stride` | Пиксельная память и шаг строки в байтах. Lock возвращает адрес/шаг, Update читает переданный буфер. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | Плоскости YUV и шаг каждой плоскости в байтах; UVplane хранит чередующиеся компоненты. |
| `access`, `layout` | Режим доступа к нативному ресурсу и требуемое размещение изображения. |

- [`image\gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L78027) — Заблокировать область текстуры только для записи пикселей.
- [`image\gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L78028) — Заблокировать область текстуры для записи пикселей и представить её как поверхность SDL.
- [`image\gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L78104) — Разблокировать текстуру, при необходимости загрузив изменения в видеопамять.
- [`image\gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L78106) — Обновить пиксели прямоугольной области плоскостной текстуры NV12 или NV21.
- [`image\gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L78107) — Обновить пиксели заданной прямоугольной области текстуры.
- [`image\gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L78108) — Обновить пиксели прямоугольной области плоскостной текстуры YV12 или IYUV.
- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L79775)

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

- [`image\gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L78073) — Задать режим масштабирования новых текстур по умолчанию для данного рендерера.
- [`image\gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L78082) — Задать произвольную строковую метку текстуры.
- [`image\gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L78095) — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- [`image\gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L78096) — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- [`image\gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L78097) — Задать режим смешивания текстуры для `SDL_RenderTexture()`.
- [`image\gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L78098) — Задать дополнительный цветовой множитель для копирования при рендеринге.
- [`image\gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L78099) — Задать дополнительный цветовой множитель для копирования при рендеринге.
- [`image\gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L78100) — Задать палитру текстуры.
- [`image\gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L78101) — Задать режим масштабирования текстуры.
- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L78786)
- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L78946)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `buffer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79861)

<a id="family-textures-state"></a>
### Состояние текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `mode` | Текстура для проверки/управления mipmap и выбранный режим подготовки. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78299)
- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L79685)
- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L79686)

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src1`, `src2`, `output` | Два предшествующих кадра в хронологическом порядке и текстура для вычисленного кадра. Все три текстуры имеют одинаковые размер и формат; используется базовый mip-уровень. |
| `scaleFactor` | Время прогноза относительно src2 в долях интервала между src1 и src2: 1.0 — ещё один такой интервал, 0.5 — половина интервала. Значение должно отличаться от нуля. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L78948)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
