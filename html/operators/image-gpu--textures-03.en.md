# Textures, images and samplers — 3

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L12514)
- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19021)
- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L12606)
- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19037)
- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L12990)
- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L19272)
- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L12642)
- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19054)
- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L12866)
- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L19255)
- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13161)
- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13058)
- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L13025)
- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L12938)
- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L12903)
- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L22617)
- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L64367)
- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L64377)
- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L64976)
- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L65226)
- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L64981)
- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L65231)
- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L64986)
- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L65236)
- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L63851)
- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L63884)
- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L65448)
- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L65458)
- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L65061)
- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L65266)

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

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L10290)
- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18264)
- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L10158)
- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18043)
- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L10001)
- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17849)
- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L65433)
- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L65438)
- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L65056)
- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L65518)
- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L65523)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23790)
- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L21805)
- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23795)
- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L19738)
- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L23138)
- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21763)
- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23800)
- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L17511)
- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L22410)
- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21768)
- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23805)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `smp` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `tex_view` | Texture view bound to the current Sokol slot. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L64562)
- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L64572)
- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L65282)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit` | Texture unit or object whose coordinates are set/read. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L22986)
- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L19298)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `level` | Texture, mip level and modified region; surface receives a surface for pixel writes. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L9029)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `length`, `pointer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `origtexture`, `minlevel`, `numlevels`, `minlayer`, `numlayers` | Original texture and mip/layer ranges exposed by a new view. |

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L11721)
- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/image.lm2#L32148)
- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L32153)
- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L32158)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

No arguments: the method selects the texture-matrix stack for subsequent matrix operations.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L64612)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
