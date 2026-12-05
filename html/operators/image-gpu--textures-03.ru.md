# Текстуры, изображения и sampler — 3

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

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

- `image\gpu\glTextureStorage1D`
- `image\gpu\glTextureStorage1DEXT`
- `image\gpu\glTextureStorage2D`
- `image\gpu\glTextureStorage2DEXT`
- `image\gpu\glTextureStorage2DMultisample`
- `image\gpu\glTextureStorage2DMultisampleEXT`
- `image\gpu\glTextureStorage3D`
- `image\gpu\glTextureStorage3DEXT`
- `image\gpu\glTextureStorage3DMultisample`
- `image\gpu\glTextureStorage3DMultisampleEXT`
- `image\gpu\glTextureStorageMem1DEXT`
- `image\gpu\glTextureStorageMem2DEXT`
- `image\gpu\glTextureStorageMem2DMultisampleEXT`
- `image\gpu\glTextureStorageMem3DEXT`
- `image\gpu\glTextureStorageMem3DMultisampleEXT`
- `image\gpu\glTextureStorageSparseAMD`
- `image\gpu\sg_alloc_image`
- `image\gpu\sg_alloc_sampler`
- `image\gpu\sg_dealloc_image`
- `image\gpu\sg_dealloc_sampler`
- `image\gpu\sg_destroy_image`
- `image\gpu\sg_destroy_sampler`
- `image\gpu\sg_fail_image`
- `image\gpu\sg_fail_sampler`
- `image\gpu\sg_init_image`
- `image\gpu\sg_init_sampler`
- `image\gpu\sg_make_image`
- `image\gpu\sg_make_sampler`
- `image\gpu\sg_uninit_image`
- `image\gpu\sg_uninit_sampler`

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

- `image\gpu\glTextureSubImage1D`
- `image\gpu\glTextureSubImage1DEXT`
- `image\gpu\glTextureSubImage2D`
- `image\gpu\glTextureSubImage2DEXT`
- `image\gpu\glTextureSubImage3D`
- `image\gpu\glTextureSubImage3DEXT`
- `image\gpu\sg_copy_buffer_to_image`
- `image\gpu\sg_copy_image_to_image`
- `image\gpu\sg_seal_image`
- `image\gpu\sg_write_image_transient`
- `image\gpu\sg_write_image_unsealed`

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

- `image\gpu\glTextureParameterIivEXT`
- `image\gpu\glTextureParameterIuiv`
- `image\gpu\glTextureParameterIuivEXT`
- `image\gpu\glTextureParameterf`
- `image\gpu\glTextureParameterfEXT`
- `image\gpu\glTextureParameterfv`
- `image\gpu\glTextureParameterfvEXT`
- `image\gpu\glTextureParameteri`
- `image\gpu\glTextureParameteriEXT`
- `image\gpu\glTextureParameteriv`
- `image\gpu\glTextureParameterivEXT`

<a id="family-textures-binding"></a>
### Подключение текстур

- `image\gpu\sgl_disable_texture`
- `image\gpu\sgl_enable_texture`
- `image\gpu\sgl_texture`

<a id="family-textures-coordinates"></a>
### Текстурные координаты

- `image\gpu\glVertexArrayMultiTexCoordOffsetEXT`
- `image\gpu\glVertexArrayTexCoordOffsetEXT`

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

- `image\gpu\glUnmapTexture2DINTEL`

<a id="family-textures-view"></a>
### Представления и размещение памяти

- `image\gpu\glTextureRangeAPPLE`
- `image\gpu\glTextureView`
- `image\gpu\glTextureViewEXT`
- `image\gpu\glTextureViewOES`

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

- `image\gpu\sgl_matrix_mode_texture`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
