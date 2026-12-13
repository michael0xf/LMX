# Textures, images and samplers — 1

Textures, images and samplers — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-textures"></a>
## Textures, images and samplers

A texture describes image dimensions and format; a sampler controls reading, filtering and boundary handling. Allocate storage, upload pixels, configure the required mip levels and bind the resource to its consuming stage.

One texture row containing two RGBA8 pixels. The upload also supplies the dimensions and format of these bytes.

```lmx
TextureRow:
    size_t: width 2
    size_t: height 1
    [2][4]u8: pixel [[255 0 0 255] [0 0 255 255]]
```

<a id="family-textures-lifetime"></a>
### Creation, dimensions and storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `texture`, `textures`, `texunit`, `unit`, `sampler`, `samplers`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `width`, `height`, `depth_or_layer_count`, `sample_count` | Texture dimensions, layers and mip levels. level/lod selects a level; samples is the multisample count, and fixedSampleLocations controls sample positions. SDL depth_or_layer_count is 3D depth or array-layer count. |
| `format`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `createinfo`, `props`, `attrib_list`, `usage`, `access` | Texture/sampler description, storage usage and allowed access. |
| `offset`, `vkImage`, `image`, `surface` | External memory object with byte offset, or an existing native image/surface. |
| `command_buffer`, `compute_pass`, `render_pass`, `storage_textures`, `num_bindings`, `first_slot`, `count`, `n` | Pass and storage-texture array with first slot/count; n also specifies the number of objects to create. |
| `coord`, `texCoordSet`, `params`, `pname`, `value`, `values` | Coordinate generation or a selected texture property: coordinate set/components, coefficients and value. |
| `s0`, `t0`, `s1`, `t1`, `x0`, `y0`, `x1`, `y1`, `z`, `w`, `h` | Texture/screen region bounds, or the prepared image-management object. |

- [`image\gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L45733)

  Binds storage textures as readonly for use on the compute pipeline.

  **Call shape [`SDL_BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L45733):**

  ```lm2
  image\gpu\sdl\BindGPUComputeStorageTextures(input_compute_pass input_first_slot input_storage_textures input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These textures must have been created with
  SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_READ.

  The textures being bound must have a matching type declared in the shader
  (2D, 3D, 2DMS, etc.)

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUComputePipeline().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUComputePipeline

  </details>

  **C implementation:** [SDL_gpu.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2619)

  Source: [SDL_gpu.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3750) · [LMX adapter: image.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45722) · [SDL_gpu.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3771) · [LMX adapter: image.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb0c5c340d72f4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUComputeStorageTextures](https://wiki.libsdl.org/SDL3/SDL_BindGPUComputeStorageTextures) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46405)

  Binds storage textures for use on the fragment shader.

  **Call shape [`SDL_BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46405):**

  ```lm2
  image\gpu\sdl\BindGPUFragmentStorageTextures(input_render_pass input_first_slot input_storage_textures input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These textures must have been created with
  SDL_GPU_TEXTUREUSAGE_GRAPHICS_STORAGE_READ.

  The textures being bound must have a matching type declared in the shader
  (2D, 3D, 2DMS, etc.)

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUShader().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2254)

  Source: [SDL_gpu.h:3496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3496) · [LMX adapter: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46394) · [SDL_gpu.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3517) · [LMX adapter: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c305879950c51cd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUFragmentStorageTextures](https://wiki.libsdl.org/SDL3/SDL_BindGPUFragmentStorageTextures) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46414)

  Binds storage textures for use on the vertex shader.

  **Call shape [`SDL_BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46414):**

  ```lm2
  image\gpu\sdl\BindGPUVertexStorageTextures(input_render_pass input_first_slot input_storage_textures input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These textures must have been created with
  SDL_GPU_TEXTUREUSAGE_GRAPHICS_STORAGE_READ.

  The textures being bound must have a matching type declared in the shader
  (2D, 3D, 2DMS, etc.)

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUShader().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2135)

  Source: [SDL_gpu.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3417) · [LMX adapter: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46394) · [SDL_gpu.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3438) · [LMX adapter: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2137fa44c235cf0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUVertexStorageTextures](https://wiki.libsdl.org/SDL3/SDL_BindGPUVertexStorageTextures) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L45247)

  Calculate the size in bytes of a texture format with dimensions.

  **Result:** the size of a texture with this format and dimensions.

  **Call shape [`SDL_CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L45247):**

  ```lm2
  image\gpu\sdl\CalculateGPUTextureFormatSize(input_format input_width input_height input_depth_or_layer_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3561)

  Source: [SDL_gpu.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4558) · [LMX adapter: image.lm2:45234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45234) · [SDL_gpu.h:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4569) · [LMX adapter: image.lm2:45234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf52f593d6091eb0).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CalculateGPUTextureFormatSize](https://wiki.libsdl.org/SDL3/SDL_CalculateGPUTextureFormatSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46271)

  Creates a sampler object to be used when binding textures in a graphics workflow.

  **Result:** a sampler object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46271):**

  ```lm2
  image\gpu\sdl\CreateGPUSampler(input_device input_createinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There are optional properties that can be provided through `props`. These
  are the supported properties:

  - `SDL_PROP_GPU_SAMPLER_CREATE_NAME_STRING`: a name that can be displayed
  in debugging tools.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindGPUVertexSamplers
  sa: SDL_BindGPUFragmentSamplers
  sa: SDL_ReleaseGPUSampler

  </details>

  **C implementation:** [SDL_gpu.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1166)

  Source: [SDL_gpu.h:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2678) · [LMX adapter: image.lm2:46262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46262) · [SDL_gpu.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2699) · [LMX adapter: image.lm2:46262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70b1df156e2973e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUSampler](https://wiki.libsdl.org/SDL3/SDL_CreateGPUSampler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46299)

  Creates a texture object to be used in graphics or compute workflows.

  **Result:** a texture object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46299):**

  ```lm2
  image\gpu\sdl\CreateGPUTexture(input_device input_createinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The contents of this texture are undefined until data is written to the
  texture, either via SDL_UploadToGPUTexture or by performing a render or
  compute pass with this texture as a target.

  Note that certain combinations of usage flags are invalid. For example, a
  texture cannot have both the SAMPLER and GRAPHICS_STORAGE_READ flags.

  If you request a sample count higher than the hardware supports, the
  implementation will automatically fall back to the highest available sample
  count.

  There are optional properties that can be provided through
  SDL_GPUTextureCreateInfo's `props`. These are the supported properties:

  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_R_FLOAT`: (Direct3D 12 only) if
  the texture usage is SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, clear the texture
  to a color with this red intensity. Defaults to zero.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_G_FLOAT`: (Direct3D 12 only) if
  the texture usage is SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, clear the texture
  to a color with this green intensity. Defaults to zero.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_B_FLOAT`: (Direct3D 12 only) if
  the texture usage is SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, clear the texture
  to a color with this blue intensity. Defaults to zero.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_A_FLOAT`: (Direct3D 12 only) if
  the texture usage is SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, clear the texture
  to a color with this alpha intensity. Defaults to zero.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_DEPTH_FLOAT`: (Direct3D 12 only)
  if the texture usage is SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET, clear
  the texture to a depth of this value. Defaults to zero.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_STENCIL_NUMBER`: (Direct3D 12
  only) if the texture usage is SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET,
  clear the texture to a stencil of this Uint8 value. Defaults to zero.
  - `SDL_PROP_GPU_TEXTURE_CREATE_NAME_STRING`: a name that can be displayed
  in debugging tools.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UploadToGPUTexture
  sa: SDL_DownloadFromGPUTexture
  sa: SDL_BeginGPURenderPass
  sa: SDL_BeginGPUComputePass
  sa: SDL_BindGPUVertexSamplers
  sa: SDL_BindGPUVertexStorageTextures
  sa: SDL_BindGPUFragmentSamplers
  sa: SDL_BindGPUFragmentStorageTextures
  sa: SDL_BindGPUComputeStorageTextures
  sa: SDL_BlitGPUTexture
  sa: SDL_ReleaseGPUTexture
  sa: SDL_GPUTextureSupportsFormat

  </details>

  **C implementation:** [SDL_gpu.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1237)

  Source: [SDL_gpu.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2784) · [LMX adapter: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46290) · [SDL_gpu.h:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2842) · [LMX adapter: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7389b27eed36f6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUTexture](https://wiki.libsdl.org/SDL3/SDL_CreateGPUTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L46595)

  Create a texture for a rendering context.

  **Result:** the created texture or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L46595):**

  ```lm2
  image\gpu\sdl\CreateTexture(input_renderer input_format input_access input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The contents of a texture when first created are not defined.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTextureFromSurface
  sa: SDL_CreateTextureWithProperties
  sa: SDL_DestroyTexture
  sa: SDL_GetTextureSize
  sa: SDL_UpdateTexture

  </details>

  **C implementation:** [SDL_render.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1680)

  Source: [SDL_render.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-625) · [LMX adapter: image.lm2:46580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46580) · [SDL_render.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-648) · [LMX adapter: image.lm2:46580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc04cca72ce38824).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTexture](https://wiki.libsdl.org/SDL3/SDL_CreateTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L46972)

  Create a texture from an existing surface.

  **Result:** the created texture or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L46972):**

  ```lm2
  image\gpu\sdl\CreateTextureFromSurface(input_renderer input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The surface is not modified or freed by this function.

  The SDL_TextureAccess hint for the created texture is
  `SDL_TEXTUREACCESS_STATIC`.

  The pixel format of the created texture may be different from the pixel
  format of the surface, and can be queried using the
  SDL_PROP_TEXTURE_FORMAT_NUMBER property.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTexture
  sa: SDL_CreateTextureWithProperties
  sa: SDL_DestroyTexture

  </details>

  **C implementation:** [SDL_render.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1769)

  Source: [SDL_render.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-650) · [LMX adapter: image.lm2:46963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46963) · [SDL_render.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-676) · [LMX adapter: image.lm2:46963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f49952e9350e19c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTextureFromSurface](https://wiki.libsdl.org/SDL3/SDL_CreateTextureFromSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L46609)

  Create a texture for a rendering context with the specified properties.

  **Result:** the created texture or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L46609):**

  ```lm2
  image\gpu\sdl\CreateTextureWithProperties(input_renderer input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These are the supported properties:

  - `SDL_PROP_TEXTURE_CREATE_COLORSPACE_NUMBER`: an SDL_Colorspace value
  describing the texture colorspace, defaults to SDL_COLORSPACE_SRGB_LINEAR
  for floating point textures, SDL_COLORSPACE_HDR10 for 10-bit textures,
  SDL_COLORSPACE_SRGB for other RGB textures and SDL_COLORSPACE_JPEG for
  YUV textures.
  - `SDL_PROP_TEXTURE_CREATE_FORMAT_NUMBER`: one of the enumerated values in
  SDL_PixelFormat, defaults to the best RGBA format for the renderer
  - `SDL_PROP_TEXTURE_CREATE_ACCESS_NUMBER`: one of the enumerated values in
  SDL_TextureAccess, defaults to SDL_TEXTUREACCESS_STATIC
  - `SDL_PROP_TEXTURE_CREATE_WIDTH_NUMBER`: the width of the texture in
  pixels, required
  - `SDL_PROP_TEXTURE_CREATE_HEIGHT_NUMBER`: the height of the texture in
  pixels, required
  - `SDL_PROP_TEXTURE_CREATE_PALETTE_POINTER`: an SDL_Palette to use with
  palettized texture formats. This can be set later with
  SDL_SetTexturePalette()
  - `SDL_PROP_TEXTURE_CREATE_SDR_WHITE_POINT_FLOAT`: for HDR10 and floating
  point textures, this defines the value of 100% diffuse white, with higher
  values being displayed in the High Dynamic Range headroom. This defaults
  to 100 for HDR10 textures and 1.0 for floating point textures.
  - `SDL_PROP_TEXTURE_CREATE_HDR_HEADROOM_FLOAT`: for HDR10 and floating
  point textures, this defines the maximum dynamic range used by the
  content, in terms of the SDR white point. This would be equivalent to
  maxCLL / SDL_PROP_TEXTURE_CREATE_SDR_WHITE_POINT_FLOAT for HDR10 content.
  If this is defined, any values outside the range supported by the display
  will be scaled into the available HDR headroom, otherwise they are
  clipped.

  With the direct3d11 renderer:

  - `SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_POINTER`: the ID3D11Texture2D
  associated with the texture, if you want to wrap an existing texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_U_POINTER`: the ID3D11Texture2D
  associated with the U plane of a YUV texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_V_POINTER`: the ID3D11Texture2D
  associated with the V plane of a YUV texture, if you want to wrap an
  existing texture.

  With the direct3d12 renderer:

  - `SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_POINTER`: the ID3D12Resource
  associated with the texture, if you want to wrap an existing texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_U_POINTER`: the ID3D12Resource
  associated with the U plane of a YUV texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_V_POINTER`: the ID3D12Resource
  associated with the V plane of a YUV texture, if you want to wrap an
  existing texture.

  With the metal renderer:

  - `SDL_PROP_TEXTURE_CREATE_METAL_PIXELBUFFER_POINTER`: the CVPixelBufferRef
  associated with the texture, if you want to create a texture from an
  existing pixel buffer.

  With the opengl renderer:

  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_NUMBER`: the GLuint texture
  associated with the texture, if you want to wrap an existing texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_UV_NUMBER`: the GLuint texture
  associated with the UV plane of an NV12 texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_U_NUMBER`: the GLuint texture
  associated with the U plane of a YUV texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_V_NUMBER`: the GLuint texture
  associated with the V plane of a YUV texture, if you want to wrap an
  existing texture.

  With the opengles2 renderer:

  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_NUMBER`: the GLuint texture
  associated with the texture, if you want to wrap an existing texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_UV_NUMBER`: the GLuint texture
  associated with the UV plane of an NV12 texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_U_NUMBER`: the GLuint texture
  associated with the U plane of a YUV texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_V_NUMBER`: the GLuint texture
  associated with the V plane of a YUV texture, if you want to wrap an
  existing texture.

  With the vulkan renderer:

  - `SDL_PROP_TEXTURE_CREATE_VULKAN_TEXTURE_NUMBER`: the VkImage associated
  with the texture, if you want to wrap an existing texture.
  - `SDL_PROP_TEXTURE_CREATE_VULKAN_LAYOUT_NUMBER`: the VkImageLayout for the
  VkImage, defaults to VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL.

  With the GPU renderer:

  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_POINTER`: the SDL_GPUTexture
  associated with the texture, if you want to wrap an existing texture.
  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_UV_NUMBER`: the SDL_GPUTexture
  associated with the UV plane of an NV12 texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_U_NUMBER`: the SDL_GPUTexture
  associated with the U plane of a YUV texture, if you want to wrap an
  existing texture.
  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_V_NUMBER`: the SDL_GPUTexture
  associated with the V plane of a YUV texture, if you want to wrap an
  existing texture.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProperties
  sa: SDL_CreateTexture
  sa: SDL_CreateTextureFromSurface
  sa: SDL_DestroyTexture
  sa: SDL_GetTextureSize
  sa: SDL_UpdateTexture

  </details>

  **C implementation:** [SDL_render.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1493)

  Source: [SDL_render.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-678) · [LMX adapter: image.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46600) · [SDL_render.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-804) · [LMX adapter: image.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46600)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2aff21b5209ff48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTextureWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateTextureWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L48898)

  Destroy the specified texture.

  **Call shape [`SDL_DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L48898):**

  ```lm2
  image\gpu\sdl\DestroyTexture(input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Passing NULL or an otherwise invalid texture will set the SDL error message
  to "Invalid texture".

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTexture
  sa: SDL_CreateTextureFromSurface

  </details>

  **C implementation:** [SDL_render.c:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5605)

  Source: [SDL_render.h:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2623) · [LMX adapter: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48893) · [SDL_render.h:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2638) · [LMX adapter: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48893)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4713026c2896f336).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyTexture](https://wiki.libsdl.org/SDL3/SDL_DestroyTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L10189)

  Obtains the texel block size for a texture format.

  **Result:** the texel block size of the texture format.

  **Call shape [`SDL_GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L10189):**

  ```lm2
  image\gpu\sdl\GPUTextureFormatTexelBlockSize(input_format)
  ```

  <a id="worked-capi_01dc87e22e99ad90"></a>
  **LMX example · `SDL_GPUTextureFormatTexelBlockSize`**

  Collect the inputs of `GPUTextureFormatTexelBlockSize` in one method description.

  ```lm2
  ReadGPUTextureFormatTexelBlockSize:
      image\gpu\sdl\SDL_GPUTextureFormat: format
      return: image\gpu\sdl\Uint32
      run:
          return: image\gpu\sdl\GPUTextureFormatTexelBlockSize(format)
  ```

  Calling `run` yields a `Uint32` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_UploadToGPUTexture

  </details>

  **C implementation:** [SDL_gpu.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-799)

  Source: [SDL_gpu.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4512) · [LMX adapter: image.lm2:10182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10182) · [SDL_gpu.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4522) · [LMX adapter: image.lm2:10182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01dc87e22e99ad90).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GPUTextureFormatTexelBlockSize](https://wiki.libsdl.org/SDL3/SDL_GPUTextureFormatTexelBlockSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L45911)

  Determines whether a texture format is supported for a given type and usage.

  **Result:** whether the texture format is supported for this type and usage.

  **Call shape [`SDL_GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L45911):**

  ```lm2
  image\gpu\sdl\GPUTextureSupportsFormat(input_device input_format input_type input_usage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-922)

  Source: [SDL_gpu.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4525) · [LMX adapter: image.lm2:45898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45898) · [SDL_gpu.h:4537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4537) · [LMX adapter: image.lm2:45898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a71501990d815d40).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GPUTextureSupportsFormat](https://wiki.libsdl.org/SDL3/SDL_GPUTextureSupportsFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L45893)

  Determines if a sample count for a texture format is supported.

  **Result:** whether the sample count is supported for this texture format.

  **Call shape [`SDL_GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L45893):**

  ```lm2
  image\gpu\sdl\GPUTextureSupportsSampleCount(input_device input_format input_sample_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-948)

  Source: [SDL_gpu.h:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4543) · [LMX adapter: image.lm2:45882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45882) · [SDL_gpu.h:4553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4553) · [LMX adapter: image.lm2:45882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45882)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_248aadf46fd133fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GPUTextureSupportsSampleCount](https://wiki.libsdl.org/SDL3/SDL_GPUTextureSupportsSampleCount) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45600)

  Generates mipmaps for the given texture.

  **Call shape [`SDL_GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45600):**

  ```lm2
  image\gpu\sdl\GenerateMipmapsForGPUTexture(input_command_buffer input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must not be called inside of any pass.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3086)

  Source: [SDL_gpu.h:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4056) · [LMX adapter: image.lm2:45593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45593) · [SDL_gpu.h:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4066) · [LMX adapter: image.lm2:45593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1575e2d5a6e96417).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GenerateMipmapsForGPUTexture](https://wiki.libsdl.org/SDL3/SDL_GenerateMipmapsForGPUTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L10373)

  Get the GPU texture format corresponding to an SDL pixel format.

  **Result:** the corresponding GPU texture format, or
  SDL_GPU_TEXTUREFORMAT_INVALID if there is no corresponding GPU
  texture format.

  **Call shape [`SDL_GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L10373):**

  ```lm2
  image\gpu\sdl\GetGPUTextureFormatFromPixelFormat(input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_gpu.c:3610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3610)

  Source: [SDL_gpu.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4586) · [LMX adapter: image.lm2:10365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10365) · [SDL_gpu.h:4596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4596) · [LMX adapter: image.lm2:10365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09d6249f337e0be2).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPUTextureFormatFromPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetGPUTextureFormatFromPixelFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L10178)

  Get the SDL pixel format corresponding to a GPU texture format.

  **Result:** the corresponding pixel format, or SDL_PIXELFORMAT_UNKNOWN if
  there is no corresponding pixel format.

  **Call shape [`SDL_GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L10178):**

  ```lm2
  image\gpu\sdl\GetPixelFormatFromGPUTextureFormat(input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_gpu.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3574)

  Source: [SDL_gpu.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4575) · [LMX adapter: image.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10171) · [SDL_gpu.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4584) · [LMX adapter: image.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e43c289f2ddb18f).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetPixelFormatFromGPUTextureFormat](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatFromGPUTextureFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L47780)

  Get the size of a texture, as floating point values.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L47780):**

  ```lm2
  image\gpu\sdl\GetTextureSize(input_texture input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1922)

  Source: [SDL_render.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-979) · [LMX adapter: image.lm2:47767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47767) · [SDL_render.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-994) · [LMX adapter: image.lm2:47767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4c6156440a42007).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureSize](https://wiki.libsdl.org/SDL3/SDL_GetTextureSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46030)

  Frees the given sampler as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46030):**

  ```lm2
  image\gpu\sdl\ReleaseGPUSampler(input_device input_sampler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the sampler after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1552)

  Source: [SDL_gpu.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3067) · [LMX adapter: image.lm2:46023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46023) · [SDL_gpu.h:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3077) · [LMX adapter: image.lm2:46023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46023)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_894a9c3a42e2e806).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUSampler](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUSampler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46054)

  Frees the given texture as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46054):**

  ```lm2
  image\gpu\sdl\ReleaseGPUTexture(input_device input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the texture after calling this function.

  Disposal

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1537)

  Source: [SDL_gpu.c:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1535) · [SDL_gpu.h:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3053) · [LMX adapter: image.lm2:46047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c44d4ade1fc15cd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUTexture](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5515)

  **Call shape [`glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5515):**

  ```lm2
  image\gpu\sdl\glBindTexGenParameterEXT(input_unit input_coord input_value)
  ```

  Source: [SDL_opengl_glext.h:9313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9313) · [LMX adapter: image.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5506) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0be2b8d81640ba4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L30125)

  **Call shape [`glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L30125):**

  ```lm2
  image\gpu\sdl\glClearPixelLocalStorageuiEXT(input_offset input_n input_values)
  ```

  Source: [SDL_opengles2_gl2ext.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2000) · [LMX adapter: image.lm2:30116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30116) · [gl.xml:8644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67b2f3c39170e374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L30524)

  **Call shape [`glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L30524):**

  ```lm2
  image\gpu\sdl\glCreateSamplers(input_n input_samplers)
  ```

  Source: [SDL_opengl_glext.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3108) · [LMX adapter: image.lm2:30517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30517) · [glCreateSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07cdab6bb5fdb56f).

  **Further reading:** [DevDocs: glCreateSamplers](https://devdocs.io/opengl~4/glcreatesamplers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L23049)

  **Call shape [`glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L23049):**

  ```lm2
  image\gpu\sdl\glCreateTextures(input_target input_n input_textures)
  ```

  Source: [SDL_opengl_glext.h:3061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3061) · [LMX adapter: image.lm2:23040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23040) · [glCreateTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98bf89c91abc3c3a).

  **Further reading:** [DevDocs: glCreateTextures](https://devdocs.io/opengl~4/glcreatetextures.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L30728)

  **Call shape [`glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L30728):**

  ```lm2
  image\gpu\sdl\glDeleteSamplers(input_count input_samplers)
  ```

  Source: [SDL_opengl_glext.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1871) · [LMX adapter: image.lm2:30721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30721) · [glDeleteSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d81cb6cf729cb57).

  **Further reading:** [DevDocs: glDeleteSamplers](https://devdocs.io/opengl~4/gldeletesamplers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L30984)

  **Call shape [`glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L30984):**

  ```lm2
  image\gpu\sdl\glDeleteTextures(input_n input_textures)
  ```

  Source: [SDL_opengl.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1348) · [LMX adapter: image.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30977) · [glDeleteTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fefc43f93a8f3915).

  **Further reading:** [DevDocs: glDeleteTextures](https://devdocs.io/opengl~4/gldeletetextures.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30973)

  **Call shape [`glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30973):**

  ```lm2
  image\gpu\sdl\glDeleteTexturesEXT(input_n input_textures)
  ```

  Source: [SDL_opengl_glext.h:8862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8862) · [LMX adapter: image.lm2:30966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30966) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6105a148717ae962).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L31409)

  **Call shape [`glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L31409):**

  ```lm2
  image\gpu\sdl\glDrawVkImageNV(input_vkImage input_sampler input_x0 input_y0 input_x1 input_y1 input_z input_s0 input_t0 input_s1 input_t1)
  ```

  Source: [SDL_opengl_glext.h:10181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10181) · [LMX adapter: image.lm2:31384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31384) · [gl.xml:29696](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29696)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fb31627569a842d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L13383)

  **Call shape [`glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L13383):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetTexStorageEXT(input_target input_image input_attrib_list)
  ```

  Source: [SDL_opengl_glext.h:6781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6781) · [LMX adapter: image.lm2:13374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13374) · [gl.xml:11712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7435980c456266c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L31888)

  **Call shape [`glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L31888):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetTextureStorageEXT(input_texture input_image input_attrib_list)
  ```

  Source: [SDL_opengl_glext.h:6782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6782) · [LMX adapter: image.lm2:31879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31879) · [gl.xml:11723](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5e962da3be223c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L30257)

  **Call shape [`glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L30257):**

  ```lm2
  image\gpu\sdl\glGenSamplers(input_count input_samplers)
  ```

  Source: [SDL_opengl_glext.h:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1870) · [LMX adapter: image.lm2:30250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30250) · [glGenSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71be12a55a61694d).

  **Further reading:** [DevDocs: glGenSamplers](https://devdocs.io/opengl~4/glgensamplers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L30575)

  1.1 functions

  **Call shape [`glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L30575):**

  ```lm2
  image\gpu\sdl\glGenTextures(input_n input_textures)
  ```

  Source: [SDL_opengl.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1344) · [LMX adapter: image.lm2:30567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30567) · [SDL_opengl.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1346) · [LMX adapter: image.lm2:30567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30567)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71256dd0536e17be).

  **Further reading:** [DevDocs: glGenTextures](https://devdocs.io/opengl~4/glgentextures.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30563)

  **Call shape [`glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30563):**

  ```lm2
  image\gpu\sdl\glGenTexturesEXT(input_n input_textures)
  ```

  Source: [SDL_opengl_glext.h:8863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8863) · [LMX adapter: image.lm2:30556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30556) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7506c53cad75054a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L5392)

  **Call shape [`glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L5392):**

  ```lm2
  image\gpu\sdl\glGenerateMipmap(input_target)
  ```

  Source: [SDL_opengl_glext.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1576) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc4ce44b5c17e05).

  **Further reading:** [DevDocs: glGenerateMipmap](https://devdocs.io/opengl~4/glgeneratemipmap.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5399)

  **Call shape [`glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5399):**

  ```lm2
  image\gpu\sdl\glGenerateMipmapEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7792) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_254c25d22e1a671c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5492)

  **Call shape [`glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5492):**

  ```lm2
  image\gpu\sdl\glGenerateMultiTexMipmapEXT(input_texunit input_target)
  ```

  Source: [SDL_opengl_glext.h:7541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7541) · [LMX adapter: image.lm2:5485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5485) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62bc04440816d153).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L9429)

  **Call shape [`glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L9429):**

  ```lm2
  image\gpu\sdl\glGenerateTextureMipmap(input_texture)
  ```

  Source: [SDL_opengl_glext.h:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3084) · [LMX adapter: image.lm2:9419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9419) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1df3c1fa8dd104e3).

  **Further reading:** [DevDocs: glGenerateTextureMipmap](https://devdocs.io/opengl~4/glgeneratemipmap.xhtml#glGenerateTextureMipmap) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32182)

  **Call shape [`glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32182):**

  ```lm2
  image\gpu\sdl\glGenerateTextureMipmapEXT(input_texture input_target)
  ```

  Source: [SDL_opengl_glext.h:7540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7540) · [LMX adapter: image.lm2:32175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32175) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe0c3580b50b3b01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L14088)

  **Call shape [`glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L14088):**

  ```lm2
  image\gpu\sdl\glGetMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7406) · [LMX adapter: image.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14077) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aa965bb5679018c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14119)

  **Call shape [`glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14119):**

  ```lm2
  image\gpu\sdl\glGetMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7407) · [LMX adapter: image.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14108) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e89ca5431150506e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L14198)

  **Call shape [`glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L14198):**

  ```lm2
  image\gpu\sdl\glGetMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7408) · [LMX adapter: image.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14187) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e912576c7aa01d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L17216)

  **Call shape [`glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L17216):**

  ```lm2
  image\gpu\sdl\glGetPathTexGenfvNV(input_texCoordSet input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11109) · [LMX adapter: image.lm2:17207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17207) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40b0c33d9d66ffcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L17641)

  **Call shape [`glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L17641):**

  ```lm2
  image\gpu\sdl\glGetPathTexGenivNV(input_texCoordSet input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11108) · [LMX adapter: image.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17632) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f051677cdda246e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26060)

  **Call shape [`glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26060):**

  ```lm2
  image\gpu\sdl\glGetPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12442) · [LMX adapter: image.lm2:26047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35d20f6557d55b92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L26112)

  **Call shape [`glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L26112):**

  ```lm2
  image\gpu\sdl\glGetPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12441) · [LMX adapter: image.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce1f2b14eaf4785e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16827)

  **Call shape [`glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16827):**

  ```lm2
  image\gpu\sdl\glGetTexGendv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1293) · [LMX adapter: image.lm2:16817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16817) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b42acc54db967f2).

  **Further reading:** [DevDocs: glGetTexGendv](https://devdocs.io/opengl~2.1/glgettexgen.xml#glGetTexGendv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16960)

  **Call shape [`glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16960):**

  ```lm2
  image\gpu\sdl\glGetTexGenfv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1294) · [LMX adapter: image.lm2:16950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16950) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2086f44c05f5e607).

  **Further reading:** [DevDocs: glGetTexGenfv](https://devdocs.io/opengl~2.1/glgettexgen.xml#glGetTexGenfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17270)

  **Call shape [`glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17270):**

  ```lm2
  image\gpu\sdl\glGetTexGeniv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1295) · [LMX adapter: image.lm2:17260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17260) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f946666538de0df).

  **Further reading:** [DevDocs: glGetTexGeniv](https://devdocs.io/opengl~2.1/glgettexgen.xml#glGetTexGeniv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16859)

  **Call shape [`glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16859):**

  ```lm2
  image\gpu\sdl\glGetTexGenxvOES(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5580) · [LMX adapter: image.lm2:16850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16850) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6121fc50f25cd006).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `texture`, `textures`, `texunit`, `unit`, `first`, `sampler`, `img`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `x`, `y`, `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `srxY`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth`, `w`, `h` | Region origin and dimensions in pixels or texels. src/dst refer to source and destination images; 3D regions also have depth. |
| `format`, `internalformat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pixels`, `data`, `texels`, `image` | Pixel storage: input to Upload/Image/SubImage and output of Get/Read. With a pixel-buffer object bound, the pointer can specify a buffer offset. |
| `bufSize`, `imageSize`, `border` | Readback capacity in bytes, compressed-image size, fourth-dimension extent/offset and the operation’s border. |
| `level`, `dstLevel`, `srcLevel`, `sourceBaseLevel`, `sourceLevelCount`, `lod`, `layer`, `layered`, `face` | Mip level, layer or cubemap face; sourceBaseLevel/sourceLevelCount selects a mip-level range. |
| `copy_pass`, `command_buffer`, `source`, `destination`, `sourceTexture`, `destinationTexture`, `srcName`, `dstName`, `srcTarget`, `dstTarget`, `sourceGpu`, `destinationGpuMask` | Copy pass and source/destination images or region descriptions; multi-GPU copies select source GPU and destination mask separately. |
| `cycle` | Permission for SDL to cycle busy destination storage when writing. |
| `filter`, `scaleMode`, `scale_mode` | Multisample count/positions, or scaling filter for a copy. |
| `pname`, `param`, `params`, `info`, `index`, `count`, `numTextures`, `maxTextures`, `handle` | Property selector/value, entry index, object count and array capacity; handle is a bindless identifier. |
| `r`, `g`, `b`, `alpha`, `blendMode`, `u_mode`, `v_mode`, `weights`, `points`, `d`, `bits`, `access` | Color modulation, blending and texture addressing, or the selected method’s filter/access parameters. |

- [`image\gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45643)

  Blits from a source texture region to a destination texture region.

  **Call shape [`SDL_BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45643):**

  ```lm2
  image\gpu\sdl\BlitGPUTexture(input_command_buffer input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must not be called inside of any pass.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3128)

  Source: [SDL_gpu.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4070) · [LMX adapter: image.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45636) · [SDL_gpu.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4080) · [LMX adapter: image.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45636)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54b4462628a1d9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BlitGPUTexture](https://wiki.libsdl.org/SDL3/SDL_BlitGPUTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L45830)

  Performs a texture-to-texture copy.

  **Call shape [`SDL_CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L45830):**

  ```lm2
  image\gpu\sdl\CopyGPUTextureToTexture(input_copy_pass input_source input_destination input_w input_h input_d input_cycle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This copy occurs on the GPU timeline. You may assume the copy has finished
  in subsequent commands.

  This function does not support copying between depth and color textures.
  For those, copy the texture to a buffer and then to the destination
  texture.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2903)

  Source: [SDL_gpu.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3959) · [LMX adapter: image.lm2:45812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45812) · [SDL_gpu.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3980) · [LMX adapter: image.lm2:45812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45812)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7042fc52024bb75d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CopyGPUTextureToTexture](https://wiki.libsdl.org/SDL3/SDL_CopyGPUTextureToTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45845)

  Copies data from a texture to a transfer buffer on the GPU timeline.

  **Call shape [`SDL_DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45845):**

  ```lm2
  image\gpu\sdl\DownloadFromGPUTexture(input_copy_pass input_source input_destination)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This data is not guaranteed to be copied until the command buffer fence is
  signaled.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2994)

  Source: [SDL_gpu.h:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4011) · [LMX adapter: image.lm2:45835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45835) · [SDL_gpu.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4024) · [LMX adapter: image.lm2:45835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81af38891150bbb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_DownloadFromGPUTexture](https://wiki.libsdl.org/SDL3/SDL_DownloadFromGPUTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46958)

  Get default texture scale mode of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46958):**

  ```lm2
  image\gpu\sdl\GetDefaultTextureScaleMode(input_renderer input_scale_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetDefaultTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6074)

  Source: [SDL_render.h:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2904) · [LMX adapter: image.lm2:46948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46948) · [SDL_render.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2920) · [LMX adapter: image.lm2:46948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_652ce6d64235ab13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDefaultTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_GetDefaultTextureScaleMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L47005)

  Get the texture addressing mode used in SDL_RenderGeometry().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L47005):**

  ```lm2
  image\gpu\sdl\GetRenderTextureAddressMode(input_renderer input_u_mode input_v_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetRenderTextureAddressMode

  </details>

  **C implementation:** [SDL_render.c:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5391)

  Source: [SDL_render.h:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2526) · [LMX adapter: image.lm2:46992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46992) · [SDL_render.h:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2545) · [LMX adapter: image.lm2:46992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c5d9e188dfb5b65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderTextureAddressMode](https://wiki.libsdl.org/SDL3/SDL_GetRenderTextureAddressMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47622)

  Get the additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47622):**

  ```lm2
  image\gpu\sdl\GetTextureAlphaMod(input_texture input_alpha)
  ```

  <a id="worked-capi_98c0bf7c4533597b"></a>
  **LMX example · `SDL_GetTextureAlphaMod`**

  Record the answer from `GetTextureAlphaMod` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\GetTextureAlphaMod(texture alpha)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureAlphaModFloat
  sa: SDL_GetTextureColorMod
  sa: SDL_SetTextureAlphaMod

  </details>

  **C implementation:** [SDL_render.c:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2120)

  Source: [SDL_render.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1185) · [LMX adapter: image.lm2:47613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47613) · [SDL_render.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1201) · [LMX adapter: image.lm2:47613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47613)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98c0bf7c4533597b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureAlphaMod](https://wiki.libsdl.org/SDL3/SDL_GetTextureAlphaMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47762)

  Get the additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47762):**

  ```lm2
  image\gpu\sdl\GetTextureAlphaModFloat(input_texture input_alpha)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureAlphaMod
  sa: SDL_GetTextureColorModFloat
  sa: SDL_SetTextureAlphaModFloat

  </details>

  **C implementation:** [SDL_render.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2137)

  Source: [SDL_render.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1203) · [LMX adapter: image.lm2:47753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47753) · [SDL_render.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1219) · [LMX adapter: image.lm2:47753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47753)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812f48d69ec9958a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureAlphaModFloat](https://wiki.libsdl.org/SDL3/SDL_GetTextureAlphaModFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47580)

  Get the blend mode used for texture copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47580):**

  ```lm2
  image\gpu\sdl\GetTextureBlendMode(input_texture input_blendMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextureBlendMode

  </details>

  **C implementation:** [SDL_render.c:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2172)

  Source: [SDL_render.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1243) · [LMX adapter: image.lm2:47571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47571) · [SDL_render.h:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1257) · [LMX adapter: image.lm2:47571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47571)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80cce0bf8fd2aaad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureBlendMode](https://wiki.libsdl.org/SDL3/SDL_GetTextureBlendMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47640)

  Get the additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47640):**

  ```lm2
  image\gpu\sdl\GetTextureColorMod(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureAlphaMod
  sa: SDL_GetTextureColorModFloat
  sa: SDL_SetTextureColorMod

  </details>

  **C implementation:** [SDL_render.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2043)

  Source: [SDL_render.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1093) · [LMX adapter: image.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47627) · [SDL_render.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1111) · [LMX adapter: image.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47627)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f4aae4003108740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureColorMod](https://wiki.libsdl.org/SDL3/SDL_GetTextureColorMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47798)

  Get the additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47798):**

  ```lm2
  image\gpu\sdl\GetTextureColorModFloat(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureAlphaModFloat
  sa: SDL_GetTextureColorMod
  sa: SDL_SetTextureColorModFloat

  </details>

  **C implementation:** [SDL_render.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2072)

  Source: [SDL_render.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1113) · [LMX adapter: image.lm2:47785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47785) · [SDL_render.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1131) · [LMX adapter: image.lm2:47785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e40ea4faa37a08ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureColorModFloat](https://wiki.libsdl.org/SDL3/SDL_GetTextureColorModFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L48877)

  Get the palette used by a texture.

  **Result:** a pointer to the palette used by the texture, or NULL if there is
  no palette used.

  **Call shape [`SDL_GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L48877):**

  ```lm2
  image\gpu\sdl\GetTexturePalette(input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetTexturePalette

  </details>

  **C implementation:** [SDL_render.c:2014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2014)

  Source: [SDL_render.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1018) · [LMX adapter: image.lm2:48870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48870) · [SDL_render.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1031) · [LMX adapter: image.lm2:48870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48870)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a439a9148fc6b385).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTexturePalette](https://wiki.libsdl.org/SDL3/SDL_GetTexturePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L48866)

  Get the properties associated with a texture.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L48866):**

  ```lm2
  image\gpu\sdl\GetTextureProperties(input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_TEXTURE_COLORSPACE_NUMBER`: an SDL_Colorspace value describing
  the texture colorspace.
  - `SDL_PROP_TEXTURE_FORMAT_NUMBER`: one of the enumerated values in
  SDL_PixelFormat.
  - `SDL_PROP_TEXTURE_ACCESS_NUMBER`: one of the enumerated values in
  SDL_TextureAccess.
  - `SDL_PROP_TEXTURE_WIDTH_NUMBER`: the width of the texture in pixels.
  - `SDL_PROP_TEXTURE_HEIGHT_NUMBER`: the height of the texture in pixels.
  - `SDL_PROP_TEXTURE_SDR_WHITE_POINT_FLOAT`: for HDR10 and floating point
  textures, this defines the value of 100% diffuse white, with higher
  values being displayed in the High Dynamic Range headroom. This defaults
  to 100 for HDR10 textures and 1.0 for other textures.
  - `SDL_PROP_TEXTURE_HDR_HEADROOM_FLOAT`: for HDR10 and floating point
  textures, this defines the maximum dynamic range used by the content, in
  terms of the SDR white point. If this is defined, any values outside the
  range supported by the display will be scaled into the available HDR
  headroom, otherwise they are clipped. This defaults to 1.0 for SDR
  textures, 4.0 for HDR10 textures, and no default for floating point
  textures.

  With the direct3d11 renderer:

  - `SDL_PROP_TEXTURE_D3D11_TEXTURE_POINTER`: the ID3D11Texture2D associated
  with the texture
  - `SDL_PROP_TEXTURE_D3D11_TEXTURE_U_POINTER`: the ID3D11Texture2D
  associated with the U plane of a YUV texture
  - `SDL_PROP_TEXTURE_D3D11_TEXTURE_V_POINTER`: the ID3D11Texture2D
  associated with the V plane of a YUV texture

  With the direct3d12 renderer:

  - `SDL_PROP_TEXTURE_D3D12_TEXTURE_POINTER`: the ID3D12Resource associated
  with the texture
  - `SDL_PROP_TEXTURE_D3D12_TEXTURE_U_POINTER`: the ID3D12Resource associated
  with the U plane of a YUV texture
  - `SDL_PROP_TEXTURE_D3D12_TEXTURE_V_POINTER`: the ID3D12Resource associated
  with the V plane of a YUV texture

  With the vulkan renderer:

  - `SDL_PROP_TEXTURE_VULKAN_TEXTURE_NUMBER`: the VkImage associated with the
  texture

  With the opengl renderer:

  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_NUMBER`: the GLuint texture associated
  with the texture
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_UV_NUMBER`: the GLuint texture
  associated with the UV plane of an NV12 texture
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_U_NUMBER`: the GLuint texture associated
  with the U plane of a YUV texture
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_V_NUMBER`: the GLuint texture associated
  with the V plane of a YUV texture
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_TARGET_NUMBER`: the GLenum for the
  texture target (`GL_TEXTURE_2D`, `GL_TEXTURE_RECTANGLE_ARB`, etc)
  - `SDL_PROP_TEXTURE_OPENGL_TEX_W_FLOAT`: the texture coordinate width of
  the texture (0.0 - 1.0)
  - `SDL_PROP_TEXTURE_OPENGL_TEX_H_FLOAT`: the texture coordinate height of
  the texture (0.0 - 1.0)

  With the opengles2 renderer:

  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_NUMBER`: the GLuint texture
  associated with the texture
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_UV_NUMBER`: the GLuint texture
  associated with the UV plane of an NV12 texture
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_U_NUMBER`: the GLuint texture
  associated with the U plane of a YUV texture
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_V_NUMBER`: the GLuint texture
  associated with the V plane of a YUV texture
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_TARGET_NUMBER`: the GLenum for the
  texture target (`GL_TEXTURE_2D`, `GL_TEXTURE_EXTERNAL_OES`, etc)

  With the gpu renderer:

  - `SDL_PROP_TEXTURE_GPU_TEXTURE_POINTER`: the SDL_GPUTexture associated
  with the texture
  - `SDL_PROP_TEXTURE_GPU_TEXTURE_UV_POINTER`: the SDL_GPUTexture associated
  with the UV plane of an NV12 texture
  - `SDL_PROP_TEXTURE_GPU_TEXTURE_U_POINTER`: the SDL_GPUTexture associated
  with the U plane of a YUV texture
  - `SDL_PROP_TEXTURE_GPU_TEXTURE_V_POINTER`: the SDL_GPUTexture associated
  with the V plane of a YUV texture

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1912)

  Source: [SDL_render.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-836) · [LMX adapter: image.lm2:48859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48859) · [SDL_render.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-933) · [LMX adapter: image.lm2:48859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecdd5b4ae56f88b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureProperties](https://wiki.libsdl.org/SDL3/SDL_GetTextureProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47608)

  Get the scale mode used for texture scale operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47608):**

  ```lm2
  image\gpu\sdl\GetTextureScaleMode(input_texture input_scaleMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2207)

  Source: [SDL_render.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1279) · [LMX adapter: image.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47599) · [SDL_render.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1293) · [LMX adapter: image.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc39c16d53c3edb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_GetTextureScaleMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45861)

  Uploads data from a transfer buffer to a texture.

  **Call shape [`SDL_UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45861):**

  ```lm2
  image\gpu\sdl\UploadToGPUTexture(input_copy_pass input_source input_destination input_cycle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The upload occurs on the GPU timeline. You may assume that the upload has
  finished in subsequent commands.

  You must align the data in the transfer buffer to a multiple of the texel
  size of the texture format.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2827)

  Source: [SDL_gpu.h:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3916) · [LMX adapter: image.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45850) · [SDL_gpu.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3933) · [LMX adapter: image.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a61be157015760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_UploadToGPUTexture](https://wiki.libsdl.org/SDL3/SDL_UploadToGPUTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L42944)

  **Call shape [`glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L42944):**

  ```lm2
  image\gpu\sdl\glBindImageTexture(input_unit input_texture input_level input_layered input_layer input_access input_format)
  ```

  Source: [SDL_opengl_glext.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2453) · [LMX adapter: image.lm2:42925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42925) · [glBindImageTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindImageTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85fe91ecfddc87e3).

  **Further reading:** [DevDocs: glBindImageTexture](https://devdocs.io/opengl~4/glbindimagetexture.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L42966)

  **Call shape [`glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L42966):**

  ```lm2
  image\gpu\sdl\glBindImageTextureEXT(input_index input_texture input_level input_layered input_layer input_access input_format)
  ```

  Source: [SDL_opengl_glext.h:8523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8523) · [LMX adapter: image.lm2:42949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42949) · [gl.xml:7675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4719584af04766c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L41841)

  **Call shape [`glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L41841):**

  ```lm2
  image\gpu\sdl\glBindImageTextures(input_first input_count input_textures)
  ```

  Source: [SDL_opengl_glext.h:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2853) · [LMX adapter: image.lm2:41832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41832) · [glBindImageTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindImageTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1474f9d4903d93d0).

  **Further reading:** [DevDocs: glBindImageTextures](https://devdocs.io/opengl~4/glbindimagetextures.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L37539)

  **Call shape [`glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L37539):**

  ```lm2
  image\gpu\sdl\glClearTexImage(input_texture input_level input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:2847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2847) · [LMX adapter: image.lm2:37526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37526) · [glClearTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3f2217b7ba3f7d5).

  **Further reading:** [DevDocs: glClearTexImage](https://devdocs.io/opengl~4/glclearteximage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L37556)

  **Call shape [`glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L37556):**

  ```lm2
  image\gpu\sdl\glClearTexImageEXT(input_texture input_level input_format input_type input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1169) · [LMX adapter: image.lm2:37543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37543) · [glClearTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffe1e6f75e50130).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38363)

  **Call shape [`glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38363):**

  ```lm2
  image\gpu\sdl\glClearTexSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2848) · [LMX adapter: image.lm2:38338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38338) · [glClearTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43814936dc29e2c5).

  **Further reading:** [DevDocs: glClearTexSubImage](https://devdocs.io/opengl~4/glcleartexsubimage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L38392)

  **Call shape [`glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L38392):**

  ```lm2
  image\gpu\sdl\glClearTexSubImageEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1170) · [LMX adapter: image.lm2:38367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38367) · [glClearTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3429cfc1575437d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14998)

  **Call shape [`glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14998):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7448) · [LMX adapter: image.lm2:14979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14979) · [gl.xml:9406](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21fa645140d2e17b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15024)

  **Call shape [`glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15024):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7447) · [LMX adapter: image.lm2:15003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15003) · [gl.xml:9417](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b75ecff983b9d2f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15052)

  **Call shape [`glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15052):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7446) · [LMX adapter: image.lm2:15029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15029) · [gl.xml:9429](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d3ff58a836314e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15415)

  **Call shape [`glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15415):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7451) · [LMX adapter: image.lm2:15396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15396) · [gl.xml:9442](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9442)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4f6cc3a617a56ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15284)

  **Call shape [`glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15284):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7450) · [LMX adapter: image.lm2:15261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15261) · [gl.xml:9453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2423f69a70eb7c15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15196)

  **Call shape [`glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15196):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7449) · [LMX adapter: image.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15169) · [gl.xml:9466](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9466)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2600a762dfdee569).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19589)

  **Call shape [`glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19589):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage1D(input_target input_level input_internalformat input_width input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2713) · [LMX adapter: image.lm2:19569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19569) · [glCompressedTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c4c5a651c0f65c).

  **Further reading:** [DevDocs: glCompressedTexImage1D](https://devdocs.io/opengl~4/glcompressedteximage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L19564)

  **Call shape [`glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L19564):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage1DARB(input_target input_level input_internalformat input_width input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4676) · [LMX adapter: image.lm2:19544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19544) · [glCompressedTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96a576f90067d50a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19651)

  **Call shape [`glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19651):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage2D(input_target input_level input_internalformat input_width input_height input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2715) · [LMX adapter: image.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19625) · [glCompressedTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab415e112e6e50ed).

  **Further reading:** [DevDocs: glCompressedTexImage2D](https://devdocs.io/opengl~4/glcompressedteximage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L19620)

  **Call shape [`glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L19620):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage2DARB(input_target input_level input_internalformat input_width input_height input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4675) · [LMX adapter: image.lm2:19594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19594) · [glCompressedTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f04f405c0088a5a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19795)

  **Call shape [`glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19795):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage3D(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2717) · [LMX adapter: image.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19768) · [glCompressedTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_269758f93def4816).

  **Further reading:** [DevDocs: glCompressedTexImage3D](https://devdocs.io/opengl~4/glcompressedteximage3d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L19763)

  **Call shape [`glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L19763):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage3DARB(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4674) · [LMX adapter: image.lm2:19736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19736) · [glCompressedTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa1eab38a3e444af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19732)

  **Call shape [`glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19732):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-591) · [LMX adapter: image.lm2:19711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19711) · [gl.xml:9559](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44043b24cb500df9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20922)

  **Call shape [`glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20922):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage1D(input_target input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2719) · [LMX adapter: image.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20902) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecdbc9dcb63e2097).

  **Further reading:** [DevDocs: glCompressedTexSubImage1D](https://devdocs.io/opengl~4/glcompressedtexsubimage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L20897)

  **Call shape [`glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L20897):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage1DARB(input_target input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4679) · [LMX adapter: image.lm2:20877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20877) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd868e7caa3f177).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20812)

  **Call shape [`glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20812):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2721) · [LMX adapter: image.lm2:20786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20786) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_894b4a228cb3debc).

  **Further reading:** [DevDocs: glCompressedTexSubImage2D](https://devdocs.io/opengl~4/glcompressedtexsubimage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L20781)

  **Call shape [`glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L20781):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage2DARB(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4678) · [LMX adapter: image.lm2:20755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20755) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_941c9094b9bddcff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20586)

  **Call shape [`glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20586):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2723) · [LMX adapter: image.lm2:20558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20558) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60c9a0abc6316cea).

  **Further reading:** [DevDocs: glCompressedTexSubImage3D](https://devdocs.io/opengl~4/glcompressedtexsubimage3d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L20649)

  **Call shape [`glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L20649):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage3DARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4677) · [LMX adapter: image.lm2:20621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20621) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4326c9f127aae82e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20678)

  **Call shape [`glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20678):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-592) · [LMX adapter: image.lm2:20653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20653) · [gl.xml:9655](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f77b6ee534fe3af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33235)

  **Call shape [`glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33235):**

  ```lm2
  image\gpu\sdl\glCompressedTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7441) · [LMX adapter: image.lm2:33216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33216) · [gl.xml:9669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b2479304940fe20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33261)

  **Call shape [`glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33261):**

  ```lm2
  image\gpu\sdl\glCompressedTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7440) · [LMX adapter: image.lm2:33240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33240) · [gl.xml:9680](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2837a95e5353d80d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33289)

  **Call shape [`glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33289):**

  ```lm2
  image\gpu\sdl\glCompressedTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7439) · [LMX adapter: image.lm2:33266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33266) · [gl.xml:9692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_666070788b003fb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38652)

  **Call shape [`glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38652):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage1D(input_texture input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3072) · [LMX adapter: image.lm2:38633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38633) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0afd3293abe03481).

  **Further reading:** [DevDocs: glCompressedTextureSubImage1D](https://devdocs.io/opengl~4/glcompressedtexsubimage1d.xhtml#glCompressedTextureSubImage1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33735)

  **Call shape [`glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33735):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_width input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7444) · [LMX adapter: image.lm2:33716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33716) · [gl.xml:9715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1811d26bb35f83b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38598)

  **Call shape [`glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38598):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3073) · [LMX adapter: image.lm2:38575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38575) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc27f0454ad562ef).

  **Further reading:** [DevDocs: glCompressedTextureSubImage2D](https://devdocs.io/opengl~4/glcompressedtexsubimage2d.xhtml#glCompressedTextureSubImage2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33687)

  **Call shape [`glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33687):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7443) · [LMX adapter: image.lm2:33664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33664) · [gl.xml:9738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8606f3df95ee99b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38502)

  **Call shape [`glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38502):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3074) · [LMX adapter: image.lm2:38475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38475) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ba1a3576606587).

  **Further reading:** [DevDocs: glCompressedTextureSubImage3D](https://devdocs.io/opengl~4/glcompressedtexsubimage3d.xhtml#glCompressedTextureSubImage3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33468)

  **Call shape [`glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33468):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7442) · [LMX adapter: image.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33441) · [gl.xml:9765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25954c80f64ec6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L33594)

  **Call shape [`glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L33594):**

  ```lm2
  image\gpu\sdl\glCopyImageSubData(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengl_glext.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2773) · [LMX adapter: image.lm2:33561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33561) · [gl.xml:10003](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10003)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a59c15e7b8094972).

  **Further reading:** [DevDocs: glCopyImageSubData](https://devdocs.io/opengl~4/glcopyimagesubdata.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L33538)

  **Call shape [`glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L33538):**

  ```lm2
  image\gpu\sdl\glCopyImageSubDataEXT(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengles2_gl2ext.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1225) · [LMX adapter: image.lm2:33505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33505) · [gl.xml:10021](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10021)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a556290f12d52baa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L33631)

  **Call shape [`glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L33631):**

  ```lm2
  image\gpu\sdl\glCopyImageSubDataNV(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:10133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10133) · [LMX adapter: image.lm2:33598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33598) · [gl.xml:10040](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10040)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704be78c571010c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L33557)

  **Call shape [`glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L33557):**

  ```lm2
  image\gpu\sdl\glCopyImageSubDataOES(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengles2_gl2ext.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-287) · [LMX adapter: image.lm2:33505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33505) · [gl.xml:10059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23caf3cb8c9680ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14948)

  **Call shape [`glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14948):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl_glext.h:7417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7417) · [LMX adapter: image.lm2:14929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14929) · [gl.xml:10078](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10078)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feb5959378ce68d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14974)

  **Call shape [`glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14974):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl_glext.h:7418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7418) · [LMX adapter: image.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14953) · [gl.xml:10089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10089)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ad5bcc49a2448c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15164)

  **Call shape [`glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15164):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:7419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7419) · [LMX adapter: image.lm2:15147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15147) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f0c1bf9fec1105d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15142)

  **Call shape [`glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15142):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7420) · [LMX adapter: image.lm2:15121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15121) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ada8c6d069cb1053).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15116)

  **Call shape [`glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15116):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7428) · [LMX adapter: image.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15093) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc7d91b0a011fb19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19472)

  **Call shape [`glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19472):**

  ```lm2
  image\gpu\sdl\glCopyTexImage1D(input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1376) · [LMX adapter: image.lm2:19449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19449) · [glCopyTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1c020da1ad1d0ad).

  **Further reading:** [DevDocs: glCopyTexImage1D](https://devdocs.io/opengl~4/glcopyteximage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19445)

  **Call shape [`glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19445):**

  ```lm2
  image\gpu\sdl\glCopyTexImage1DEXT(input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl_glext.h:7035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7035) · [LMX adapter: image.lm2:19422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19422) · [glCopyTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b758f426711a0819).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19539)

  **Call shape [`glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19539):**

  ```lm2
  image\gpu\sdl\glCopyTexImage2D(input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1382) · [LMX adapter: image.lm2:19510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19510) · [glCopyTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf8c263b9b08140a).

  **Further reading:** [DevDocs: glCopyTexImage2D](https://devdocs.io/opengl~4/glcopyteximage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19506)

  **Call shape [`glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19506):**

  ```lm2
  image\gpu\sdl\glCopyTexImage2DEXT(input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl_glext.h:7036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7036) · [LMX adapter: image.lm2:19477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19477) · [glCopyTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba801cca02a7d6c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20397)

  **Call shape [`glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20397):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage1D(input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1389) · [LMX adapter: image.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20380) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cc37fd6cc2e5d91).

  **Further reading:** [DevDocs: glCopyTexSubImage1D](https://devdocs.io/opengl~4/glcopytexsubimage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20376)

  **Call shape [`glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20376):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage1DEXT(input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:7037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7037) · [LMX adapter: image.lm2:20359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20359) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7125bc3f673443d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20288)

  **Call shape [`glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20288):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage2D(input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1394) · [LMX adapter: image.lm2:20263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20263) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3c9cb8e83f474fb).

  **Further reading:** [DevDocs: glCopyTexSubImage2D](https://devdocs.io/opengl~4/glcopytexsubimage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20259)

  **Call shape [`glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20259):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7038) · [LMX adapter: image.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20234) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb41454e119efb9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20204)

  **Call shape [`glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20204):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2251) · [LMX adapter: image.lm2:20179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20179) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64a72e6f14b1f8a6).

  **Further reading:** [DevDocs: glCopyTexSubImage3D](https://devdocs.io/opengl~4/glcopytexsubimage3d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20175)

  **Call shape [`glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20175):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7039) · [LMX adapter: image.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20150) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd7cc8849b29bfa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20229)

  **Call shape [`glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20229):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-590) · [LMX adapter: image.lm2:20208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5a83cb64e0bf989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33185)

  **Call shape [`glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33185):**

  ```lm2
  image\gpu\sdl\glCopyTextureImage1DEXT(input_texture input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl_glext.h:7380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7380) · [LMX adapter: image.lm2:33166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33166) · [gl.xml:10291](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f56b594e951239).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33211)

  **Call shape [`glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33211):**

  ```lm2
  image\gpu\sdl\glCopyTextureImage2DEXT(input_texture input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl_glext.h:7381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7381) · [LMX adapter: image.lm2:33190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33190) · [gl.xml:10302](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69fe1b13c02b3655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L43181)

  **Call shape [`glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L43181):**

  ```lm2
  image\gpu\sdl\glCopyTextureLevelsAPPLE(input_destinationTexture input_sourceTexture input_sourceBaseLevel input_sourceLevelCount)
  ```

  Source: [SDL_opengles2_gl2ext.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-957) · [LMX adapter: image.lm2:43170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43170) · [gl.xml:10314](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae4e6e15975c7258).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38283)

  **Call shape [`glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38283):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage1D(input_texture input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3075) · [LMX adapter: image.lm2:38267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38267) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef62f702b8b56f5b).

  **Further reading:** [DevDocs: glCopyTextureSubImage1D](https://devdocs.io/opengl~4/glcopytexsubimage1d.xhtml#glCopyTextureSubImage1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33436)

  **Call shape [`glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33436):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:7382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7382) · [LMX adapter: image.lm2:33419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a7445ae904a6f95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38230)

  **Call shape [`glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38230):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3076) · [LMX adapter: image.lm2:38208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38208) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99bd81b6fbc1aee4).

  **Further reading:** [DevDocs: glCopyTextureSubImage2D](https://devdocs.io/opengl~4/glcopytexsubimage2d.xhtml#glCopyTextureSubImage2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33414)

  **Call shape [`glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33414):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7383) · [LMX adapter: image.lm2:33393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33393) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cf1d46a9f254d31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38203)

  **Call shape [`glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38203):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3077) · [LMX adapter: image.lm2:38179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38179) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5749f43f4ebbd7e5).

  **Further reading:** [DevDocs: glCopyTextureSubImage3D](https://devdocs.io/opengl~4/glcopytexsubimage3d.xhtml#glCopyTextureSubImage3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33388)

  **Call shape [`glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33388):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7391) · [LMX adapter: image.lm2:33365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c14ea1223d58a56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L13369)

  **Call shape [`glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L13369):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetTexture2DOES(input_target input_image)
  ```

  Source: [SDL_opengles2_gl2ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-243) · [LMX adapter: image.lm2:13356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13356) · [gl.xml:11718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9b8b3dd06b3b20d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L33325)

  **Call shape [`glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L33325):**

  ```lm2
  image\gpu\sdl\glExtGetTexLevelParameterivQCOM(input_texture input_face input_level input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3862) · [LMX adapter: image.lm2:33312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33312) · [gl.xml:12075](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f9d1761c0907179).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L20616)

  **Call shape [`glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L20616):**

  ```lm2
  image\gpu\sdl\glExtGetTexSubImageQCOM(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_texels)
  ```

  Source: [SDL_opengles2_gl2ext.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3864) · [LMX adapter: image.lm2:20591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20591) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec2b1633d0ba1890).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L45531)

  **Call shape [`glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L45531):**

  ```lm2
  image\gpu\sdl\glExtGetTexturesQCOM(input_textures input_maxTextures input_numTextures)
  ```

  Source: [SDL_opengles2_gl2ext.h:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3858) · [LMX adapter: image.lm2:45522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45522) · [gl.xml:12097](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12097)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b51349d9d14b4b29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L15601)

  **Call shape [`glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L15601):**

  ```lm2
  image\gpu\sdl\glGetCompressedMultiTexImageEXT(input_texunit input_target input_lod input_img)
  ```

  Source: [SDL_opengl_glext.h:7452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7452) · [LMX adapter: image.lm2:15590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15590) · [gl.xml:13420](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_575db8714f13482d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21399)

  **Call shape [`glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21399):**

  ```lm2
  image\gpu\sdl\glGetCompressedTexImage(input_target input_lod input_img)
  ```

  Source: [SDL_opengl.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2725) · [LMX adapter: image.lm2:21385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21385) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89065a9af16b915b).

  **Further reading:** [DevDocs: glGetCompressedTexImage](https://devdocs.io/opengl~4/glgetcompressedteximage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21349)

  **Call shape [`glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21349):**

  ```lm2
  image\gpu\sdl\glGetCompressedTexImageARB(input_target input_level input_img)
  ```

  Source: [SDL_opengl_glext.h:4680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4680) · [LMX adapter: image.lm2:21335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21335) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_896a46bc335dd529).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L39110)

  **Call shape [`glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L39110):**

  ```lm2
  image\gpu\sdl\glGetCompressedTextureImage(input_texture input_level input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3087) · [LMX adapter: image.lm2:39097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39097) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77f8dc3ed971ac6e).

  **Further reading:** [DevDocs: glGetCompressedTextureImage](https://devdocs.io/opengl~4/glgetcompressedteximage.xhtml#glGetCompressedTextureImage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33853)

  **Call shape [`glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33853):**

  ```lm2
  image\gpu\sdl\glGetCompressedTextureImageEXT(input_texture input_target input_lod input_img)
  ```

  Source: [SDL_opengl_glext.h:7445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7445) · [LMX adapter: image.lm2:33842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33842) · [gl.xml:13450](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_851a74cbec4ef628).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38536)

  **Call shape [`glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38536):**

  ```lm2
  image\gpu\sdl\glGetCompressedTextureSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3117) · [LMX adapter: image.lm2:38507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38507) · [glGetCompressedTextureSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTextureSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_460f408d319c72f6).

  **Further reading:** [DevDocs: glGetCompressedTextureSubImage](https://devdocs.io/opengl~4/glgetcompressedtexturesubimage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26083)

  **Call shape [`glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26083):**

  ```lm2
  image\gpu\sdl\glGetDetailTexFuncSGIS(input_target input_points)
  ```

  Source: [SDL_opengl_glext.h:12375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12375) · [LMX adapter: image.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26076) · [gl.xml:13571](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13571)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa4274070022c4c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L37239)

  **Call shape [`glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L37239):**

  ```lm2
  image\gpu\sdl\glGetImageHandleARB(input_texture input_level input_layered input_layer input_format)
  ```

  Source: [SDL_opengl_glext.h:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3234) · [LMX adapter: image.lm2:37226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37226) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76772b5304a4ee29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L37248)

  **Call shape [`glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L37248):**

  ```lm2
  image\gpu\sdl\glGetImageHandleNV(input_texture input_level input_layered input_layer input_format)
  ```

  Source: [SDL_opengl_glext.h:9902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9902) · [LMX adapter: image.lm2:37226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37226) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8acdd5c9f1b9c8c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17090)

  **Call shape [`glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17090):**

  ```lm2
  image\gpu\sdl\glGetImageTransformParameterfvHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9441) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a421750c24ae08c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L17405)

  **Call shape [`glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L17405):**

  ```lm2
  image\gpu\sdl\glGetImageTransformParameterivHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9440) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e6f5336c28b006d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14134)

  **Call shape [`glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14134):**

  ```lm2
  image\gpu\sdl\glGetMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7404) · [LMX adapter: image.lm2:14123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d4ac6decd0a3af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L14213)

  **Call shape [`glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L14213):**

  ```lm2
  image\gpu\sdl\glGetMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7405) · [LMX adapter: image.lm2:14202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14202) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1fb7294b67a7ec8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14924)

  **Call shape [`glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14924):**

  ```lm2
  image\gpu\sdl\glGetMultiTexImageEXT(input_texunit input_target input_level input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7421) · [LMX adapter: image.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14909) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_110cb6f02ad6df9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15070)

  **Call shape [`glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15070):**

  ```lm2
  image\gpu\sdl\glGetMultiTexLevelParameterfvEXT(input_texunit input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7424) · [LMX adapter: image.lm2:15057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15057) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08c6491daece8a35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L15088)

  **Call shape [`glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L15088):**

  ```lm2
  image\gpu\sdl\glGetMultiTexLevelParameterivEXT(input_texunit input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7425) · [LMX adapter: image.lm2:15075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a501aee2a9cd973).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L14221)

  **Call shape [`glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L14221):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7497) · [LMX adapter: image.lm2:14202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14202) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31f43cbb881b6e37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L14245)

  **Call shape [`glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L14245):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7498) · [LMX adapter: image.lm2:14234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14234) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27c9e38ce718c9f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14142)

  **Call shape [`glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14142):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7422) · [LMX adapter: image.lm2:14123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be1f9c24dd38111c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14229)

  **Call shape [`glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14229):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7423) · [LMX adapter: image.lm2:14202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14202) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_947fdf77e387b623).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26089)

  **Call shape [`glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26089):**

  ```lm2
  image\gpu\sdl\glGetSharpenTexFuncSGIS(input_target input_points)
  ```

  Source: [SDL_opengl_glext.h:12482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12482) · [LMX adapter: image.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26076) · [gl.xml:15349](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebcc0cb6417733a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L26043)

  **Call shape [`glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L26043):**

  ```lm2
  image\gpu\sdl\glGetTexBumpParameterfvATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6379) · [LMX adapter: image.lm2:26036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14304889396efaec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L26101)

  **Call shape [`glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L26101):**

  ```lm2
  image\gpu\sdl\glGetTexBumpParameterivATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6378) · [LMX adapter: image.lm2:26094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26094)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c0d3158cb3ca8de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17167)

  **Call shape [`glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17167):**

  ```lm2
  image\gpu\sdl\glGetTexEnvfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1304) · [LMX adapter: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17115) · [glGetTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f34cab23432d4db2).

  **Further reading:** [DevDocs: glGetTexEnvfv](https://devdocs.io/opengl~2.1/glgettexenv.xml#glGetTexEnvfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17561)

  **Call shape [`glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17561):**

  ```lm2
  image\gpu\sdl\glGetTexEnviv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1305) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17509) · [glGetTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24dad9d14ab6d72d).

  **Further reading:** [DevDocs: glGetTexEnviv](https://devdocs.io/opengl~2.1/glgettexenv.xml#glGetTexEnviv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16899)

  **Call shape [`glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16899):**

  ```lm2
  image\gpu\sdl\glGetTexEnvxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5536) · [LMX adapter: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f46d9dc955d3e7c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L17044)

  **Call shape [`glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L17044):**

  ```lm2
  image\gpu\sdl\glGetTexFilterFuncSGIS(input_target input_filter input_weights)
  ```

  Source: [SDL_opengl_glext.h:12532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12532) · [LMX adapter: image.lm2:17035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17035) · [gl.xml:15440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f185380322ea09bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L19417)

  **Call shape [`glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L19417):**

  ```lm2
  image\gpu\sdl\glGetTexImage(input_target input_level input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1339) · [LMX adapter: image.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19390) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_056c89d16ffeea10).

  **Further reading:** [DevDocs: glGetTexImage](https://devdocs.io/opengl~4/glgetteximage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L19907)

  **Call shape [`glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L19907):**

  ```lm2
  image\gpu\sdl\glGetTexLevelParameterfv(input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1321) · [LMX adapter: image.lm2:19884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19884) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42e78ec2568a0183).

  **Further reading:** [DevDocs: glGetTexLevelParameterfv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTexLevelParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L19935)

  **Call shape [`glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L19935):**

  ```lm2
  image\gpu\sdl\glGetTexLevelParameteriv(input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1323) · [LMX adapter: image.lm2:19912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19912) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_595b5711bf9959a0).

  **Further reading:** [DevDocs: glGetTexLevelParameteriv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTexLevelParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L19879)

  **Call shape [`glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L19879):**

  ```lm2
  image\gpu\sdl\glGetTexLevelParameterxvOES(input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5581) · [LMX adapter: image.lm2:19868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19868) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcd96bcbfae06fec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17487)

  **Call shape [`glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17487):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1553) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3da97aba84a458de).

  **Further reading:** [DevDocs: glGetTexParameterIiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameterIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17505)

  **Call shape [`glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17505):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8825) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0449ac105254fe61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17610)

  **Call shape [`glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17610):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-612) · [LMX adapter: image.lm2:17583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17583) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3cfc5ba18da63bfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17713)

  **Call shape [`glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17713):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIuiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1554) · [LMX adapter: image.lm2:17693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17693) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_baec9f44de5d811c).

  **Further reading:** [DevDocs: glGetTexParameterIuiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17731)

  **Call shape [`glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17731):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8826) · [LMX adapter: image.lm2:17693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17693) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ba580f95132759c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17755)

  **Call shape [`glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17755):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIuivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-613) · [LMX adapter: image.lm2:17735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17735) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f334e911897cc240).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18396)

  **Call shape [`glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18396):**

  ```lm2
  image\gpu\sdl\glGetTexParameterPointervAPPLE(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6245) · [LMX adapter: image.lm2:18371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2faaacb1a9f299b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17185)

  **Call shape [`glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17185):**

  ```lm2
  image\gpu\sdl\glGetTexParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1316) · [LMX adapter: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17115) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f3f1892fbedee16).

  **Further reading:** [DevDocs: glGetTexParameterfv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17579)

  **Call shape [`glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17579):**

  ```lm2
  image\gpu\sdl\glGetTexParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1318) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17509) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20989085f3f3afd4).

  **Further reading:** [DevDocs: glGetTexParameteriv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16906)

  **Call shape [`glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16906):**

  ```lm2
  image\gpu\sdl\glGetTexParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5537) · [LMX adapter: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86a8250c9383644b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9410)

  **Call shape [`glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9410):**

  ```lm2
  image\gpu\sdl\glGetTextureHandleARB(input_texture)
  ```

  Source: [SDL_opengl_glext.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3230) · [LMX adapter: image.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9405) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a61881f9d762ea25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9443)

  **Call shape [`glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9443):**

  ```lm2
  image\gpu\sdl\glGetTextureHandleIMG(input_texture)
  ```

  Source: [SDL_opengles2_gl2ext.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2387) · [LMX adapter: image.lm2:9438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9438) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44a7b9a71825f93f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9415)

  **Call shape [`glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9415):**

  ```lm2
  image\gpu\sdl\glGetTextureHandleNV(input_texture)
  ```

  Source: [SDL_opengl_glext.h:9898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9898) · [LMX adapter: image.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9405) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a3aa0d682ece619).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L37521)

  **Call shape [`glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L37521):**

  ```lm2
  image\gpu\sdl\glGetTextureImage(input_texture input_level input_format input_type input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3086) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb1c55506629b066).

  **Further reading:** [DevDocs: glGetTextureImage](https://devdocs.io/opengl~4/glgetteximage.xhtml#glGetTextureImage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33161)

  **Call shape [`glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33161):**

  ```lm2
  image\gpu\sdl\glGetTextureImageEXT(input_texture input_target input_level input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7384) · [LMX adapter: image.lm2:33146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33146) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c5b9e9b5e46618).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L37744)

  **Call shape [`glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L37744):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameterfv(input_texture input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3088) · [LMX adapter: image.lm2:37728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37728) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62eb6275bb3c66f3).

  **Further reading:** [DevDocs: glGetTextureLevelParameterfv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTextureLevelParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33307)

  **Call shape [`glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33307):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameterfvEXT(input_texture input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7387) · [LMX adapter: image.lm2:33294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33294) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cb7e33709a26a84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L37765)

  **Call shape [`glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L37765):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameteriv(input_texture input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3089) · [LMX adapter: image.lm2:37749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37749) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0171bd0eb41d5805).

  **Further reading:** [DevDocs: glGetTextureLevelParameteriv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTextureLevelParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33342)

  **Call shape [`glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33342):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameterivEXT(input_texture input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7388) · [LMX adapter: image.lm2:33329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33329) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d8c61e6d400133b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35795)

  **Call shape [`glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35795):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3091) · [LMX adapter: image.lm2:35778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35778) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a1312b571813258).

  **Further reading:** [DevDocs: glGetTextureParameterIiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameterIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32868)

  **Call shape [`glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32868):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7493) · [LMX adapter: image.lm2:32857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32857) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_239130c538cdd3cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36096)

  **Call shape [`glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36096):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIuiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3092) · [LMX adapter: image.lm2:36079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36079) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb38ca30bbc162ce).

  **Further reading:** [DevDocs: glGetTextureParameterIuiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32892)

  **Call shape [`glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32892):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIuivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7494) · [LMX adapter: image.lm2:32881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b54ff7cf1a1912b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35354)

  **Call shape [`glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35354):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterfv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3090) · [LMX adapter: image.lm2:35337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35337) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_497d3ca026a33dce).

  **Further reading:** [DevDocs: glGetTextureParameterfv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L32779)

  **Call shape [`glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L32779):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterfvEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7385) · [LMX adapter: image.lm2:32768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32768) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_febb1a5afa9a0c08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35810)

  **Call shape [`glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35810):**

  ```lm2
  image\gpu\sdl\glGetTextureParameteriv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3093) · [LMX adapter: image.lm2:35778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35778) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ba9ba6ac6d68efa).

  **Further reading:** [DevDocs: glGetTextureParameteriv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32876)

  **Call shape [`glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32876):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7386) · [LMX adapter: image.lm2:32857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32857) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30a2a967cd1b7e51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9366)

  **Call shape [`glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9366):**

  ```lm2
  image\gpu\sdl\glGetTextureSamplerHandleARB(input_texture input_sampler)
  ```

  Source: [SDL_opengl_glext.h:3231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3231) · [LMX adapter: image.lm2:9359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8ba007f67ca6cfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9383)

  **Call shape [`glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9383):**

  ```lm2
  image\gpu\sdl\glGetTextureSamplerHandleIMG(input_texture input_sampler)
  ```

  Source: [SDL_opengles2_gl2ext.h:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2388) · [LMX adapter: image.lm2:9376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19a00c3d4b9f24a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9372)

  **Call shape [`glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9372):**

  ```lm2
  image\gpu\sdl\glGetTextureSamplerHandleNV(input_texture input_sampler)
  ```

  Source: [SDL_opengl_glext.h:9899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9899) · [LMX adapter: image.lm2:9359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45d14a1de5997357).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38470)

  **Call shape [`glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38470):**

  ```lm2
  image\gpu\sdl\glGetTextureSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3116) · [LMX adapter: image.lm2:38434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38434) · [glGetTextureSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTextureSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02ab6b7d5aacc871).

  **Further reading:** [DevDocs: glGetTextureSubImage](https://devdocs.io/opengl~4/glgettexturesubimage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21251)

  **Call shape [`glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21251):**

  ```lm2
  image\gpu\sdl\glGetnCompressedTexImage(input_target input_lod input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3119) · [LMX adapter: image.lm2:21234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21234) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_553e5f44a8f87b0b).

  **Further reading:** [DevDocs: glGetnCompressedTexImage](https://devdocs.io/opengl~4/glgetcompressedteximage.xhtml#glGetnCompressedTexImage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21230)

  **Call shape [`glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21230):**

  ```lm2
  image\gpu\sdl\glGetnCompressedTexImageARB(input_target input_lod input_bufSize input_img)
  ```

  Source: [SDL_opengl_glext.h:4262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4262) · [LMX adapter: image.lm2:21219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21219) · [gl.xml:16241](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fb9ecb011b18950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L19385)

  **Call shape [`glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L19385):**

  ```lm2
  image\gpu\sdl\glGetnTexImage(input_target input_level input_format input_type input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3120) · [LMX adapter: image.lm2:19356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19356) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e81548512c2d521).

  **Further reading:** [DevDocs: glGetnTexImage](https://devdocs.io/opengl~4/glgetteximage.xhtml#glGetnTexImage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L19352)

  **Call shape [`glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L19352):**

  ```lm2
  image\gpu\sdl\glGetnTexImageARB(input_target input_level input_format input_type input_bufSize input_img)
  ```

  Source: [SDL_opengl_glext.h:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4260) · [LMX adapter: image.lm2:19337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19337) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71acd1bd3b71c833).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L14629)

  **Call shape [`glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L14629):**

  ```lm2
  image\gpu\sdl\glImageTransformParameterfHP(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:9437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9437) · [LMX adapter: image.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7608c53127c34d26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17979)

  **Call shape [`glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17979):**

  ```lm2
  image\gpu\sdl\glImageTransformParameterfvHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9439) · [LMX adapter: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00afb300ba2c27a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L14814)

  **Call shape [`glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L14814):**

  ```lm2
  image\gpu\sdl\glImageTransformParameteriHP(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:9436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9436) · [LMX adapter: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0716ccfe1713fcf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L18157)

  **Call shape [`glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L18157):**

  ```lm2
  image\gpu\sdl\glImageTransformParameterivHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9438) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17e5f5ae56c6096).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L37137)

  **Call shape [`glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L37137):**

  ```lm2
  image\gpu\sdl\glInvalidateTexImage(input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2778) · [LMX adapter: image.lm2:37130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37130) · [glInvalidateTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50a6e7d2906242e0).

  **Further reading:** [DevDocs: glInvalidateTexImage](https://devdocs.io/opengl~4/glinvalidateteximage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38307)

  **Call shape [`glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38307):**

  ```lm2
  image\gpu\sdl\glInvalidateTexSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2777) · [LMX adapter: image.lm2:38288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38288) · [glInvalidateTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateTexSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c53d38f3049b8169).

  **Further reading:** [DevDocs: glInvalidateTexSubImage](https://devdocs.io/opengl~4/glinvalidatetexsubimage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8193)

  **Call shape [`glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8193):**

  ```lm2
  image\gpu\sdl\glIsImageHandleResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3242) · [LMX adapter: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8188) · [gl.xml:16943](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16943)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c24350ab0108bb89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8198)

  **Call shape [`glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8198):**

  ```lm2
  image\gpu\sdl\glIsImageHandleResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9910) · [LMX adapter: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8188) · [gl.xml:16947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abb8d5296f7faa7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31512)

  **Call shape [`glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31512):**

  ```lm2
  image\gpu\sdl\glLGPUCopyImageSubDataNVX(input_sourceGpu input_destinationGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srxY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:9831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9831) · [LMX adapter: image.lm2:31475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31475) · [gl.xml:17130](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_460f9388a6a31375).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8217)

  **Call shape [`glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8217):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleNonResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3236) · [LMX adapter: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8212) · [gl.xml:17424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17424)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_960a1903036312e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8222)

  **Call shape [`glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8222):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleNonResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9904) · [LMX adapter: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8212) · [gl.xml:17428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b548ef3f06fc0780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L31373)

  **Call shape [`glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L31373):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleResidentARB(input_handle input_access)
  ```

  Source: [SDL_opengl_glext.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3235) · [LMX adapter: image.lm2:31366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31366) · [gl.xml:17432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05a7580b85aba4ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31379)

  **Call shape [`glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31379):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleResidentNV(input_handle input_access)
  ```

  Source: [SDL_opengl_glext.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9903) · [LMX adapter: image.lm2:31366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31366) · [gl.xml:17437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c19b5d4ff539785).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `params`, `value` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Texture/sampler pairs, pass, first slot and binding/object count. |

- [`image\gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L45749)

  Binds texture-sampler pairs for use on the compute shader.

  **Call shape [`SDL_BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L45749):**

  ```lm2
  image\gpu\sdl\BindGPUComputeSamplers(input_compute_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The textures must have been created with SDL_GPU_TEXTUREUSAGE_SAMPLER.

  The textures being bound must have a matching type declared in the shader
  (2D, 3D, etc.). Multisample textures are not allowed.

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUComputePipeline().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUComputePipeline

  </details>

  **C implementation:** [SDL_gpu.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2577)

  Source: [SDL_gpu.h:3722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3722) · [LMX adapter: image.lm2:45738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45738) · [SDL_gpu.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3744) · [LMX adapter: image.lm2:45738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64fbe637ed7a6f44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUComputeSamplers](https://wiki.libsdl.org/SDL3/SDL_BindGPUComputeSamplers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L46447)

  Binds texture-sampler pairs for use on the fragment shader.

  **Call shape [`SDL_BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L46447):**

  ```lm2
  image\gpu\sdl\BindGPUFragmentSamplers(input_render_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The textures must have been created with SDL_GPU_TEXTUREUSAGE_SAMPLER.

  The textures being bound must have a matching type declared in the shader
  (2D, 3D, etc.). Multisample textures are not allowed.

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUShader().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2204)

  Source: [SDL_gpu.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3468) · [LMX adapter: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46436) · [SDL_gpu.h:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3490) · [LMX adapter: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f742f57bdbca2f51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUFragmentSamplers](https://wiki.libsdl.org/SDL3/SDL_BindGPUFragmentSamplers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L46456)

  Binds texture-sampler pairs for use on the vertex shader.

  **Call shape [`SDL_BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L46456):**

  ```lm2
  image\gpu\sdl\BindGPUVertexSamplers(input_render_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The textures must have been created with SDL_GPU_TEXTUREUSAGE_SAMPLER.

  The textures being bound must have a matching type declared in the shader
  (2D, 3D, etc.). Multisample textures are not allowed.

  Be sure your shader is set up according to the requirements documented in
  SDL_CreateGPUShader().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2084)

  Source: [SDL_gpu.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3389) · [LMX adapter: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46436) · [SDL_gpu.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3411) · [LMX adapter: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c0792e9d1a3f7fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BindGPUVertexSamplers](https://wiki.libsdl.org/SDL3/SDL_BindGPUVertexSamplers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L9454)

  **Call shape [`glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L9454):**

  ```lm2
  image\gpu\sdl\glBindSampler(input_unit input_sampler)
  ```

  Source: [SDL_opengl_glext.h:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1873) · [LMX adapter: image.lm2:9447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9447) · [glBindSampler.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSampler.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fda5900722909be6).

  **Further reading:** [DevDocs: glBindSampler](https://devdocs.io/opengl~4/glbindsampler.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L41828)

  **Call shape [`glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L41828):**

  ```lm2
  image\gpu\sdl\glBindSamplers(input_first input_count input_samplers)
  ```

  Source: [SDL_opengl_glext.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2852) · [LMX adapter: image.lm2:41819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41819) · [glBindSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb5cdab2eb0865d5).

  **Further reading:** [DevDocs: glBindSamplers](https://devdocs.io/opengl~4/glbindsamplers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5526)

  **Call shape [`glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5526):**

  ```lm2
  image\gpu\sdl\glBindTextureUnitParameterEXT(input_unit input_value)
  ```

  Source: [SDL_opengl_glext.h:9314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9314) · [LMX adapter: image.lm2:5519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5519) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11de87cadf548f16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35711)

  **Call shape [`glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35711):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIiv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1881) · [LMX adapter: image.lm2:35699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35699) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173e6b147a0c3e14).

  **Further reading:** [DevDocs: glGetSamplerParameterIiv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameterIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35737)

  **Call shape [`glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35737):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIivEXT(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2119) · [LMX adapter: image.lm2:35725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35725) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd1e938962992119).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L35747)

  **Call shape [`glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L35747):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIivOES(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-616) · [LMX adapter: image.lm2:35725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35725) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84738d7eb22d6582).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36049)

  **Call shape [`glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36049):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIuiv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1883) · [LMX adapter: image.lm2:36037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36037) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba7c10d0faab1a27).

  **Further reading:** [DevDocs: glGetSamplerParameterIuiv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36065)

  **Call shape [`glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36065):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIuivEXT(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2120) · [LMX adapter: image.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36053) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b19ff8bff8ec52a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L36075)

  **Call shape [`glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L36075):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIuivOES(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-617) · [LMX adapter: image.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36053) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f619acd972a6f594).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35333)

  **Call shape [`glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35333):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterfv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1882) · [LMX adapter: image.lm2:35321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35321) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a466e07df63c67f6).

  **Further reading:** [DevDocs: glGetSamplerParameterfv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35721)

  **Call shape [`glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35721):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameteriv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1880) · [LMX adapter: image.lm2:35699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35699) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16926a1ac743e64e).

  **Further reading:** [DevDocs: glGetSamplerParameteriv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L9305)

  **Call shape [`glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L9305):**

  ```lm2
  image\gpu\sdl\glIsSampler(input_sampler)
  ```

  <a id="worked-capi_e3f3984576eaa08b"></a>
  **LMX example · `glIsSampler`**

  Collect the inputs of `glIsSampler` in one method description.

  ```lm2
  ReadGlIsSampler:
      image\gpu\sdl\GLuint: sampler
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsSampler(sampler)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1872) · [LMX adapter: image.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9300) · [glIsSampler.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSampler.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f3984576eaa08b).

  **Further reading:** [DevDocs: glIsSampler](https://devdocs.io/opengl~4/glissampler.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `count`, `n` | Consecutive binding count or number of objects to check. |
| `handle`, `residences` | Bindless handle and output texture-residency flags. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5459)

  texture_border_clamp

  **Call shape [`glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5459):**

  ```lm2
  image\gpu\sdl\glActiveTexture(input_texture)
  ```

  <a id="worked-capi_7d8d2d8066da3a42"></a>
  **LMX example · `glActiveTexture`**

  Count calls to `glActiveTexture` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glActiveTexture(texture)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2704) · [LMX adapter: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5451) · [SDL_opengl.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2709) · [LMX adapter: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8d2d8066da3a42).

  **Further reading:** [DevDocs: glActiveTexture](https://devdocs.io/opengl~4/glactivetexture.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5467)

  GL_ARB_multitexture (ARB extension 1 and OpenGL 1.2.1)

  **Call shape [`glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5467):**

  ```lm2
  image\gpu\sdl\glActiveTextureARB(input_texture)
  ```

  Source: [SDL_opengl.h:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2913) · [LMX adapter: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5451) · [SDL_opengl.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2957) · [LMX adapter: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fdf28983e80d5af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L31044)

  **Call shape [`glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L31044):**

  ```lm2
  image\gpu\sdl\glAreTexturesResident(input_n input_textures input_residences)
  ```

  Source: [SDL_opengl.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1356) · [LMX adapter: image.lm2:31034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31034) · [glAreTexturesResident.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAreTexturesResident.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63ab095e07acc3ff).

  **Further reading:** [DevDocs: glAreTexturesResident](https://devdocs.io/opengl~2.1/glaretexturesresident.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L31030)

  **Call shape [`glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L31030):**

  ```lm2
  image\gpu\sdl\glAreTexturesResidentEXT(input_n input_textures input_residences)
  ```

  Source: [SDL_opengl_glext.h:8860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8860) · [LMX adapter: image.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31021) · [gl.xml:7350](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_863b361a8dbc0b8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16297)

  **Call shape [`glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16297):**

  ```lm2
  image\gpu\sdl\glBindMultiTextureEXT(input_texunit input_target input_texture)
  ```

  Source: [SDL_opengl_glext.h:7392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7392) · [LMX adapter: image.lm2:16288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16288) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55744567f833ef51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L23779)

  **Call shape [`glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L23779):**

  ```lm2
  image\gpu\sdl\glBindTexture(input_target input_texture)
  ```

  Source: [SDL_opengl.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1350) · [LMX adapter: image.lm2:23769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23769) · [glBindTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_187af6af0897d6b8).

  **Further reading:** [DevDocs: glBindTexture](https://devdocs.io/opengl~4/glbindtexture.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L23765)

  **Call shape [`glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L23765):**

  ```lm2
  image\gpu\sdl\glBindTextureEXT(input_target input_texture)
  ```

  Source: [SDL_opengl_glext.h:8861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8861) · [LMX adapter: image.lm2:23755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23755) · [glBindTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fab96b2e1e02b0e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L9465)

  **Call shape [`glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L9465):**

  ```lm2
  image\gpu\sdl\glBindTextureUnit(input_unit input_texture)
  ```

  Source: [SDL_opengl_glext.h:3085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3085) · [LMX adapter: image.lm2:9458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9458) · [glBindTextureUnit.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTextureUnit.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_662254826485dc54).

  **Further reading:** [DevDocs: glBindTextureUnit](https://devdocs.io/opengl~4/glbindtextureunit.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L41848)

  **Call shape [`glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L41848):**

  ```lm2
  image\gpu\sdl\glBindTextures(input_first input_count input_textures)
  ```

  Source: [SDL_opengl_glext.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2851) · [LMX adapter: image.lm2:41832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41832) · [glBindTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_369407a3f1e90e58).

  **Further reading:** [DevDocs: glBindTextures](https://devdocs.io/opengl~4/glbindtextures.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5474)

  **Call shape [`glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5474):**

  ```lm2
  image\gpu\sdl\glClientActiveTexture(input_texture)
  ```

  Source: [SDL_opengl.h:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2711) · [LMX adapter: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5451) · [glClientActiveTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClientActiveTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ec23cef59327869).

  **Further reading:** [DevDocs: glClientActiveTexture](https://devdocs.io/opengl~2.1/glclientactivetexture.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5481)

  **Call shape [`glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5481):**

  ```lm2
  image\gpu\sdl\glClientActiveTextureARB(input_texture)
  ```

  Source: [SDL_opengl.h:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2958) · [LMX adapter: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5451) · [glClientActiveTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClientActiveTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dfbb8d1e36a977e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8203)

  **Call shape [`glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8203):**

  ```lm2
  image\gpu\sdl\glIsTextureHandleResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3241) · [LMX adapter: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8188) · [gl.xml:17088](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ce36636dab56650).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8208)

  **Call shape [`glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8208):**

  ```lm2
  image\gpu\sdl\glIsTextureHandleResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9909) · [LMX adapter: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8188) · [gl.xml:17092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c70e5b83a9cea32a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8227)

  **Call shape [`glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8227):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleNonResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3233) · [LMX adapter: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8212) · [gl.xml:17451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89a940c75d2dfde1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8232)

  **Call shape [`glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8232):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleNonResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9901) · [LMX adapter: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8212) · [gl.xml:17455](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8609e2917c19863b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8237)

  **Call shape [`glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8237):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3232) · [LMX adapter: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8212) · [gl.xml:17459](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f6d26bcd7940170).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8242)

  **Call shape [`glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8242):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9900) · [LMX adapter: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8212) · [gl.xml:17463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17463)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_436d4ebf545b6ab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `v`, `coords` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture` | Texture unit or object whose coordinates are set/read. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L12875)

  **Call shape [`glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L12875):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1bOES(input_texture input_s)
  ```

  Source: [SDL_opengl_glext.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5378) · [LMX adapter: image.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12868) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7da5da1c394f6044).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L26236)

  **Call shape [`glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L26236):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5379) · [LMX adapter: image.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26229) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_001efa16009f6674).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L13001)

  **Call shape [`glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L13001):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1d(input_target input_s)
  ```

  <a id="worked-capi_5344e82c447862b9"></a>
  **LMX example · `glMultiTexCoord1d`**

  Count calls to `glMultiTexCoord1d` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glMultiTexCoord1d(target s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2727) · [LMX adapter: image.lm2:12991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12991) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5344e82c447862b9).

  **Further reading:** [DevDocs: glMultiTexCoord1d](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L13010)

  **Call shape [`glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L13010):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1dARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2959) · [LMX adapter: image.lm2:12991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12991) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdee9cd9dca630c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L26358)

  **Call shape [`glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L26358):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2729) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c7f471fd6431e1e).

  **Further reading:** [DevDocs: glMultiTexCoord1dv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L26367)

  **Call shape [`glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L26367):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2960) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1167ed2643c1a258).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L18728)

  **Call shape [`glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L18728):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1f(input_target input_s)
  ```

  Source: [SDL_opengl.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2731) · [LMX adapter: image.lm2:18718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18718) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ca2c82b61ec9e04).

  **Further reading:** [DevDocs: glMultiTexCoord1f](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L18737)

  **Call shape [`glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L18737):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1fARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2961) · [LMX adapter: image.lm2:18718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18718) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be53934328a12701).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L26726)

  **Call shape [`glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L26726):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2733) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1923e16917c0fc0).

  **Further reading:** [DevDocs: glMultiTexCoord1fv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L26735)

  **Call shape [`glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L26735):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2962) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba412fd0e12bc438).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L19056)

  **Call shape [`glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L19056):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1hNV(input_target input_s)
  ```

  Source: [SDL_opengl_glext.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10605) · [LMX adapter: image.lm2:19049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19049) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8eec9127e0a828a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L26801)

  **Call shape [`glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L26801):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10606) · [LMX adapter: image.lm2:26794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5199c84cb4f8bdd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L19323)

  **Call shape [`glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L19323):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1i(input_target input_s)
  ```

  Source: [SDL_opengl.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2735) · [LMX adapter: image.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19313) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fde5fa682fb7af9c).

  **Further reading:** [DevDocs: glMultiTexCoord1i](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L19332)

  **Call shape [`glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L19332):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1iARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2963) · [LMX adapter: image.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19313) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1f4a33e72bfcf60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L26945)

  **Call shape [`glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L26945):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2737) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b47a6a667b97c47c).

  **Further reading:** [DevDocs: glMultiTexCoord1iv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L26954)

  **Call shape [`glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L26954):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2964) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_097b559f7fc140bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L21715)

  **Call shape [`glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L21715):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1s(input_target input_s)
  ```

  Source: [SDL_opengl.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2739) · [LMX adapter: image.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21705) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43c3dc492d272370).

  **Further reading:** [DevDocs: glMultiTexCoord1s](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L21724)

  **Call shape [`glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L21724):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1sARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2965) · [LMX adapter: image.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21705) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1adc93321f4cb5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L27101)

  **Call shape [`glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L27101):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2741) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f69447d3395c9b1).

  **Further reading:** [DevDocs: glMultiTexCoord1sv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L27110)

  **Call shape [`glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L27110):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2966) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc3cd4095f13c47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L18473)

  **Call shape [`glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L18473):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1xOES(input_texture input_s)
  ```

  Source: [SDL_opengl_glext.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5590) · [LMX adapter: image.lm2:18466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18466) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0ace90067a32b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L26472)

  **Call shape [`glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L26472):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5591) · [LMX adapter: image.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d45448f265e6b1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L12889)

  **Call shape [`glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L12889):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2bOES(input_texture input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5380) · [LMX adapter: image.lm2:12880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12880) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d01829cfa7a3544).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L26242)

  **Call shape [`glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L26242):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5381) · [LMX adapter: image.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26229) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7b35dcda3587ed9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L13041)

  **Call shape [`glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L13041):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2d(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2743) · [LMX adapter: image.lm2:13028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13028) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01e6b0005f1b8722).

  **Further reading:** [DevDocs: glMultiTexCoord2d](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L13052)

  **Call shape [`glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L13052):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2967) · [LMX adapter: image.lm2:13028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13028) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e52c898afef0e5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L26376)

  **Call shape [`glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L26376):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2745) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a283adfcefa3e924).

  **Further reading:** [DevDocs: glMultiTexCoord2dv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-drawing"></a>
### Drawing a texture

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `angle`, `center` | SDL_RenderTextureRotated angle in clockwise degrees and its center; a null center selects the destination rectangle’s center. |
| `renderer`, `texture`, `sampler` | Renderer, source texture and filtering sampler. |
| `srcrect`, `dstrect`, `x0`, `y0`, `x1`, `y1`, `z` | Source texture rectangle and destination rectangle/depth. |
| `s0`, `t0`, `s1`, `t1` | Bounds of the texture-coordinate region. |
| `flip`, `origin`, `right`, `down` | Rotation and center, flipping, or three points for affine texture placement. |
| `top_height`, `bottom_height`, `left_width`, `right_width`, `scale`, `tileScale`, `u_mode`, `v_mode` | Nine-slice border sizes, scale and per-axis tiling modes. |

- [`image\gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L47143)

  Copy a portion of the texture to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L47143):**

  ```lm2
  image\gpu\sdl\RenderTexture(input_renderer input_texture input_srcrect input_dstrect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTextureRotated
  sa: SDL_RenderTextureTiled

  </details>

  **C implementation:** [SDL_render.c:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4078)

  Source: [SDL_render.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2258) · [LMX adapter: image.lm2:47130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47130) · [SDL_render.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2278) · [LMX adapter: image.lm2:47130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9a15e3a833c66b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderTexture](https://wiki.libsdl.org/SDL3/SDL_RenderTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L47104)

  Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L47104):**

  ```lm2
  image\gpu\sdl\RenderTexture9Grid(input_renderer input_texture input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_dstrect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pixels in the texture are split into a 3x3 grid, using the different
  corner sizes for each corner, and the sides and center making up the
  remaining pixels. The corners are then scaled using `scale` and fit into
  the corners of the destination rectangle. The sides and center are then
  stretched into place to cover the remaining destination rectangle.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTexture
  sa: SDL_RenderTexture9GridTiled

  </details>

  **C implementation:** [SDL_render.c:4552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4552)

  Source: [SDL_render.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2368) · [LMX adapter: image.lm2:47079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47079) · [SDL_render.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2401) · [LMX adapter: image.lm2:47079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd8a33304f1022f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderTexture9Grid](https://wiki.libsdl.org/SDL3/SDL_RenderTexture9Grid) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L47074)

  Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L47074):**

  ```lm2
  image\gpu\sdl\RenderTexture9GridTiled(input_renderer input_texture input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_dstrect input_tileScale)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pixels in the texture are split into a 3x3 grid, using the different
  corner sizes for each corner, and the sides and center making up the
  remaining pixels. The corners are then scaled using `scale` and fit into
  the corners of the destination rectangle. The sides and center are then
  tiled into place to cover the remaining destination rectangle.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_RenderTexture
  sa: SDL_RenderTexture9Grid

  </details>

  **C implementation:** [SDL_render.c:4689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4689)

  Source: [SDL_render.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2403) · [LMX adapter: image.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47046) · [SDL_render.h:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2439) · [LMX adapter: image.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47046)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0819b3e91e9479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderTexture9GridTiled](https://wiki.libsdl.org/SDL3/SDL_RenderTexture9GridTiled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L47169)

  Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L47169):**

  ```lm2
  image\gpu\sdl\RenderTextureAffine(input_renderer input_texture input_srcrect input_origin input_right input_down)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: You may only call this function from the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **C implementation:** [SDL_render.c:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4117)

  Source: [SDL_render.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2311) · [LMX adapter: image.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47148) · [SDL_render.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2337) · [LMX adapter: image.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47148)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ab100cf852d2197).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderTextureAffine](https://wiki.libsdl.org/SDL3/SDL_RenderTextureAffine) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L47196)

  Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L47196):**

  ```lm2
  image\gpu\sdl\RenderTextureRotated(input_renderer input_texture input_srcrect input_dstrect input_angle input_center input_flip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **C implementation:** [SDL_render.c:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4232)

  Source: [SDL_render.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2280) · [LMX adapter: image.lm2:47174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47174) · [SDL_render.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2306) · [LMX adapter: image.lm2:47174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f02acc166f37e90c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderTextureRotated](https://wiki.libsdl.org/SDL3/SDL_RenderTextureRotated) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L47125)

  Tile a portion of the texture to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L47125):**

  ```lm2
  image\gpu\sdl\RenderTextureTiled(input_renderer input_texture input_srcrect input_scale input_dstrect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pixels in `srcrect` will be repeated as many times as needed to
  completely fill `dstrect`.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **C implementation:** [SDL_render.c:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4493)

  Source: [SDL_render.h:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2341) · [LMX adapter: image.lm2:47109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47109) · [SDL_render.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2366) · [LMX adapter: image.lm2:47109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97feda4e31d32c1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenderTextureTiled](https://wiki.libsdl.org/SDL3/SDL_RenderTextureTiled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L46641)

  Set the texture addressing mode used in SDL_RenderGeometry().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L46641):**

  ```lm2
  image\gpu\sdl\SetRenderTextureAddressMode(input_renderer input_u_mode input_v_mode)
  ```

  <a id="worked-capi_7646a9ceda3349c8"></a>
  **LMX example · `SDL_SetRenderTextureAddressMode`**

  Record the answer from `SetRenderTextureAddressMode` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetRenderTextureAddressMode(renderer u_mode v_mode)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_RenderGeometry
  sa: SDL_RenderGeometryRaw
  sa: SDL_GetRenderTextureAddressMode

  </details>

  **C implementation:** [SDL_render.c:5382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5382)

  Source: [SDL_render.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2505) · [LMX adapter: image.lm2:46628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46628) · [SDL_render.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2524) · [LMX adapter: image.lm2:46628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7646a9ceda3349c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetRenderTextureAddressMode](https://wiki.libsdl.org/SDL3/SDL_SetRenderTextureAddressMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42868)

  **Call shape [`glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42868):**

  ```lm2
  image\gpu\sdl\glDrawTextureNV(input_texture input_sampler input_x0 input_y0 input_x1 input_y1 input_z input_s0 input_t0 input_s1 input_t1)
  ```

  Source: [SDL_opengl_glext.h:10168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10168) · [LMX adapter: image.lm2:42843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42843) · [gl.xml:11637](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11637)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a233b32bd1a00728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Texture, mip level and modified region; surface receives a surface for pixel writes. |
| `pixels`, `pitch`, `stride` | Pixel storage and row stride in bytes. Lock returns the address/stride; Update reads the supplied buffer. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | YUV planes and byte stride of each plane; UVplane stores interleaved components. |
| `access`, `layout` | Native-resource access mode and required image layout. |

- [`image\gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L47748)

  Lock a portion of the texture for **write-only** pixel access.

  **Result:** true on success or false if the texture is not valid or was not
  created with `SDL_TEXTUREACCESS_STREAMING`; call SDL_GetError()
  for more information.

  **Call shape [`SDL_LockTexture`](../../docs/core_catalog/bindings/image.lm2#L47748):**

  ```lm2
  image\gpu\sdl\LockTexture(input_texture input_rect input_pixels input_pitch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  As an optimization, the pixels made available for editing don't necessarily
  contain the old texture data. This is a write-only operation, and if you
  need to keep a copy of the texture data you should do that at the
  application level.

  You must use SDL_UnlockTexture() to unlock the pixels and apply any
  changes.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockTextureToSurface
  sa: SDL_UnlockTexture

  </details>

  **C implementation:** [SDL_render.c:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2624)

  Source: [SDL_render.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1396) · [LMX adapter: image.lm2:47731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47731) · [SDL_render.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1426) · [LMX adapter: image.lm2:47731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dfde10da2591cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockTexture](https://wiki.libsdl.org/SDL3/SDL_LockTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L47726)

  Lock a portion of the texture for **write-only** pixel access, and expose it as a SDL surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L47726):**

  ```lm2
  image\gpu\sdl\LockTextureToSurface(input_texture input_rect input_surface)
  ```

  <a id="worked-capi_5f9ba76207d29464"></a>
  **LMX example · `SDL_LockTextureToSurface`**

  Record the answer from `LockTextureToSurface` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\LockTextureToSurface(texture rect surface)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Besides providing an SDL_Surface instead of raw pixel data, this function
  operates like SDL_LockTexture.

  As an optimization, the pixels made available for editing don't necessarily
  contain the old texture data. This is a write-only operation, and if you
  need to keep a copy of the texture data you should do that at the
  application level.

  You must use SDL_UnlockTexture() to unlock the pixels and apply any
  changes.

  The returned surface is freed internally after calling SDL_UnlockTexture()
  or SDL_DestroyTexture(). The caller should not free it.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockTexture
  sa: SDL_UnlockTexture

  </details>

  **C implementation:** [SDL_render.c:2664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2664)

  Source: [SDL_render.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1430) · [LMX adapter: image.lm2:47712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47712) · [SDL_render.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1464) · [LMX adapter: image.lm2:47712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f9ba76207d29464).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockTextureToSurface](https://wiki.libsdl.org/SDL3/SDL_LockTextureToSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L48904)

  Unlock a texture, uploading the changes to video memory, if needed.

  **Call shape [`SDL_UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L48904):**

  ```lm2
  image\gpu\sdl\UnlockTexture(input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **Warning**: Please note that SDL_LockTexture() is intended to be
  write-only; it will not guarantee the previous contents of the texture will
  be provided. You must fully initialize any area of a texture that you lock
  before unlocking it, as the pixels might otherwise be uninitialized memory.

  Which is to say: locking and immediately unlocking a texture can result in
  corrupted textures, depending on the renderer in use.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockTexture

  </details>

  **C implementation:** [SDL_render.c:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2748)

  Source: [SDL_render.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1466) · [LMX adapter: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48893) · [SDL_render.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1485) · [LMX adapter: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48893)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f323dad2575df75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockTexture](https://wiki.libsdl.org/SDL3/SDL_UnlockTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L47707)

  Update a rectangle within a planar NV12 or NV21 texture with new pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L47707):**

  ```lm2
  image\gpu\sdl\UpdateNVTexture(input_texture input_rect input_Yplane input_Ypitch input_UVplane input_UVpitch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use SDL_UpdateTexture() as long as your pixel data is a contiguous
  block of NV12/21 planes in the proper order, but this function is available
  if your pixel data is not contiguous.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UpdateTexture
  sa: SDL_UpdateYUVTexture

  </details>

  **C implementation:** [SDL_render.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2536)

  Source: [SDL_render.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1365) · [LMX adapter: image.lm2:47690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47690) · [SDL_render.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1391) · [LMX adapter: image.lm2:47690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47690)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ffcb8b6d028dc3be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateNVTexture](https://wiki.libsdl.org/SDL3/SDL_UpdateNVTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L47659)

  Update the given texture rectangle with new pixel data.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L47659):**

  ```lm2
  image\gpu\sdl\UpdateTexture(input_texture input_rect input_pixels input_pitch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pixel data must be in the pixel format of the texture, which can be
  queried using the SDL_PROP_TEXTURE_FORMAT_NUMBER property.

  This is a fairly slow function, intended for use with static textures that
  do not change often.

  If the texture is intended to be updated often, it is preferred to create
  the texture as streaming and use the locking functions referenced below.
  While this function will work with streaming textures, for optimization
  reasons you may not get the pixels back if you lock the texture afterward.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockTexture
  sa: SDL_UnlockTexture
  sa: SDL_UpdateNVTexture
  sa: SDL_UpdateYUVTexture

  </details>

  **C implementation:** [SDL_render.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2321)

  Source: [SDL_render.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1295) · [LMX adapter: image.lm2:47645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47645) · [SDL_render.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1327) · [LMX adapter: image.lm2:47645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47645)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50958ef997950b97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateTexture](https://wiki.libsdl.org/SDL3/SDL_UpdateTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L47685)

  Update a rectangle within a planar YV12 or IYUV texture with new pixel data.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L47685):**

  ```lm2
  image\gpu\sdl\UpdateYUVTexture(input_texture input_rect input_Yplane input_Ypitch input_Uplane input_Upitch input_Vplane input_Vpitch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use SDL_UpdateTexture() as long as your pixel data is a contiguous
  block of Y and U/V planes in the proper order, but this function is
  available if your pixel data is not contiguous.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UpdateNVTexture
  sa: SDL_UpdateTexture

  </details>

  **C implementation:** [SDL_render.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2469)

  Source: [SDL_render.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1329) · [LMX adapter: image.lm2:47664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47664) · [SDL_render.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1359) · [LMX adapter: image.lm2:47664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47664)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6871d052e77aedeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateYUVTexture](https://wiki.libsdl.org/SDL3/SDL_UpdateYUVTexture) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37221)

  **Call shape [`glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37221):**

  ```lm2
  image\gpu\sdl\glMapTexture2DINTEL(input_texture input_level input_access input_stride input_layout)
  ```

  Source: [SDL_opengl_glext.h:9590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9590) · [LMX adapter: image.lm2:37208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37208) · [gl.xml:17670](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17670)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6eaeaa8cfb846d53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-settings"></a>
### Color, sampling and environment settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `r`, `g`, `b`, `alpha` | Texture color-modulation factors. |
| `blendMode`, `scaleMode`, `scale_mode` | Blend/scale mode or selected face/texture-environment mode. |
| `n`, `palette`, `points`, `text` | Texture count and priorities, color/control-point table or texture debug name. |

- [`image\gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46623)

  Set default scale mode for new textures for given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46623):**

  ```lm2
  image\gpu\sdl\SetDefaultTextureScaleMode(input_renderer input_scale_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a renderer is created, scale_mode defaults to SDL_SCALEMODE_LINEAR.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_GetDefaultTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:6065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6065)

  Source: [SDL_render.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2886) · [LMX adapter: image.lm2:46614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46614) · [SDL_render.h:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2902) · [LMX adapter: image.lm2:46614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73de293b42ea9191).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetDefaultTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_SetDefaultTextureScaleMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L46068)

  Sets an arbitrary string constant to label a texture.

  **Call shape [`SDL_SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L46068):**

  ```lm2
  image\gpu\sdl\SetGPUTextureName(input_device input_texture input_text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should use SDL_PROP_GPU_TEXTURE_CREATE_NAME_STRING with
  SDL_CreateGPUTexture instead of this function to avoid thread safety
  issues.

  threadsafety: This function is not thread safe, you must make sure the
  texture is not simultaneously used by any other thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUTexture

  </details>

  **C implementation:** [SDL_gpu.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1454)

  Source: [SDL_gpu.h:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2961) · [LMX adapter: image.lm2:46059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46059) · [SDL_gpu.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2979) · [LMX adapter: image.lm2:46059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1ffa5bbbcfc3053).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPUTextureName](https://wiki.libsdl.org/SDL3/SDL_SetGPUTextureName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47516)

  Set an additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47516):**

  ```lm2
  image\gpu\sdl\SetTextureAlphaMod(input_texture input_alpha)
  ```

  <a id="worked-capi_255fc04d8077bb72"></a>
  **LMX example · `SDL_SetTextureAlphaMod`**

  Record the answer from `SetTextureAlphaMod` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetTextureAlphaMod(texture alpha)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  When this texture is rendered, during the copy operation the source alpha
  value is modulated by this alpha value according to the following formula:

  `srcA = srcA * (alpha / 255)`

  Alpha modulation is not always supported by the renderer; it will return
  false if alpha modulation is not supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureAlphaMod
  sa: SDL_SetTextureAlphaModFloat
  sa: SDL_SetTextureColorMod

  </details>

  **C implementation:** [SDL_render.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2102)

  Source: [SDL_render.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1133) · [LMX adapter: image.lm2:47507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47507) · [SDL_render.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1157) · [LMX adapter: image.lm2:47507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_255fc04d8077bb72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextureAlphaMod](https://wiki.libsdl.org/SDL3/SDL_SetTextureAlphaMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47548)

  Set an additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47548):**

  ```lm2
  image\gpu\sdl\SetTextureAlphaModFloat(input_texture input_alpha)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When this texture is rendered, during the copy operation the source alpha
  value is modulated by this alpha value according to the following formula:

  `srcA = srcA * alpha`

  Alpha modulation is not always supported by the renderer; it will return
  false if alpha modulation is not supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureAlphaModFloat
  sa: SDL_SetTextureAlphaMod
  sa: SDL_SetTextureColorModFloat

  </details>

  **C implementation:** [SDL_render.c:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2109)

  Source: [SDL_render.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1159) · [LMX adapter: image.lm2:47539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47539) · [SDL_render.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1183) · [LMX adapter: image.lm2:47539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_803a2dbf4618f3a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextureAlphaModFloat](https://wiki.libsdl.org/SDL3/SDL_SetTextureAlphaModFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47488)

  Set the blend mode for a texture, used by SDL_RenderTexture().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47488):**

  ```lm2
  image\gpu\sdl\SetTextureBlendMode(input_texture input_blendMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This blend mode is used for any drawing that involves this texture.

  If the blend mode is not supported, the closest supported mode is chosen
  and this function returns false.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureBlendMode
  sa: SDL_SetRenderDrawBlendMode

  </details>

  **C implementation:** [SDL_render.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2151)

  Source: [SDL_render.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1221) · [LMX adapter: image.lm2:47479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47479) · [SDL_render.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1241) · [LMX adapter: image.lm2:47479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47479)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e15f8ea04ba47e57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextureBlendMode](https://wiki.libsdl.org/SDL3/SDL_SetTextureBlendMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47534)

  Set an additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47534):**

  ```lm2
  image\gpu\sdl\SetTextureColorMod(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When this texture is rendered, during the copy operation each source color
  channel is modulated by the appropriate color value according to the
  following formula:

  `srcC = srcC * (color / 255)`

  Color modulation is not always supported by the renderer; it will return
  false if color modulation is not supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureColorMod
  sa: SDL_SetTextureAlphaMod
  sa: SDL_SetTextureColorModFloat

  </details>

  **C implementation:** [SDL_render.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2021)

  Source: [SDL_render.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1033) · [LMX adapter: image.lm2:47521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47521) · [SDL_render.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1060) · [LMX adapter: image.lm2:47521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5376899b42fc693c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextureColorMod](https://wiki.libsdl.org/SDL3/SDL_SetTextureColorMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47566)

  Set an additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47566):**

  ```lm2
  image\gpu\sdl\SetTextureColorModFloat(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When this texture is rendered, during the copy operation each source color
  channel is modulated by the appropriate color value according to the
  following formula:

  `srcC = srcC * color`

  Color modulation is not always supported by the renderer; it will return
  false if color modulation is not supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureColorModFloat
  sa: SDL_SetTextureAlphaModFloat
  sa: SDL_SetTextureColorMod

  </details>

  **C implementation:** [SDL_render.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2030)

  Source: [SDL_render.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1063) · [LMX adapter: image.lm2:47553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47553) · [SDL_render.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1090) · [LMX adapter: image.lm2:47553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa42955623817226).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextureColorModFloat](https://wiki.libsdl.org/SDL3/SDL_SetTextureColorModFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L47594)

  Set the palette used by a texture.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L47594):**

  ```lm2
  image\gpu\sdl\SetTexturePalette(input_texture input_palette)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Setting the palette keeps an internal reference to the palette, which can
  be safely destroyed afterwards.

  A single palette can be shared with many textures.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_CreatePalette
  sa: SDL_GetTexturePalette

  </details>

  **C implementation:** [SDL_render.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1942)

  Source: [SDL_render.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-996) · [LMX adapter: image.lm2:47585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47585) · [SDL_render.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1016) · [LMX adapter: image.lm2:47585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47585)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ce660aa52236fa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTexturePalette](https://wiki.libsdl.org/SDL3/SDL_SetTexturePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47502)

  Set the scale mode used for texture scale operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47502):**

  ```lm2
  image\gpu\sdl\SetTextureScaleMode(input_texture input_scaleMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default texture scale mode is SDL_SCALEMODE_LINEAR.

  If the scale mode is not supported, the closest supported mode is chosen.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:2186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2186)

  Source: [SDL_render.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1259) · [LMX adapter: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47493) · [SDL_render.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1277) · [LMX adapter: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47493)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a94df8c6ad2e0cd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_SetTextureScaleMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L23162)

  **Call shape [`glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L23162):**

  ```lm2
  image\gpu\sdl\glDetailTexFuncSGIS(input_target input_n input_points)
  ```

  Source: [SDL_opengl_glext.h:12374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12374) · [LMX adapter: image.lm2:23153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23153) · [gl.xml:11066](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11066)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1665f86525715b0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L14866)

  **Call shape [`glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L14866):**

  ```lm2
  image\gpu\sdl\glExtTexObjectStateOverrideiQCOM(input_target input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3863) · [LMX adapter: image.lm2:14857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3e5786d56c81afb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13856)

  **Call shape [`glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13856):**

  ```lm2
  image\gpu\sdl\glMultiTexBufferEXT(input_texunit input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_6cce9c0c99addc1d"></a>
  **LMX example · `glMultiTexBufferEXT`**

  Count calls to `glMultiTexBufferEXT` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glMultiTexBufferEXT(texunit target internalformat buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7490) · [LMX adapter: image.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13845) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cce9c0c99addc1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-state"></a>
### Texture state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `mode` | Texture to inspect or prepare mipmaps for, and the selected preparation mode. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L4882)

  **Call shape [`glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L4882):**

  ```lm2
  image\gpu\sdl\glApplyTextureEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:8035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8035) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:7326](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_312bafccaf79e76e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L9401)

  **Call shape [`glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L9401):**

  ```lm2
  image\gpu\sdl\glIsTexture(input_texture)
  ```

  <a id="worked-capi_243084fa425571c5"></a>
  **LMX example · `glIsTexture`**

  Collect the inputs of `glIsTexture` in one method description.

  ```lm2
  ReadGlIsTexture:
      image\gpu\sdl\GLuint: texture
      return: image\gpu\sdl\GLAPI_GLboolean_GLAPIENTRY
      run:
          return: image\gpu\sdl\glIsTexture(texture)
  ```

  Calling `run` yields a `GLAPI_GLboolean_GLAPIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1360) · [LMX adapter: image.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9396) · [glIsTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_243084fa425571c5).

  **Further reading:** [DevDocs: glIsTexture](https://devdocs.io/opengl~4/glistexture.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L9392)

  **Call shape [`glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L9392):**

  ```lm2
  image\gpu\sdl\glIsTextureEXT(input_texture)
  ```

  Source: [SDL_opengl_glext.h:8864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8864) · [LMX adapter: image.lm2:9387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9387) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0977986f859a7b11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src1`, `src2`, `output` | Two preceding frames in chronological order and the output-frame texture. All three textures share dimensions/format; the base mip level is used. |
| `scaleFactor` | Prediction time beyond src2 measured in src1→src2 intervals: 1.0 advances one interval, 0.5 half an interval. The value must be nonzero. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L43566)

  **Call shape [`glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L43566):**

  ```lm2
  image\gpu\sdl\glExtrapolateTex2DQCOM(input_src1 input_src2 input_output input_scaleFactor)
  ```

  <a id="worked-capi_eec9a79225fb4d8f"></a>
  **LMX example · `glExtrapolateTex2DQCOM`**

  Count calls to `glExtrapolateTex2DQCOM` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glExtrapolateTex2DQCOM(src1 src2 output scaleFactor)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengles2_gl2ext.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3887) · [LMX adapter: image.lm2:43555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43555) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eec9a79225fb4d8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
