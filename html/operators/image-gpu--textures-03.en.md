# Textures, images and samplers — 3

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-textures"></a>
## Textures, images and samplers

A texture describes image dimensions and format; a sampler controls reading, filtering and boundary handling. Allocate storage, upload pixels, configure the required mip levels and bind the resource to its consuming stage.

<a id="family-textures-lifetime"></a>
### Creation, dimensions and storage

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
### Pixel transfer and reading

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
### Samplers, filtering and parameters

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
### Texture bindings

- `image\gpu\sgl_disable_texture`
- `image\gpu\sgl_enable_texture`
- `image\gpu\sgl_texture`

<a id="family-textures-coordinates"></a>
### Texture coordinates

- `image\gpu\glVertexArrayMultiTexCoordOffsetEXT`
- `image\gpu\glVertexArrayTexCoordOffsetEXT`

<a id="family-textures-access"></a>
### Pixel access and updates

- `image\gpu\glUnmapTexture2DINTEL`

<a id="family-textures-view"></a>
### Views and memory placement

- `image\gpu\glTextureRangeAPPLE`
- `image\gpu\glTextureView`
- `image\gpu\glTextureViewEXT`
- `image\gpu\glTextureViewOES`

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

- `image\gpu\sgl_matrix_mode_texture`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
