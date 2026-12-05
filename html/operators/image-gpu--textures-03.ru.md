# Текстуры, изображения и sampler — 3

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_sokol.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-textures"></a>
## Текстуры, изображения и sampler

Хранение изображений, выборка текстур и настройка sampler.

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9138)
- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9139)
- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9140)
- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9141)
- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9142)
- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9143)
- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9144)
- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9145)
- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9146)
- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9147)
- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9148)
- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9149)
- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9151)
- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9152)
- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9153)
- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9154)
- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9155)
- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9156)
- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9157)
- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9158)
- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9159)
- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9160)
- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9161)
- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9162)
- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9163)
- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9164)
- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9165)
- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9166)
- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9167)
- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9168)
- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9169)
- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9170)
- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9171)
- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9172)
- [`image\gpu\glTextureView`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9173)
- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9174)
- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9175)
- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9321)
- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9407)
- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9413)
- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2220)
- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2222)
- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2238)
- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2239)
- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2249)
- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2251)
- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2255)
- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2257)
- [`image\gpu\sg_fail_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2269)
- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2271)
- [`image\gpu\sg_init_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2280)
- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2282)
- [`image\gpu\sg_make_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2291)
- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2293)
- [`image\gpu\sg_seal_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2356)
- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2361)
- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2363)
- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2379)
- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2380)
- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2401)
- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2404)
- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2420)
- [`image\gpu\sgl_texture`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2441)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
