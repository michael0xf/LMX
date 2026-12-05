# Textures, images and samplers — 3

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `smg` | Sokol sampler previously obtained through sg_alloc_sampler; sg_init_sampler initializes it from desc. |
| `texture`, `img`, `smp`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Texture dimensions, layers and mip levels. level/lod selects a level; samples is the multisample count, and fixedSampleLocations controls sample positions. SDL depth_or_layer_count is 3D depth or array-layer count. |
| `internalformat`, `internalFormat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `desc`, `flags` | Texture/sampler description, storage usage and allowed access. |
| `memory`, `offset` | External memory object with byte offset, or an existing native image/surface. |

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97915)
- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97930)
- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97946)
- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97962)
- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97979)
- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97996)
- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98014)
- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98031)
- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98049)
- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98067)
- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98086)
- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98103)
- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98121)
- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98140)
- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98159)
- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98179)
- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5854)
- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5876)
- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6216)
- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6240)
- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6288)
- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6312)
- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6463)
- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6487)
- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6596)
- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6622)
- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6738)
- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6762)
- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7569)
- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7593)

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `desc` | Sokol copy/write description: source/destination resources, image region and data layout. |
| `texture`, `img`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth` | Region origin and dimensions in pixels or texels. src/dst refer to source and destination images; 3D regions also have depth. |
| `format`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pixels` | Pixel storage: input to Upload/Image/SubImage and output of Get/Read. With a pixel-buffer object bound, the pointer can specify a buffer offset. |
| `level` | Mip level, layer or cubemap face; sourceBaseLevel/sourceLevelCount selects a mip-level range. |

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98198)
- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98216)
- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98235)
- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98255)
- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98276)
- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98298)
- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6086)
- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6098)
- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7511)
- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7780)
- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7792)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97727)
- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97742)
- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97756)
- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97771)
- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97785)
- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97800)
- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97814)
- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97829)
- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97843)
- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97858)
- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97872)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `smp` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `tex_view` | Texture view bound to the current Sokol slot. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8048)
- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8082)
- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8545)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit` | Texture unit or object whose coordinates are set/read. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101598)
- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101688)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `level` | Texture, mip level and modified region; surface receives a surface for pixel writes. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100447)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `length`, `pointer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `origtexture`, `minlevel`, `numlevels`, `minlayer`, `numlayers` | Original texture and mip/layer ranges exposed by a new view. |

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97887)
- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98321)
- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98340)
- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98359)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

No arguments: the method selects the texture-matrix stack for subsequent matrix operations.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8279)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
