# Текстуры, изображения и sampler — 1

Текстуры, изображения и sampler — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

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

- `image\gpu\SDL_BindGPUComputeStorageTextures` — Привязать текстуры хранения к вычислительному конвейеру только для чтения.
- `image\gpu\SDL_BindGPUFragmentStorageTextures` — Привязать текстуры хранения к фрагментному шейдеру.
- `image\gpu\SDL_BindGPUVertexStorageTextures` — Привязать текстуры хранения к вершинному шейдеру.
- `image\gpu\SDL_CalculateGPUTextureFormatSize` — Вычислить размер текстуры в байтах по формату и размерам.
- `image\gpu\SDL_CreateGPUSampler` — Создать сэмплер для привязки текстур в графическом конвейере.
- `image\gpu\SDL_CreateGPUTexture` — Создать текстуру для графики или вычислений.
- `image\gpu\SDL_CreateTexture` — Создать текстуру для контекста отрисовки.
- `image\gpu\SDL_CreateTextureFromSurface` — Создать текстуру из существующей поверхности.
- `image\gpu\SDL_CreateTextureWithProperties` — Создать текстуру для контекста отрисовки с указанными свойствами.
- `image\gpu\SDL_DestroyTexture` — Уничтожить указанную текстуру.
- `image\gpu\SDL_GPUTextureFormatTexelBlockSize` — Получить размер блока текселей для указанного формата текстуры.
- `image\gpu\SDL_GPUTextureSupportsFormat` — Проверить поддержку формата текстуры для указанного типа и назначения.
- `image\gpu\SDL_GPUTextureSupportsSampleCount` — Проверить поддержку числа отсчётов для указанного формата текстуры.
- `image\gpu\SDL_GenerateMipmapsForGPUTexture` — Создать уровни mipmap для текстуры.
- `image\gpu\SDL_GetGPUTextureFormatFromPixelFormat` — Получить формат текстуры GPU, соответствующий формату пикселей SDL.
- `image\gpu\SDL_GetPixelFormatFromGPUTextureFormat` — Получить формат пикселей SDL, соответствующий формату текстуры GPU.
- `image\gpu\SDL_GetTextureSize` — Получить размеры текстуры как числа с плавающей точкой.
- `image\gpu\SDL_ReleaseGPUSampler` — Освободить сэмплер после завершения использующих его операций.
- `image\gpu\SDL_ReleaseGPUTexture` — Освободить текстуру после завершения использующих её операций.
- `image\gpu\glBindTexGenParameterEXT`
- `image\gpu\glClearPixelLocalStorageuiEXT`
- `image\gpu\glCreateSamplers`
- `image\gpu\glCreateTextures`
- `image\gpu\glDeleteSamplers`
- `image\gpu\glDeleteTextures`
- `image\gpu\glDeleteTexturesEXT`
- `image\gpu\glDrawVkImageNV`
- `image\gpu\glEGLImageTargetTexStorageEXT`
- `image\gpu\glEGLImageTargetTextureStorageEXT`
- `image\gpu\glGenSamplers`
- `image\gpu\glGenTextures`
- `image\gpu\glGenTexturesEXT`
- `image\gpu\glGenerateMipmap`
- `image\gpu\glGenerateMipmapEXT`
- `image\gpu\glGenerateMultiTexMipmapEXT`
- `image\gpu\glGenerateTextureMipmap`
- `image\gpu\glGenerateTextureMipmapEXT`
- `image\gpu\glGetMultiTexGendvEXT`
- `image\gpu\glGetMultiTexGenfvEXT`
- `image\gpu\glGetMultiTexGenivEXT`
- `image\gpu\glGetPathTexGenfvNV`
- `image\gpu\glGetPathTexGenivNV`
- `image\gpu\glGetPixelTexGenParameterfvSGIS`
- `image\gpu\glGetPixelTexGenParameterivSGIS`
- `image\gpu\glGetTexGendv`
- `image\gpu\glGetTexGenfv`
- `image\gpu\glGetTexGeniv`
- `image\gpu\glGetTexGenxvOES`

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

- `image\gpu\SDL_BlitGPUTexture` — Перенести область исходной текстуры в область целевой текстуры.
- `image\gpu\SDL_CopyGPUTextureToTexture` — Скопировать данные из одной текстуры в другую.
- `image\gpu\SDL_DownloadFromGPUTexture` — Запланировать на GPU копирование данных из текстуры в буфер передачи.
- `image\gpu\SDL_GetDefaultTextureScaleMode` — Получить режим масштабирования текстур по умолчанию.
- `image\gpu\SDL_GetRenderTextureAddressMode` — Получить режим адресации текстур, используемый SDL_RenderGeometry().
- `image\gpu\SDL_GetTextureAlphaMod` — Получить дополнительный множитель альфа-канала при копировании текстуры.
- `image\gpu\SDL_GetTextureAlphaModFloat` — Получить дополнительный множитель альфа-канала при копировании текстуры.
- `image\gpu\SDL_GetTextureBlendMode` — Получить режим смешивания при копировании текстуры.
- `image\gpu\SDL_GetTextureColorMod` — Получить дополнительный цветовой множитель при копировании текстуры.
- `image\gpu\SDL_GetTextureColorModFloat` — Получить дополнительный цветовой множитель при копировании текстуры.
- `image\gpu\SDL_GetTexturePalette` — Получить палитру текстуры.
- `image\gpu\SDL_GetTextureProperties` — Получить свойства текстуры.
- `image\gpu\SDL_GetTextureScaleMode` — Получить режим масштабирования текстуры.
- `image\gpu\SDL_UploadToGPUTexture` — Загрузить данные из передаточного буфера в текстуру.
- `image\gpu\glBindImageTexture`
- `image\gpu\glBindImageTextureEXT`
- `image\gpu\glBindImageTextures`
- `image\gpu\glClearTexImage`
- `image\gpu\glClearTexImageEXT`
- `image\gpu\glClearTexSubImage`
- `image\gpu\glClearTexSubImageEXT`
- `image\gpu\glCompressedMultiTexImage1DEXT`
- `image\gpu\glCompressedMultiTexImage2DEXT`
- `image\gpu\glCompressedMultiTexImage3DEXT`
- `image\gpu\glCompressedMultiTexSubImage1DEXT`
- `image\gpu\glCompressedMultiTexSubImage2DEXT`
- `image\gpu\glCompressedMultiTexSubImage3DEXT`
- `image\gpu\glCompressedTexImage1D`
- `image\gpu\glCompressedTexImage1DARB`
- `image\gpu\glCompressedTexImage2D`
- `image\gpu\glCompressedTexImage2DARB`
- `image\gpu\glCompressedTexImage3D`
- `image\gpu\glCompressedTexImage3DARB`
- `image\gpu\glCompressedTexImage3DOES`
- `image\gpu\glCompressedTexSubImage1D`
- `image\gpu\glCompressedTexSubImage1DARB`
- `image\gpu\glCompressedTexSubImage2D`
- `image\gpu\glCompressedTexSubImage2DARB`
- `image\gpu\glCompressedTexSubImage3D`
- `image\gpu\glCompressedTexSubImage3DARB`
- `image\gpu\glCompressedTexSubImage3DOES`
- `image\gpu\glCompressedTextureImage1DEXT`
- `image\gpu\glCompressedTextureImage2DEXT`
- `image\gpu\glCompressedTextureImage3DEXT`
- `image\gpu\glCompressedTextureSubImage1D`
- `image\gpu\glCompressedTextureSubImage1DEXT`
- `image\gpu\glCompressedTextureSubImage2D`
- `image\gpu\glCompressedTextureSubImage2DEXT`
- `image\gpu\glCompressedTextureSubImage3D`
- `image\gpu\glCompressedTextureSubImage3DEXT`
- `image\gpu\glCopyImageSubData`
- `image\gpu\glCopyImageSubDataEXT`
- `image\gpu\glCopyImageSubDataNV`
- `image\gpu\glCopyImageSubDataOES`
- `image\gpu\glCopyMultiTexImage1DEXT`
- `image\gpu\glCopyMultiTexImage2DEXT`
- `image\gpu\glCopyMultiTexSubImage1DEXT`
- `image\gpu\glCopyMultiTexSubImage2DEXT`
- `image\gpu\glCopyMultiTexSubImage3DEXT`
- `image\gpu\glCopyTexImage1D`
- `image\gpu\glCopyTexImage1DEXT`
- `image\gpu\glCopyTexImage2D`
- `image\gpu\glCopyTexImage2DEXT`
- `image\gpu\glCopyTexSubImage1D`
- `image\gpu\glCopyTexSubImage1DEXT`
- `image\gpu\glCopyTexSubImage2D`
- `image\gpu\glCopyTexSubImage2DEXT`
- `image\gpu\glCopyTexSubImage3D`
- `image\gpu\glCopyTexSubImage3DEXT`
- `image\gpu\glCopyTexSubImage3DOES`
- `image\gpu\glCopyTextureImage1DEXT`
- `image\gpu\glCopyTextureImage2DEXT`
- `image\gpu\glCopyTextureLevelsAPPLE`
- `image\gpu\glCopyTextureSubImage1D`
- `image\gpu\glCopyTextureSubImage1DEXT`
- `image\gpu\glCopyTextureSubImage2D`
- `image\gpu\glCopyTextureSubImage2DEXT`
- `image\gpu\glCopyTextureSubImage3D`
- `image\gpu\glCopyTextureSubImage3DEXT`
- `image\gpu\glEGLImageTargetTexture2DOES`
- `image\gpu\glExtGetTexLevelParameterivQCOM`
- `image\gpu\glExtGetTexSubImageQCOM`
- `image\gpu\glExtGetTexturesQCOM`
- `image\gpu\glGetCompressedMultiTexImageEXT`
- `image\gpu\glGetCompressedTexImage`
- `image\gpu\glGetCompressedTexImageARB`
- `image\gpu\glGetCompressedTextureImage`
- `image\gpu\glGetCompressedTextureImageEXT`
- `image\gpu\glGetCompressedTextureSubImage`
- `image\gpu\glGetDetailTexFuncSGIS`
- `image\gpu\glGetImageHandleARB`
- `image\gpu\glGetImageHandleNV`
- `image\gpu\glGetImageTransformParameterfvHP`
- `image\gpu\glGetImageTransformParameterivHP`
- `image\gpu\glGetMultiTexEnvfvEXT`
- `image\gpu\glGetMultiTexEnvivEXT`
- `image\gpu\glGetMultiTexImageEXT`
- `image\gpu\glGetMultiTexLevelParameterfvEXT`
- `image\gpu\glGetMultiTexLevelParameterivEXT`
- `image\gpu\glGetMultiTexParameterIivEXT`
- `image\gpu\glGetMultiTexParameterIuivEXT`
- `image\gpu\glGetMultiTexParameterfvEXT`
- `image\gpu\glGetMultiTexParameterivEXT`
- `image\gpu\glGetSharpenTexFuncSGIS`
- `image\gpu\glGetTexBumpParameterfvATI`
- `image\gpu\glGetTexBumpParameterivATI`
- `image\gpu\glGetTexEnvfv`
- `image\gpu\glGetTexEnviv`
- `image\gpu\glGetTexEnvxvOES`
- `image\gpu\glGetTexFilterFuncSGIS`
- `image\gpu\glGetTexImage`
- `image\gpu\glGetTexLevelParameterfv`
- `image\gpu\glGetTexLevelParameteriv`
- `image\gpu\glGetTexLevelParameterxvOES`
- `image\gpu\glGetTexParameterIiv`
- `image\gpu\glGetTexParameterIivEXT`
- `image\gpu\glGetTexParameterIivOES`
- `image\gpu\glGetTexParameterIuiv`
- `image\gpu\glGetTexParameterIuivEXT`
- `image\gpu\glGetTexParameterIuivOES`
- `image\gpu\glGetTexParameterPointervAPPLE`
- `image\gpu\glGetTexParameterfv`
- `image\gpu\glGetTexParameteriv`
- `image\gpu\glGetTexParameterxvOES`
- `image\gpu\glGetTextureHandleARB`
- `image\gpu\glGetTextureHandleIMG`
- `image\gpu\glGetTextureHandleNV`
- `image\gpu\glGetTextureImage`
- `image\gpu\glGetTextureImageEXT`
- `image\gpu\glGetTextureLevelParameterfv`
- `image\gpu\glGetTextureLevelParameterfvEXT`
- `image\gpu\glGetTextureLevelParameteriv`
- `image\gpu\glGetTextureLevelParameterivEXT`
- `image\gpu\glGetTextureParameterIiv`
- `image\gpu\glGetTextureParameterIivEXT`
- `image\gpu\glGetTextureParameterIuiv`
- `image\gpu\glGetTextureParameterIuivEXT`
- `image\gpu\glGetTextureParameterfv`
- `image\gpu\glGetTextureParameterfvEXT`
- `image\gpu\glGetTextureParameteriv`
- `image\gpu\glGetTextureParameterivEXT`
- `image\gpu\glGetTextureSamplerHandleARB`
- `image\gpu\glGetTextureSamplerHandleIMG`
- `image\gpu\glGetTextureSamplerHandleNV`
- `image\gpu\glGetTextureSubImage`
- `image\gpu\glGetnCompressedTexImage`
- `image\gpu\glGetnCompressedTexImageARB`
- `image\gpu\glGetnTexImage`
- `image\gpu\glGetnTexImageARB`
- `image\gpu\glImageTransformParameterfHP`
- `image\gpu\glImageTransformParameterfvHP`
- `image\gpu\glImageTransformParameteriHP`
- `image\gpu\glImageTransformParameterivHP`
- `image\gpu\glInvalidateTexImage`
- `image\gpu\glInvalidateTexSubImage`
- `image\gpu\glIsImageHandleResidentARB`
- `image\gpu\glIsImageHandleResidentNV`
- `image\gpu\glLGPUCopyImageSubDataNVX`
- `image\gpu\glMakeImageHandleNonResidentARB`
- `image\gpu\glMakeImageHandleNonResidentNV`
- `image\gpu\glMakeImageHandleResidentARB`
- `image\gpu\glMakeImageHandleResidentNV`

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

- `image\gpu\SDL_BindGPUComputeSamplers` — Привязать пары текстура–сэмплер к вычислительному шейдеру.
- `image\gpu\SDL_BindGPUFragmentSamplers` — Привязать пары текстура–сэмплер к фрагментному шейдеру.
- `image\gpu\SDL_BindGPUVertexSamplers` — Привязать пары текстура–сэмплер к вершинному шейдеру.
- `image\gpu\glBindSampler`
- `image\gpu\glBindSamplers`
- `image\gpu\glBindTextureUnitParameterEXT`
- `image\gpu\glGetSamplerParameterIiv`
- `image\gpu\glGetSamplerParameterIivEXT`
- `image\gpu\glGetSamplerParameterIivOES`
- `image\gpu\glGetSamplerParameterIuiv`
- `image\gpu\glGetSamplerParameterIuivEXT`
- `image\gpu\glGetSamplerParameterIuivOES`
- `image\gpu\glGetSamplerParameterfv`
- `image\gpu\glGetSamplerParameteriv`
- `image\gpu\glIsSampler`

<a id="family-textures-binding"></a>
### Подключение текстур

- `image\gpu\glActiveTexture`
- `image\gpu\glActiveTextureARB`
- `image\gpu\glAreTexturesResident`
- `image\gpu\glAreTexturesResidentEXT`
- `image\gpu\glBindMultiTextureEXT`
- `image\gpu\glBindTexture`
- `image\gpu\glBindTextureEXT`
- `image\gpu\glBindTextureUnit`
- `image\gpu\glBindTextures`
- `image\gpu\glClientActiveTexture`
- `image\gpu\glClientActiveTextureARB`
- `image\gpu\glIsTextureHandleResidentARB`
- `image\gpu\glIsTextureHandleResidentNV`
- `image\gpu\glMakeTextureHandleNonResidentARB`
- `image\gpu\glMakeTextureHandleNonResidentNV`
- `image\gpu\glMakeTextureHandleResidentARB`
- `image\gpu\glMakeTextureHandleResidentNV`

<a id="family-textures-coordinates"></a>
### Текстурные координаты

- `image\gpu\glMultiTexCoord1bOES`
- `image\gpu\glMultiTexCoord1bvOES`
- `image\gpu\glMultiTexCoord1d`
- `image\gpu\glMultiTexCoord1dARB`
- `image\gpu\glMultiTexCoord1dv`
- `image\gpu\glMultiTexCoord1dvARB`
- `image\gpu\glMultiTexCoord1f`
- `image\gpu\glMultiTexCoord1fARB`
- `image\gpu\glMultiTexCoord1fv`
- `image\gpu\glMultiTexCoord1fvARB`
- `image\gpu\glMultiTexCoord1hNV`
- `image\gpu\glMultiTexCoord1hvNV`
- `image\gpu\glMultiTexCoord1i`
- `image\gpu\glMultiTexCoord1iARB`
- `image\gpu\glMultiTexCoord1iv`
- `image\gpu\glMultiTexCoord1ivARB`
- `image\gpu\glMultiTexCoord1s`
- `image\gpu\glMultiTexCoord1sARB`
- `image\gpu\glMultiTexCoord1sv`
- `image\gpu\glMultiTexCoord1svARB`
- `image\gpu\glMultiTexCoord1xOES`
- `image\gpu\glMultiTexCoord1xvOES`
- `image\gpu\glMultiTexCoord2bOES`
- `image\gpu\glMultiTexCoord2bvOES`
- `image\gpu\glMultiTexCoord2d`
- `image\gpu\glMultiTexCoord2dARB`
- `image\gpu\glMultiTexCoord2dv`

<a id="family-textures-drawing"></a>
### Рисование текстуры

- `image\gpu\SDL_RenderTexture` — Скопировать часть текстуры в текущую цель отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderTexture9Grid` — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- `image\gpu\SDL_RenderTexture9GridTiled` — Скопировать с масштабированием по сетке 3×3 в текущую цель рендеринга с субпиксельной точностью.
- `image\gpu\SDL_RenderTextureAffine` — Скопировать часть текстуры в текущую цель отрисовки с аффинным преобразованием и субпиксельной точностью.
- `image\gpu\SDL_RenderTextureRotated` — Скопировать часть текстуры в текущую цель отрисовки с поворотом, отражением и субпиксельной точностью.
- `image\gpu\SDL_RenderTextureTiled` — Повторить часть текстуры плиткой в текущей цели рендеринга с субпиксельной точностью.
- `image\gpu\SDL_SetRenderTextureAddressMode` — Задать режим адресации текстуры для `SDL_RenderGeometry()`.
- `image\gpu\glDrawTextureNV`

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

- `image\gpu\SDL_LockTexture` — Заблокировать область текстуры только для записи пикселей.
- `image\gpu\SDL_LockTextureToSurface` — Заблокировать область текстуры для записи пикселей и представить её как поверхность SDL.
- `image\gpu\SDL_UnlockTexture` — Разблокировать текстуру, при необходимости загрузив изменения в видеопамять.
- `image\gpu\SDL_UpdateNVTexture` — Обновить пиксели прямоугольной области плоскостной текстуры NV12 или NV21.
- `image\gpu\SDL_UpdateTexture` — Обновить пиксели заданной прямоугольной области текстуры.
- `image\gpu\SDL_UpdateYUVTexture` — Обновить пиксели прямоугольной области плоскостной текстуры YV12 или IYUV.
- `image\gpu\glMapTexture2DINTEL`

<a id="family-textures-settings"></a>
### Параметры цвета, чтения и окружения

- `image\gpu\SDL_SetDefaultTextureScaleMode` — Задать режим масштабирования новых текстур по умолчанию для данного рендерера.
- `image\gpu\SDL_SetGPUTextureName` — Задать произвольную строковую метку текстуры.
- `image\gpu\SDL_SetTextureAlphaMod` — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- `image\gpu\SDL_SetTextureAlphaModFloat` — Задать дополнительный множитель альфа-канала для операций копирования при рендеринге.
- `image\gpu\SDL_SetTextureBlendMode` — Задать режим смешивания текстуры для `SDL_RenderTexture()`.
- `image\gpu\SDL_SetTextureColorMod` — Задать дополнительный цветовой множитель для копирования при рендеринге.
- `image\gpu\SDL_SetTextureColorModFloat` — Задать дополнительный цветовой множитель для копирования при рендеринге.
- `image\gpu\SDL_SetTexturePalette` — Задать палитру текстуры.
- `image\gpu\SDL_SetTextureScaleMode` — Задать режим масштабирования текстуры.
- `image\gpu\glDetailTexFuncSGIS`
- `image\gpu\glExtTexObjectStateOverrideiQCOM`

<a id="family-textures-view"></a>
### Представления и размещение памяти

- `image\gpu\glMultiTexBufferEXT`

<a id="family-textures-state"></a>
### Состояние текстур

- `image\gpu\glApplyTextureEXT`
- `image\gpu\glIsTexture`
- `image\gpu\glIsTextureEXT`

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

- `image\gpu\glExtrapolateTex2DQCOM`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
