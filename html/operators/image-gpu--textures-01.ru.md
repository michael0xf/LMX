# Текстуры, изображения и sampler — 1

Текстуры, изображения и sampler — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L7660) — Привязать текстуры хранения к вычислительному конвейеру только для чтения.
- [`image\gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L7717) — Привязать текстуры хранения к фрагментному шейдеру.
- [`image\gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L7722) — Привязать текстуры хранения к вершинному шейдеру.
- [`image\gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L25598) — Вычислить размер текстуры в байтах по формату и размерам.
- [`image\gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L27309) — Создать сэмплер для привязки текстур в графическом конвейере.
- [`image\gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L27319) — Создать текстуру для графики или вычислений.
- [`image\gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L7768) — Создать текстуру для контекста отрисовки.
- [`image\gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L28025) — Создать текстуру из существующей поверхности.
- [`image\gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L7552) — Создать текстуру для контекста отрисовки с указанными свойствами.
- [`image\gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L28210) — Уничтожить указанную текстуру.
- [`image\gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L25575) — Получить размер блока текселей для указанного формата текстуры.
- [`image\gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L7824) — Проверить поддержку формата текстуры для указанного типа и назначения.
- [`image\gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L7879) — Проверить поддержку числа отсчётов для указанного формата текстуры.
- [`image\gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L26972) — Создать уровни mipmap для текстуры.
- [`image\gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L25580) — Получить формат текстуры GPU, соответствующий формату пикселей SDL.
- [`image\gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L25585) — Получить формат пикселей SDL, соответствующий формату текстуры GPU.
- [`image\gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L28334) — Получить размеры текстуры как числа с плавающей точкой.
- [`image\gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L27362) — Освободить сэмплер после завершения использующих его операций.
- [`image\gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L27384) — Освободить текстуру после завершения использующих её операций.
- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L32362)
- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L4124)
- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L5070)
- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L11786)
- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L4623)
- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L5134)
- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L5139)
- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L7055)
- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14953)
- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14965)
- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L4628)
- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L5144)
- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L5149)
- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L31569)
- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L31574)
- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32208)
- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L32044)
- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32118)
- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L23818)
- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23823)
- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L23828)
- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L21746)
- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L21751)
- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L16110)
- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L16115)
- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L20087)
- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L20092)
- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L20097)
- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L20102)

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

- [`image\gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L26939) — Перенести область исходной текстуры в область целевой текстуры.
- [`image\gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L8255) — Скопировать данные из одной текстуры в другую.
- [`image\gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L27194) — Запланировать на GPU копирование данных из текстуры в буфер передачи.
- [`image\gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L28003) — Получить режим масштабирования текстур по умолчанию.
- [`image\gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L28076) — Получить режим адресации текстур, используемый SDL_RenderGeometry().
- [`image\gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L28241) — Получить дополнительный множитель альфа-канала при копировании текстуры.
- [`image\gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L28246) — Получить дополнительный множитель альфа-канала при копировании текстуры.
- [`image\gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L28257) — Получить режим смешивания при копировании текстуры.
- [`image\gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L28281) — Получить дополнительный цветовой множитель при копировании текстуры.
- [`image\gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L28286) — Получить дополнительный цветовой множитель при копировании текстуры.
- [`image\gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L28220) — Получить палитру текстуры.
- [`image\gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L28225) — Получить свойства текстуры.
- [`image\gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L28322) — Получить режим масштабирования текстуры.
- [`image\gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L8007) — Загрузить данные из передаточного буфера в текстуру.
- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L18979)
- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L18962)
- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L11292)
- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L13658)
- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L13663)
- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L9976)
- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L9981)
- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19237)
- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19202)
- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19165)
- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18246)
- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18004)
- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17827)
- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L12802)
- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L12807)
- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L12755)
- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L12760)
- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L12706)
- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L12711)
- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L12716)
- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L10231)
- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L10236)
- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L10075)
- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L10080)
- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9853)
- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L9858)
- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L9863)
- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19220)
- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19184)
- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19146)
- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L10252)
- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18229)
- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L10098)
- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17985)
- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9883)
- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17806)
- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L18140)
- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L18145)
- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L18174)
- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L18150)
- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19089)
- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19126)
- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L17665)
- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17702)
- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17741)
- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L12659)
- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L12664)
- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L12682)
- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L12687)
- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L9580)
- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L9585)
- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L9618)
- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L9623)
- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9676)
- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L9681)
- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L9686)
- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19072)
- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19108)
- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17525)
- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L9600)
- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L17649)
- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L9640)
- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17684)
- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9704)
- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17722)
- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L13948)
- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L19334)
- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L9926)
- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L7466)
- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L18696)
- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L11745)
- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L11733)
- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L10707)
- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L18683)
- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L9747)
- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16439)
- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L12400)
- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L12405)
- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L21465)
- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L21470)
- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23856)
- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L23861)
- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L19523)
- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L19367)
- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L19372)
- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23866)
- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23871)
- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23876)
- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23881)
- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16444)
- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L16009)
- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L16014)
- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L21545)
- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L21550)
- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L21555)
- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21078)
- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L13644)
- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L13230)
- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L13235)
- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L13240)
- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L21560)
- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L21565)
- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L21570)
- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L21575)
- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L21580)
- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L21585)
- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21590)
- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21595)
- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21600)
- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L21605)
- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L32049)
- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L32054)
- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L32059)
- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L13629)
- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L19508)
- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L13253)
- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L19348)
- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L13258)
- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L19353)
- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L21780)
- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23770)
- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L21785)
- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23775)
- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21790)
- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23780)
- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21795)
- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23785)
- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L32097)
- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L32102)
- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L32107)
- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L9905)
- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L10694)
- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L10681)
- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L13614)
- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L13599)
- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L19672)
- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L21610)
- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L17467)
- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L21615)
- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L9024)
- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L9657)
- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25608)
- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25613)
- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L24207)
- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25628)
- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25633)
- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L6973)
- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6978)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `params`, `value` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Пары «текстура — sampler», проход, первый слот и количество привязок/объектов. |

- [`image\gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L7673) — Привязать пары текстура–сэмплер к вычислительному шейдеру.
- [`image\gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L7735) — Привязать пары текстура–сэмплер к фрагментному шейдеру.
- [`image\gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L7740) — Привязать пары текстура–сэмплер к вершинному шейдеру.
- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L32373)
- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L11280)
- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L32395)
- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L20951)
- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L20956)
- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L20961)
- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L20966)
- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L20971)
- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L20976)
- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L20981)
- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20986)
- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L31373)

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `count`, `n` | Количество последовательных привязок либо объектов для проверки. |
| `handle`, `residences` | Bindless-идентификатор и выходные признаки доступности текстур в памяти GPU. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L32019)
- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L32024)
- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L5417)
- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L5422)
- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32245)
- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L32004)
- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32009)
- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L32384)
- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L11297)
- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L32034)
- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L32039)
- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25618)
- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25623)
- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25638)
- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25643)
- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25648)
- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25653)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `s`, `t`, `v`, `coords` | Компоненты текстурной координаты либо массив компонентов. Векторные варианты читают из массива число компонентов, указанное в имени метода. |
| `target`, `texture` | Текстурный слот или объект, для которого задаются/читаются координаты. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L13985)
- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L16641)
- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L8403)
- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L8408)
- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L16455)
- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L16460)
- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L13959)
- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L13964)
- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L16465)
- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L16470)
- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L24446)
- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L16475)
- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L8997)
- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L9002)
- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L16480)
- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L16485)
- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L13969)
- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L13974)
- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L16490)
- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L16495)
- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L13990)
- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L16646)
- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L14866)
- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L16651)
- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L8482)
- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L8487)
- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L16500)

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

- [`image\gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L28049) — Скопировать часть текстуры в текущую цель отрисовки с субпиксельной точностью.
- [`image\gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L8139) — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- [`image\gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L8087) — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- [`image\gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L28064) — Скопировать часть текстуры в текущую цель отрисовки с аффинным преобразованием и субпиксельной точностью.
- [`image\gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L8272) — Скопировать часть текстуры в текущую цель отрисовки с поворотом, отражением и субпиксельной точностью.
- [`image\gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L8216) — Повторить часть текстуры плиткой в текущей цели рендеринга с субпиксельной точностью.
- [`image\gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L7891) — Задать режим адресации текстуры для `SDL_RenderGeometry()`.
- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L19898)

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |
| `pixels`, `pitch`, `stride` | Пиксельная память и шаг строки в байтах. Lock возвращает адрес/шаг, Update читает переданный буфер. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | Плоскости YUV и шаг каждой плоскости в байтах; UVplane хранит чередующиеся компоненты. |
| `access`, `layout` | Режим доступа к нативному ресурсу и требуемое размещение изображения. |

- [`image\gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L28299) — Заблокировать область текстуры только для записи пикселей.
- [`image\gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L28311) — Заблокировать область текстуры для записи пикселей и представить её как поверхность SDL.
- [`image\gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L28230) — Разблокировать текстуру, при необходимости загрузив изменения в видеопамять.
- [`image\gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L8067) — Обновить пиксели прямоугольной области плоскостной текстуры NV12 или NV21.
- [`image\gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L8021) — Обновить пиксели заданной прямоугольной области текстуры.
- [`image\gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L8120) — Обновить пиксели прямоугольной области плоскостной текстуры YV12 или IYUV.
- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L13410)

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

- [`image\gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L7563) — Задать режим масштабирования новых текстур по умолчанию для данного рендерера.
- [`image\gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L27396) — Задать произвольную строковую метку текстуры.
- [`image\gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L7574) — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- [`image\gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L7184) — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- [`image\gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L7585) — Задать режим смешивания текстуры для `SDL_RenderTexture()`.
- [`image\gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L7850) — Задать дополнительный цветовой множитель для копирования при рендеринге.
- [`image\gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L7223) — Задать дополнительный цветовой множитель для копирования при рендеринге.
- [`image\gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L28268) — Задать палитру текстуры.
- [`image\gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L7596) — Задать режим масштабирования текстуры.
- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L11769)
- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L17452)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `buffer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32221)

<a id="family-textures-state"></a>
### Состояние текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `mode` | Текстура для проверки/управления mipmap и выбранный режим подготовки. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L30434)
- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L32064)
- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32069)

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src1`, `src2`, `output` | Два предшествующих кадра в хронологическом порядке и текстура для вычисленного кадра. Все три текстуры имеют одинаковые размер и формат; используется базовый mip-уровень. |
| `scaleFactor` | Время прогноза относительно src2 в долях интервала между src1 и src2: 1.0 — ещё один такой интервал, 0.5 — половина интервала. Значение должно отличаться от нуля. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L23107)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
