# Textures, images and samplers — 1

Textures, images and samplers — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-textures"></a>
## Textures, images and samplers

A texture describes image dimensions and format; a sampler controls reading, filtering and boundary handling. Allocate storage, upload pixels, configure the required mip levels and bind the resource to its consuming stage.

One texture row containing two RGBA8 pixels. The upload also supplies the dimensions and format of these bytes.

```lmx
TextureRow:
    width :size_t 2, height :size_t 1
    pixel :[2][4]u8 [[255 0 0 255] [0 0 255 255]]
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

- [`image.gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L43625)

  Binds storage textures as readonly for use on the compute pipeline.

  **Call shape [`SDL_BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L43625):**

  ```lm2
  image.gpu\sdl\BindGPUComputeStorageTextures(input_compute_pass input_first_slot input_storage_textures input_num_bindings)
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

  Source: [SDL_gpu.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3750) · [LMX adapter: image.lm2:43614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43614) · [SDL_gpu.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3771) · [LMX adapter: image.lm2:43614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb0c5c340d72f4f).

  <a id="reading-method-capi_0eb0c5c340d72f4f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L44288)

  Binds storage textures for use on the fragment shader.

  **Call shape [`SDL_BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L44288):**

  ```lm2
  image.gpu\sdl\BindGPUFragmentStorageTextures(input_render_pass input_first_slot input_storage_textures input_num_bindings)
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

  Source: [SDL_gpu.h:3496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3496) · [LMX adapter: image.lm2:44277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44277) · [SDL_gpu.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3517) · [LMX adapter: image.lm2:44277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c305879950c51cd0).

  <a id="reading-method-capi_c305879950c51cd0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L44297)

  Binds storage textures for use on the vertex shader.

  **Call shape [`SDL_BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L44297):**

  ```lm2
  image.gpu\sdl\BindGPUVertexStorageTextures(input_render_pass input_first_slot input_storage_textures input_num_bindings)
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

  Source: [SDL_gpu.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3417) · [LMX adapter: image.lm2:44277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44277) · [SDL_gpu.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3438) · [LMX adapter: image.lm2:44277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2137fa44c235cf0d).

  <a id="reading-method-capi_2137fa44c235cf0d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L43143)

  Calculate the size in bytes of a texture format with dimensions.

  **Result:** the size of a texture with this format and dimensions.

  **Call shape [`SDL_CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L43143):**

  ```lm2
  image.gpu\sdl\CalculateGPUTextureFormatSize(input_format input_width input_height input_depth_or_layer_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3561)

  Source: [SDL_gpu.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4558) · [LMX adapter: image.lm2:43132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43132) · [SDL_gpu.h:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4569) · [LMX adapter: image.lm2:43132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf52f593d6091eb0).

  <a id="reading-method-capi_cf52f593d6091eb0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L44159)

  Creates a sampler object to be used when binding textures in a graphics workflow.

  **Result:** a sampler object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L44159):**

  ```lm2
  image.gpu\sdl\CreateGPUSampler(input_device input_createinfo)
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

  Source: [SDL_gpu.h:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2678) · [LMX adapter: image.lm2:44150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44150) · [SDL_gpu.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2699) · [LMX adapter: image.lm2:44150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70b1df156e2973e2).

  <a id="reading-method-capi_70b1df156e2973e2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L44187)

  Creates a texture object to be used in graphics or compute workflows.

  **Result:** a texture object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L44187):**

  ```lm2
  image.gpu\sdl\CreateGPUTexture(input_device input_createinfo)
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

  Source: [SDL_gpu.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2784) · [LMX adapter: image.lm2:44178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44178) · [SDL_gpu.h:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2842) · [LMX adapter: image.lm2:44178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7389b27eed36f6b).

  <a id="reading-method-capi_a7389b27eed36f6b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L44476)

  Create a texture for a rendering context.

  **Result:** the created texture or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L44476):**

  ```lm2
  image.gpu\sdl\CreateTexture(input_renderer input_format input_access input_w input_h)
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

  Source: [SDL_render.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-625) · [LMX adapter: image.lm2:44462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44462) · [SDL_render.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-648) · [LMX adapter: image.lm2:44462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44462)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc04cca72ce38824).

  <a id="reading-method-capi_fc04cca72ce38824"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L44834)

  Create a texture from an existing surface.

  **Result:** the created texture or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L44834):**

  ```lm2
  image.gpu\sdl\CreateTextureFromSurface(input_renderer input_surface)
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

  Source: [SDL_render.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-650) · [LMX adapter: image.lm2:44825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44825) · [SDL_render.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-676) · [LMX adapter: image.lm2:44825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44825)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f49952e9350e19c1).

  <a id="reading-method-capi_f49952e9350e19c1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L44490)

  Create a texture for a rendering context with the specified properties.

  **Result:** the created texture or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L44490):**

  ```lm2
  image.gpu\sdl\CreateTextureWithProperties(input_renderer input_props)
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

  Source: [SDL_render.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-678) · [LMX adapter: image.lm2:44481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44481) · [SDL_render.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-804) · [LMX adapter: image.lm2:44481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2aff21b5209ff48).

  <a id="reading-method-capi_a2aff21b5209ff48"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L46716)

  Destroy the specified texture.

  **Call shape [`SDL_DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L46716):**

  ```lm2
  image.gpu\sdl\DestroyTexture(input_texture)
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

  Source: [SDL_render.h:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2623) · [LMX adapter: image.lm2:46711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46711) · [SDL_render.h:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2638) · [LMX adapter: image.lm2:46711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46711)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4713026c2896f336).

  <a id="reading-method-capi_4713026c2896f336"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L10010)

  Obtains the texel block size for a texture format.

  **Result:** the texel block size of the texture format.

  **Call shape [`SDL_GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L10010):**

  ```lm2
  image.gpu\sdl\GPUTextureFormatTexelBlockSize(input_format)
  ```

  <a id="worked-capi_01dc87e22e99ad90"></a>
  **LMX example · `SDL_GPUTextureFormatTexelBlockSize`**

  Collect the inputs of `GPUTextureFormatTexelBlockSize` in one method description.

  ```lm2
  ReadGPUTextureFormatTexelBlockSize:
      format :image.gpu\sdl\SDL_GPUTextureFormat
      return: image.gpu\sdl\Uint32
      run:
          return: image.gpu\sdl\GPUTextureFormatTexelBlockSize(format)
  ```

  Calling `run` yields a `Uint32` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_UploadToGPUTexture

  </details>

  **C implementation:** [SDL_gpu.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-799)

  Source: [SDL_gpu.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4512) · [LMX adapter: image.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10003) · [SDL_gpu.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4522) · [LMX adapter: image.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10003)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01dc87e22e99ad90).

  <a id="reading-method-capi_01dc87e22e99ad90"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L43799)

  Determines whether a texture format is supported for a given type and usage.

  **Result:** whether the texture format is supported for this type and usage.

  **Call shape [`SDL_GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L43799):**

  ```lm2
  image.gpu\sdl\GPUTextureSupportsFormat(input_device input_format input_type input_usage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-922)

  Source: [SDL_gpu.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4525) · [LMX adapter: image.lm2:43786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43786) · [SDL_gpu.h:4537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4537) · [LMX adapter: image.lm2:43786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a71501990d815d40).

  <a id="reading-method-capi_a71501990d815d40"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L43781)

  Determines if a sample count for a texture format is supported.

  **Result:** whether the sample count is supported for this texture format.

  **Call shape [`SDL_GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L43781):**

  ```lm2
  image.gpu\sdl\GPUTextureSupportsSampleCount(input_device input_format input_sample_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-948)

  Source: [SDL_gpu.h:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4543) · [LMX adapter: image.lm2:43770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43770) · [SDL_gpu.h:4553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4553) · [LMX adapter: image.lm2:43770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_248aadf46fd133fa).

  <a id="reading-method-capi_248aadf46fd133fa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43495)

  Generates mipmaps for the given texture.

  **Call shape [`SDL_GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43495):**

  ```lm2
  image.gpu\sdl\GenerateMipmapsForGPUTexture(input_command_buffer input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must not be called inside of any pass.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3086)

  Source: [SDL_gpu.h:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4056) · [LMX adapter: image.lm2:43488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43488) · [SDL_gpu.h:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4066) · [LMX adapter: image.lm2:43488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1575e2d5a6e96417).

  <a id="reading-method-capi_1575e2d5a6e96417"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L10044)

  Get the GPU texture format corresponding to an SDL pixel format.

  **Result:** the corresponding GPU texture format, or
  SDL_GPU_TEXTUREFORMAT_INVALID if there is no corresponding GPU
  texture format.

  **Call shape [`SDL_GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L10044):**

  ```lm2
  image.gpu\sdl\GetGPUTextureFormatFromPixelFormat(input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_gpu.c:3610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3610)

  Source: [SDL_gpu.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4586) · [LMX adapter: image.lm2:10036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10036) · [SDL_gpu.h:4596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4596) · [LMX adapter: image.lm2:10036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-10036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09d6249f337e0be2).

  <a id="reading-method-capi_09d6249f337e0be2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L9999)

  Get the SDL pixel format corresponding to a GPU texture format.

  **Result:** the corresponding pixel format, or SDL_PIXELFORMAT_UNKNOWN if
  there is no corresponding pixel format.

  **Call shape [`SDL_GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L9999):**

  ```lm2
  image.gpu\sdl\GetPixelFormatFromGPUTextureFormat(input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_gpu.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3574)

  Source: [SDL_gpu.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4575) · [LMX adapter: image.lm2:9992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9992) · [SDL_gpu.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4584) · [LMX adapter: image.lm2:9992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e43c289f2ddb18f).

  <a id="reading-method-capi_4e43c289f2ddb18f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L45611)

  Get the size of a texture, as floating point values.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L45611):**

  ```lm2
  image.gpu\sdl\GetTextureSize(input_texture input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1922)

  Source: [SDL_render.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-979) · [LMX adapter: image.lm2:45599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45599) · [SDL_render.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-994) · [LMX adapter: image.lm2:45599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4c6156440a42007).

  <a id="reading-method-capi_e4c6156440a42007"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L43918)

  Frees the given sampler as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L43918):**

  ```lm2
  image.gpu\sdl\ReleaseGPUSampler(input_device input_sampler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the sampler after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1552)

  Source: [SDL_gpu.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3067) · [LMX adapter: image.lm2:43911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43911) · [SDL_gpu.h:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3077) · [LMX adapter: image.lm2:43911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_894a9c3a42e2e806).

  <a id="reading-method-capi_894a9c3a42e2e806"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43942)

  Frees the given texture as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43942):**

  ```lm2
  image.gpu\sdl\ReleaseGPUTexture(input_device input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the texture after calling this function.

  Disposal

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1537)

  Source: [SDL_gpu.c:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1535) · [SDL_gpu.h:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3053) · [LMX adapter: image.lm2:43935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c44d4ade1fc15cd6).

  <a id="reading-method-capi_c44d4ade1fc15cd6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6350)

  **Call shape [`glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6350):**

  ```lm2
  image.gpu\sdl\glBindTexGenParameterEXT(input_unit input_coord input_value)
  ```

  Source: [SDL_opengl_glext.h:9313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9313) · [LMX adapter: image.lm2:6343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0be2b8d81640ba4b).

  <a id="reading-method-capi_0be2b8d81640ba4b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L28675)

  **Call shape [`glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L28675):**

  ```lm2
  image.gpu\sdl\glClearPixelLocalStorageuiEXT(input_offset input_n input_values)
  ```

  Source: [SDL_opengles2_gl2ext.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2000) · [LMX adapter: image.lm2:28667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28667) · [gl.xml:8644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67b2f3c39170e374).

  <a id="reading-method-capi_67b2f3c39170e374"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L29074)

  **Call shape [`glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L29074):**

  ```lm2
  image.gpu\sdl\glCreateSamplers(input_n input_samplers)
  ```

  Source: [SDL_opengl_glext.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3108) · [LMX adapter: image.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29067) · [glCreateSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07cdab6bb5fdb56f).

  <a id="reading-method-capi_07cdab6bb5fdb56f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L21801)

  **Call shape [`glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L21801):**

  ```lm2
  image.gpu\sdl\glCreateTextures(input_target input_n input_textures)
  ```

  Source: [SDL_opengl_glext.h:3061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3061) · [LMX adapter: image.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21792) · [glCreateTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98bf89c91abc3c3a).

  <a id="reading-method-capi_98bf89c91abc3c3a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L29278)

  **Call shape [`glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L29278):**

  ```lm2
  image.gpu\sdl\glDeleteSamplers(input_count input_samplers)
  ```

  Source: [SDL_opengl_glext.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1871) · [LMX adapter: image.lm2:29271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29271) · [glDeleteSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d81cb6cf729cb57).

  <a id="reading-method-capi_6d81cb6cf729cb57"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L29534)

  **Call shape [`glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L29534):**

  ```lm2
  image.gpu\sdl\glDeleteTextures(input_n input_textures)
  ```

  Source: [SDL_opengl.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1348) · [LMX adapter: image.lm2:29527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29527) · [glDeleteTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fefc43f93a8f3915).

  <a id="reading-method-capi_fefc43f93a8f3915"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29523)

  **Call shape [`glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29523):**

  ```lm2
  image.gpu\sdl\glDeleteTexturesEXT(input_n input_textures)
  ```

  Source: [SDL_opengl_glext.h:8862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8862) · [LMX adapter: image.lm2:29516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29516) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6105a148717ae962).

  <a id="reading-method-capi_6105a148717ae962"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L29931)

  **Call shape [`glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L29931):**

  ```lm2
  image.gpu\sdl\glDrawVkImageNV(input_vkImage input_sampler input_x0 input_y0 input_x1 input_y1 input_z input_s0 input_t0 input_s1 input_t1)
  ```

  Source: [SDL_opengl_glext.h:10181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10181) · [LMX adapter: image.lm2:29914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29914) · [gl.xml:29696](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29696)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fb31627569a842d).

  <a id="reading-method-capi_0fb31627569a842d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L12786)

  **Call shape [`glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L12786):**

  ```lm2
  image.gpu\sdl\glEGLImageTargetTexStorageEXT(input_target input_image input_attrib_list)
  ```

  Source: [SDL_opengl_glext.h:6781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6781) · [LMX adapter: image.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12777) · [gl.xml:11712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7435980c456266c3).

  <a id="reading-method-capi_7435980c456266c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L30379)

  **Call shape [`glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L30379):**

  ```lm2
  image.gpu\sdl\glEGLImageTargetTextureStorageEXT(input_texture input_image input_attrib_list)
  ```

  Source: [SDL_opengl_glext.h:6782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6782) · [LMX adapter: image.lm2:30370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30370) · [gl.xml:11723](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5e962da3be223c1).

  <a id="reading-method-capi_c5e962da3be223c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L28807)

  **Call shape [`glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L28807):**

  ```lm2
  image.gpu\sdl\glGenSamplers(input_count input_samplers)
  ```

  Source: [SDL_opengl_glext.h:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1870) · [LMX adapter: image.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28800) · [glGenSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71be12a55a61694d).

  <a id="reading-method-capi_71be12a55a61694d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L29125)

  1.1 functions

  **Call shape [`glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L29125):**

  ```lm2
  image.gpu\sdl\glGenTextures(input_n input_textures)
  ```

  Source: [SDL_opengl.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1344) · [LMX adapter: image.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29117) · [SDL_opengl.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1346) · [LMX adapter: image.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71256dd0536e17be).

  <a id="reading-method-capi_71256dd0536e17be"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29113)

  **Call shape [`glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29113):**

  ```lm2
  image.gpu\sdl\glGenTexturesEXT(input_n input_textures)
  ```

  Source: [SDL_opengl_glext.h:8863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8863) · [LMX adapter: image.lm2:29106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29106) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7506c53cad75054a).

  <a id="reading-method-capi_7506c53cad75054a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L6230)

  **Call shape [`glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L6230):**

  ```lm2
  image.gpu\sdl\glGenerateMipmap(input_target)
  ```

  Source: [SDL_opengl_glext.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1576) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6201) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc4ce44b5c17e05).

  <a id="reading-method-capi_afc4ce44b5c17e05"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L6237)

  **Call shape [`glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L6237):**

  ```lm2
  image.gpu\sdl\glGenerateMipmapEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7792) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6201) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_254c25d22e1a671c).

  <a id="reading-method-capi_254c25d22e1a671c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L6329)

  **Call shape [`glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L6329):**

  ```lm2
  image.gpu\sdl\glGenerateMultiTexMipmapEXT(input_texunit input_target)
  ```

  Source: [SDL_opengl_glext.h:7541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7541) · [LMX adapter: image.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6323) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62bc04440816d153).

  <a id="reading-method-capi_62bc04440816d153"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L9750)

  **Call shape [`glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L9750):**

  ```lm2
  image.gpu\sdl\glGenerateTextureMipmap(input_texture)
  ```

  Source: [SDL_opengl_glext.h:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3084) · [LMX adapter: image.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9740) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1df3c1fa8dd104e3).

  <a id="reading-method-capi_1df3c1fa8dd104e3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L30673)

  **Call shape [`glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L30673):**

  ```lm2
  image.gpu\sdl\glGenerateTextureMipmapEXT(input_texture input_target)
  ```

  Source: [SDL_opengl_glext.h:7540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7540) · [LMX adapter: image.lm2:30666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30666) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe0c3580b50b3b01).

  <a id="reading-method-capi_fe0c3580b50b3b01"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13418)

  **Call shape [`glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13418):**

  ```lm2
  image.gpu\sdl\glGetMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7406) · [LMX adapter: image.lm2:13409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13409) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aa965bb5679018c).

  <a id="reading-method-capi_4aa965bb5679018c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13445)

  **Call shape [`glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13445):**

  ```lm2
  image.gpu\sdl\glGetMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7407) · [LMX adapter: image.lm2:13436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13436) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e89ca5431150506e).

  <a id="reading-method-capi_e89ca5431150506e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13516)

  **Call shape [`glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13516):**

  ```lm2
  image.gpu\sdl\glGetMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7408) · [LMX adapter: image.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13507) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e912576c7aa01d9).

  <a id="reading-method-capi_9e912576c7aa01d9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L16292)

  **Call shape [`glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L16292):**

  ```lm2
  image.gpu\sdl\glGetPathTexGenfvNV(input_texCoordSet input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11109) · [LMX adapter: image.lm2:16284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16284) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40b0c33d9d66ffcf).

  <a id="reading-method-capi_40b0c33d9d66ffcf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L16704)

  **Call shape [`glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L16704):**

  ```lm2
  image.gpu\sdl\glGetPathTexGenivNV(input_texCoordSet input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11108) · [LMX adapter: image.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16696) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f051677cdda246e7).

  <a id="reading-method-capi_f051677cdda246e7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L24717)

  **Call shape [`glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L24717):**

  ```lm2
  image.gpu\sdl\glGetPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12442) · [LMX adapter: image.lm2:24704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35d20f6557d55b92).

  <a id="reading-method-capi_35d20f6557d55b92"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L24769)

  **Call shape [`glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L24769):**

  ```lm2
  image.gpu\sdl\glGetPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12441) · [LMX adapter: image.lm2:24762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce1f2b14eaf4785e).

  <a id="reading-method-capi_ce1f2b14eaf4785e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L15921)

  **Call shape [`glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L15921):**

  ```lm2
  image.gpu\sdl\glGetTexGendv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1293) · [LMX adapter: image.lm2:15912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15912) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b42acc54db967f2).

  <a id="reading-method-capi_9b42acc54db967f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16046)

  **Call shape [`glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16046):**

  ```lm2
  image.gpu\sdl\glGetTexGenfv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1294) · [LMX adapter: image.lm2:16037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16037) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2086f44c05f5e607).

  <a id="reading-method-capi_2086f44c05f5e607"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L16342)

  **Call shape [`glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L16342):**

  ```lm2
  image.gpu\sdl\glGetTexGeniv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1295) · [LMX adapter: image.lm2:16333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16333) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f946666538de0df).

  <a id="reading-method-capi_1f946666538de0df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L15951)

  **Call shape [`glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L15951):**

  ```lm2
  image.gpu\sdl\glGetTexGenxvOES(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5580) · [LMX adapter: image.lm2:15943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15943) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6121fc50f25cd006).

  <a id="reading-method-capi_6121fc50f25cd006"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43537)

  Blits from a source texture region to a destination texture region.

  **Call shape [`SDL_BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43537):**

  ```lm2
  image.gpu\sdl\BlitGPUTexture(input_command_buffer input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must not be called inside of any pass.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3128)

  Source: [SDL_gpu.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4070) · [LMX adapter: image.lm2:43530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43530) · [SDL_gpu.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4080) · [LMX adapter: image.lm2:43530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43530)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54b4462628a1d9d).

  <a id="reading-method-capi_b54b4462628a1d9d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L43718)

  Performs a texture-to-texture copy.

  **Call shape [`SDL_CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L43718):**

  ```lm2
  image.gpu\sdl\CopyGPUTextureToTexture(input_copy_pass input_source input_destination input_w input_h input_d input_cycle)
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

  Source: [SDL_gpu.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3959) · [LMX adapter: image.lm2:43703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43703) · [SDL_gpu.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3980) · [LMX adapter: image.lm2:43703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7042fc52024bb75d).

  <a id="reading-method-capi_7042fc52024bb75d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43733)

  Copies data from a texture to a transfer buffer on the GPU timeline.

  **Call shape [`SDL_DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43733):**

  ```lm2
  image.gpu\sdl\DownloadFromGPUTexture(input_copy_pass input_source input_destination)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This data is not guaranteed to be copied until the command buffer fence is
  signaled.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2994)

  Source: [SDL_gpu.h:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4011) · [LMX adapter: image.lm2:43723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43723) · [SDL_gpu.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4024) · [LMX adapter: image.lm2:43723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81af38891150bbb7).

  <a id="reading-method-capi_81af38891150bbb7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L44820)

  Get default texture scale mode of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L44820):**

  ```lm2
  image.gpu\sdl\GetDefaultTextureScaleMode(input_renderer input_scale_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetDefaultTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6074)

  Source: [SDL_render.h:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2904) · [LMX adapter: image.lm2:44810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44810) · [SDL_render.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2920) · [LMX adapter: image.lm2:44810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_652ce6d64235ab13).

  <a id="reading-method-capi_652ce6d64235ab13"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L44866)

  Get the texture addressing mode used in SDL_RenderGeometry().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L44866):**

  ```lm2
  image.gpu\sdl\GetRenderTextureAddressMode(input_renderer input_u_mode input_v_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetRenderTextureAddressMode

  </details>

  **C implementation:** [SDL_render.c:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5391)

  Source: [SDL_render.h:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2526) · [LMX adapter: image.lm2:44854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44854) · [SDL_render.h:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2545) · [LMX adapter: image.lm2:44854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c5d9e188dfb5b65).

  <a id="reading-method-capi_7c5d9e188dfb5b65"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L45456)

  Get the additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L45456):**

  ```lm2
  image.gpu\sdl\GetTextureAlphaMod(input_texture input_alpha)
  ```

  <a id="worked-capi_98c0bf7c4533597b"></a>
  **LMX example · `SDL_GetTextureAlphaMod`**

  Record the answer from `GetTextureAlphaMod` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\GetTextureAlphaMod(texture alpha)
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

  Source: [SDL_render.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1185) · [LMX adapter: image.lm2:45447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45447) · [SDL_render.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1201) · [LMX adapter: image.lm2:45447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98c0bf7c4533597b).

  <a id="reading-method-capi_98c0bf7c4533597b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L45594)

  Get the additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L45594):**

  ```lm2
  image.gpu\sdl\GetTextureAlphaModFloat(input_texture input_alpha)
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

  Source: [SDL_render.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1203) · [LMX adapter: image.lm2:45585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45585) · [SDL_render.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1219) · [LMX adapter: image.lm2:45585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45585)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812f48d69ec9958a).

  <a id="reading-method-capi_812f48d69ec9958a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L45414)

  Get the blend mode used for texture copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L45414):**

  ```lm2
  image.gpu\sdl\GetTextureBlendMode(input_texture input_blendMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextureBlendMode

  </details>

  **C implementation:** [SDL_render.c:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2172)

  Source: [SDL_render.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1243) · [LMX adapter: image.lm2:45405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45405) · [SDL_render.h:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1257) · [LMX adapter: image.lm2:45405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80cce0bf8fd2aaad).

  <a id="reading-method-capi_80cce0bf8fd2aaad"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L45472)

  Get the additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L45472):**

  ```lm2
  image.gpu\sdl\GetTextureColorMod(input_texture input_r input_g input_b)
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

  Source: [SDL_render.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1093) · [LMX adapter: image.lm2:45461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45461) · [SDL_render.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1111) · [LMX adapter: image.lm2:45461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f4aae4003108740).

  <a id="reading-method-capi_3f4aae4003108740"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L45627)

  Get the additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L45627):**

  ```lm2
  image.gpu\sdl\GetTextureColorModFloat(input_texture input_r input_g input_b)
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

  Source: [SDL_render.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1113) · [LMX adapter: image.lm2:45616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45616) · [SDL_render.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1131) · [LMX adapter: image.lm2:45616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e40ea4faa37a08ed).

  <a id="reading-method-capi_e40ea4faa37a08ed"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L46695)

  Get the palette used by a texture.

  **Result:** a pointer to the palette used by the texture, or NULL if there is
  no palette used.

  **Call shape [`SDL_GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L46695):**

  ```lm2
  image.gpu\sdl\GetTexturePalette(input_texture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetTexturePalette

  </details>

  **C implementation:** [SDL_render.c:2014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2014)

  Source: [SDL_render.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1018) · [LMX adapter: image.lm2:46688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46688) · [SDL_render.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1031) · [LMX adapter: image.lm2:46688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a439a9148fc6b385).

  <a id="reading-method-capi_a439a9148fc6b385"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L46684)

  Get the properties associated with a texture.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L46684):**

  ```lm2
  image.gpu\sdl\GetTextureProperties(input_texture)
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

  Source: [SDL_render.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-836) · [LMX adapter: image.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46677) · [SDL_render.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-933) · [LMX adapter: image.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46677)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecdd5b4ae56f88b8).

  <a id="reading-method-capi_ecdd5b4ae56f88b8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L45442)

  Get the scale mode used for texture scale operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L45442):**

  ```lm2
  image.gpu\sdl\GetTextureScaleMode(input_texture input_scaleMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2207)

  Source: [SDL_render.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1279) · [LMX adapter: image.lm2:45433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45433) · [SDL_render.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1293) · [LMX adapter: image.lm2:45433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc39c16d53c3edb6).

  <a id="reading-method-capi_fc39c16d53c3edb6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43749)

  Uploads data from a transfer buffer to a texture.

  **Call shape [`SDL_UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L43749):**

  ```lm2
  image.gpu\sdl\UploadToGPUTexture(input_copy_pass input_source input_destination input_cycle)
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

  Source: [SDL_gpu.h:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3916) · [LMX adapter: image.lm2:43738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43738) · [SDL_gpu.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3933) · [LMX adapter: image.lm2:43738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a61be157015760).

  <a id="reading-method-capi_55a61be157015760"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L40942)

  **Call shape [`glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L40942):**

  ```lm2
  image.gpu\sdl\glBindImageTexture(input_unit input_texture input_level input_layered input_layer input_access input_format)
  ```

  Source: [SDL_opengl_glext.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2453) · [LMX adapter: image.lm2:40925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40925) · [glBindImageTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindImageTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85fe91ecfddc87e3).

  <a id="reading-method-capi_85fe91ecfddc87e3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L40963)

  **Call shape [`glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L40963):**

  ```lm2
  image.gpu\sdl\glBindImageTextureEXT(input_index input_texture input_level input_layered input_layer input_access input_format)
  ```

  Source: [SDL_opengl_glext.h:8523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8523) · [LMX adapter: image.lm2:40947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40947) · [gl.xml:7675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4719584af04766c2).

  <a id="reading-method-capi_4719584af04766c2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L39919)

  **Call shape [`glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L39919):**

  ```lm2
  image.gpu\sdl\glBindImageTextures(input_first input_count input_textures)
  ```

  Source: [SDL_opengl_glext.h:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2853) · [LMX adapter: image.lm2:39910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39910) · [glBindImageTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindImageTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1474f9d4903d93d0).

  <a id="reading-method-capi_1474f9d4903d93d0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L35791)

  **Call shape [`glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L35791):**

  ```lm2
  image.gpu\sdl\glClearTexImage(input_texture input_level input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:2847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2847) · [LMX adapter: image.lm2:35779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35779) · [glClearTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3f2217b7ba3f7d5).

  <a id="reading-method-capi_d3f2217b7ba3f7d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L35807)

  **Call shape [`glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L35807):**

  ```lm2
  image.gpu\sdl\glClearTexImageEXT(input_texture input_level input_format input_type input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1169) · [LMX adapter: image.lm2:35795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35795) · [glClearTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffe1e6f75e50130).

  <a id="reading-method-capi_2ffe1e6f75e50130"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L36544)

  **Call shape [`glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L36544):**

  ```lm2
  image.gpu\sdl\glClearTexSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2848) · [LMX adapter: image.lm2:36525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36525) · [glClearTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43814936dc29e2c5).

  <a id="reading-method-capi_43814936dc29e2c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L36567)

  **Call shape [`glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L36567):**

  ```lm2
  image.gpu\sdl\glClearTexSubImageEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1170) · [LMX adapter: image.lm2:36548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36548) · [glClearTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3429cfc1575437d2).

  <a id="reading-method-capi_3429cfc1575437d2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14255)

  **Call shape [`glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14255):**

  ```lm2
  image.gpu\sdl\glCompressedMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7448) · [LMX adapter: image.lm2:14237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14237) · [gl.xml:9406](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21fa645140d2e17b).

  <a id="reading-method-capi_21fa645140d2e17b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14279)

  **Call shape [`glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14279):**

  ```lm2
  image.gpu\sdl\glCompressedMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7447) · [LMX adapter: image.lm2:14260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14260) · [gl.xml:9417](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b75ecff983b9d2f8).

  <a id="reading-method-capi_b75ecff983b9d2f8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14304)

  **Call shape [`glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14304):**

  ```lm2
  image.gpu\sdl\glCompressedMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7446) · [LMX adapter: image.lm2:14284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14284) · [gl.xml:9429](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d3ff58a836314e).

  <a id="reading-method-capi_59d3ff58a836314e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14617)

  **Call shape [`glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14617):**

  ```lm2
  image.gpu\sdl\glCompressedMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7451) · [LMX adapter: image.lm2:14600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14600) · [gl.xml:9442](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9442)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4f6cc3a617a56ed).

  <a id="reading-method-capi_c4f6cc3a617a56ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14495)

  **Call shape [`glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14495):**

  ```lm2
  image.gpu\sdl\glCompressedMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7450) · [LMX adapter: image.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14476) · [gl.xml:9453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2423f69a70eb7c15).

  <a id="reading-method-capi_2423f69a70eb7c15"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14423)

  **Call shape [`glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14423):**

  ```lm2
  image.gpu\sdl\glCompressedMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7449) · [LMX adapter: image.lm2:14402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14402) · [gl.xml:9466](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9466)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2600a762dfdee569).

  <a id="reading-method-capi_2600a762dfdee569"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L18561)

  **Call shape [`glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L18561):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage1D(input_target input_level input_internalformat input_width input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2713) · [LMX adapter: image.lm2:18541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18541) · [glCompressedTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c4c5a651c0f65c).

  <a id="reading-method-capi_f4c4c5a651c0f65c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L18536)

  **Call shape [`glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L18536):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage1DARB(input_target input_level input_internalformat input_width input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4676) · [LMX adapter: image.lm2:18516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18516) · [glCompressedTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96a576f90067d50a).

  <a id="reading-method-capi_96a576f90067d50a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L18621)

  **Call shape [`glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L18621):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage2D(input_target input_level input_internalformat input_width input_height input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2715) · [LMX adapter: image.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18596) · [glCompressedTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab415e112e6e50ed).

  <a id="reading-method-capi_ab415e112e6e50ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L18591)

  **Call shape [`glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L18591):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage2DARB(input_target input_level input_internalformat input_width input_height input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4675) · [LMX adapter: image.lm2:18566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18566) · [glCompressedTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f04f405c0088a5a1).

  <a id="reading-method-capi_f04f405c0088a5a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L18753)

  **Call shape [`glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L18753):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage3D(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2717) · [LMX adapter: image.lm2:18728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18728) · [glCompressedTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_269758f93def4816).

  <a id="reading-method-capi_269758f93def4816"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L18723)

  **Call shape [`glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L18723):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage3DARB(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4674) · [LMX adapter: image.lm2:18698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18698) · [glCompressedTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa1eab38a3e444af).

  <a id="reading-method-capi_aa1eab38a3e444af"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18694)

  **Call shape [`glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18694):**

  ```lm2
  image.gpu\sdl\glCompressedTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-591) · [LMX adapter: image.lm2:18675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18675) · [gl.xml:9559](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44043b24cb500df9).

  <a id="reading-method-capi_44043b24cb500df9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19740)

  **Call shape [`glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19740):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage1D(input_target input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2719) · [LMX adapter: image.lm2:19721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19721) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecdbc9dcb63e2097).

  <a id="reading-method-capi_ecdbc9dcb63e2097"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L19716)

  **Call shape [`glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L19716):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage1DARB(input_target input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4679) · [LMX adapter: image.lm2:19697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19697) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd868e7caa3f177).

  <a id="reading-method-capi_5fd868e7caa3f177"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19636)

  **Call shape [`glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19636):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2721) · [LMX adapter: image.lm2:19613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19613) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_894b4a228cb3debc).

  <a id="reading-method-capi_894b4a228cb3debc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L19608)

  **Call shape [`glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L19608):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage2DARB(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4678) · [LMX adapter: image.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19585) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_941c9094b9bddcff).

  <a id="reading-method-capi_941c9094b9bddcff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19440)

  **Call shape [`glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19440):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl.h:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2723) · [LMX adapter: image.lm2:19417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19417) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60c9a0abc6316cea).

  <a id="reading-method-capi_60c9a0abc6316cea"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L19492)

  **Call shape [`glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L19492):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage3DARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4677) · [LMX adapter: image.lm2:19469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19469) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4326c9f127aae82e).

  <a id="reading-method-capi_4326c9f127aae82e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19516)

  **Call shape [`glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19516):**

  ```lm2
  image.gpu\sdl\glCompressedTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-592) · [LMX adapter: image.lm2:19496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19496) · [gl.xml:9655](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f77b6ee534fe3af).

  <a id="reading-method-capi_0f77b6ee534fe3af"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31683)

  **Call shape [`glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31683):**

  ```lm2
  image.gpu\sdl\glCompressedTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7441) · [LMX adapter: image.lm2:31664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31664) · [gl.xml:9669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b2479304940fe20).

  <a id="reading-method-capi_9b2479304940fe20"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31708)

  **Call shape [`glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31708):**

  ```lm2
  image.gpu\sdl\glCompressedTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7440) · [LMX adapter: image.lm2:31688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31688) · [gl.xml:9680](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2837a95e5353d80d).

  <a id="reading-method-capi_2837a95e5353d80d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31734)

  **Call shape [`glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31734):**

  ```lm2
  image.gpu\sdl\glCompressedTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7439) · [LMX adapter: image.lm2:31713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31713) · [gl.xml:9692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_666070788b003fb9).

  <a id="reading-method-capi_666070788b003fb9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L36794)

  **Call shape [`glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L36794):**

  ```lm2
  image.gpu\sdl\glCompressedTextureSubImage1D(input_texture input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3072) · [LMX adapter: image.lm2:36776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36776) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0afd3293abe03481).

  <a id="reading-method-capi_0afd3293abe03481"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32121)

  **Call shape [`glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32121):**

  ```lm2
  image.gpu\sdl\glCompressedTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_width input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7444) · [LMX adapter: image.lm2:32103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32103) · [gl.xml:9715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1811d26bb35f83b).

  <a id="reading-method-capi_b1811d26bb35f83b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L36743)

  **Call shape [`glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L36743):**

  ```lm2
  image.gpu\sdl\glCompressedTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3073) · [LMX adapter: image.lm2:36723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36723) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc27f0454ad562ef).

  <a id="reading-method-capi_dc27f0454ad562ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32076)

  **Call shape [`glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32076):**

  ```lm2
  image.gpu\sdl\glCompressedTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7443) · [LMX adapter: image.lm2:32056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32056) · [gl.xml:9738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8606f3df95ee99b).

  <a id="reading-method-capi_d8606f3df95ee99b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L36660)

  **Call shape [`glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L36660):**

  ```lm2
  image.gpu\sdl\glCompressedTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3074) · [LMX adapter: image.lm2:36638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36638) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ba1a3576606587).

  <a id="reading-method-capi_19ba1a3576606587"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31894)

  **Call shape [`glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31894):**

  ```lm2
  image.gpu\sdl\glCompressedTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_bits)
  ```

  Source: [SDL_opengl_glext.h:7442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7442) · [LMX adapter: image.lm2:31872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31872) · [gl.xml:9765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25954c80f64ec6a).

  <a id="reading-method-capi_c25954c80f64ec6a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L31998)

  **Call shape [`glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L31998):**

  ```lm2
  image.gpu\sdl\glCopyImageSubData(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengl_glext.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2773) · [LMX adapter: image.lm2:31973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31973) · [gl.xml:10003](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10003)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a59c15e7b8094972).

  <a id="reading-method-capi_a59c15e7b8094972"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L31950)

  **Call shape [`glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L31950):**

  ```lm2
  image.gpu\sdl\glCopyImageSubDataEXT(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengles2_gl2ext.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1225) · [LMX adapter: image.lm2:31925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31925) · [gl.xml:10021](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10021)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a556290f12d52baa).

  <a id="reading-method-capi_a556290f12d52baa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L32027)

  **Call shape [`glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L32027):**

  ```lm2
  image.gpu\sdl\glCopyImageSubDataNV(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:10133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10133) · [LMX adapter: image.lm2:32002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32002) · [gl.xml:10040](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10040)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704be78c571010c6).

  <a id="reading-method-capi_704be78c571010c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L31969)

  **Call shape [`glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L31969):**

  ```lm2
  image.gpu\sdl\glCopyImageSubDataOES(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengles2_gl2ext.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-287) · [LMX adapter: image.lm2:31925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31925) · [gl.xml:10059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23caf3cb8c9680ab).

  <a id="reading-method-capi_23caf3cb8c9680ab"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14209)

  **Call shape [`glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14209):**

  ```lm2
  image.gpu\sdl\glCopyMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl_glext.h:7417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7417) · [LMX adapter: image.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14192) · [gl.xml:10078](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10078)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feb5959378ce68d5).

  <a id="reading-method-capi_feb5959378ce68d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14232)

  **Call shape [`glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14232):**

  ```lm2
  image.gpu\sdl\glCopyMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl_glext.h:7418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7418) · [LMX adapter: image.lm2:14214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14214) · [gl.xml:10089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10089)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ad5bcc49a2448c7).

  <a id="reading-method-capi_7ad5bcc49a2448c7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14397)

  **Call shape [`glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14397):**

  ```lm2
  image.gpu\sdl\glCopyMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:7419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7419) · [LMX adapter: image.lm2:14384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14384) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f0c1bf9fec1105d).

  <a id="reading-method-capi_2f0c1bf9fec1105d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14379)

  **Call shape [`glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14379):**

  ```lm2
  image.gpu\sdl\glCopyMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7420) · [LMX adapter: image.lm2:14364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14364) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ada8c6d069cb1053).

  <a id="reading-method-capi_ada8c6d069cb1053"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14359)

  **Call shape [`glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14359):**

  ```lm2
  image.gpu\sdl\glCopyMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7428) · [LMX adapter: image.lm2:14343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc7d91b0a011fb19).

  <a id="reading-method-capi_dc7d91b0a011fb19"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L18448)

  **Call shape [`glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L18448):**

  ```lm2
  image.gpu\sdl\glCopyTexImage1D(input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1376) · [LMX adapter: image.lm2:18426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18426) · [glCopyTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1c020da1ad1d0ad).

  <a id="reading-method-capi_a1c020da1ad1d0ad"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18422)

  **Call shape [`glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18422):**

  ```lm2
  image.gpu\sdl\glCopyTexImage1DEXT(input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl_glext.h:7035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7035) · [LMX adapter: image.lm2:18400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18400) · [glCopyTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b758f426711a0819).

  <a id="reading-method-capi_b758f426711a0819"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L18511)

  **Call shape [`glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L18511):**

  ```lm2
  image.gpu\sdl\glCopyTexImage2D(input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1382) · [LMX adapter: image.lm2:18484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18484) · [glCopyTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf8c263b9b08140a).

  <a id="reading-method-capi_bf8c263b9b08140a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18480)

  **Call shape [`glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18480):**

  ```lm2
  image.gpu\sdl\glCopyTexImage2DEXT(input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl_glext.h:7036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7036) · [LMX adapter: image.lm2:18453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18453) · [glCopyTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba801cca02a7d6c8).

  <a id="reading-method-capi_ba801cca02a7d6c8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19284)

  **Call shape [`glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19284):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage1D(input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1389) · [LMX adapter: image.lm2:19270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19270) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cc37fd6cc2e5d91).

  <a id="reading-method-capi_6cc37fd6cc2e5d91"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19266)

  **Call shape [`glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19266):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage1DEXT(input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:7037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7037) · [LMX adapter: image.lm2:19252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19252) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7125bc3f673443d5).

  <a id="reading-method-capi_7125bc3f673443d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19195)

  **Call shape [`glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19195):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage2D(input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1394) · [LMX adapter: image.lm2:19175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19175) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3c9cb8e83f474fb).

  <a id="reading-method-capi_a3c9cb8e83f474fb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19171)

  **Call shape [`glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19171):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7038) · [LMX adapter: image.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19151) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb41454e119efb9c).

  <a id="reading-method-capi_cb41454e119efb9c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19127)

  **Call shape [`glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19127):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2251) · [LMX adapter: image.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19108) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64a72e6f14b1f8a6).

  <a id="reading-method-capi_64a72e6f14b1f8a6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19104)

  **Call shape [`glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19104):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7039) · [LMX adapter: image.lm2:19085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19085) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd7cc8849b29bfa3).

  <a id="reading-method-capi_bd7cc8849b29bfa3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19146)

  **Call shape [`glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19146):**

  ```lm2
  image.gpu\sdl\glCopyTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-590) · [LMX adapter: image.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5a83cb64e0bf989).

  <a id="reading-method-capi_a5a83cb64e0bf989"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31635)

  **Call shape [`glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31635):**

  ```lm2
  image.gpu\sdl\glCopyTextureImage1DEXT(input_texture input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Source: [SDL_opengl_glext.h:7380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7380) · [LMX adapter: image.lm2:31617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31617) · [gl.xml:10291](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f56b594e951239).

  <a id="reading-method-capi_04f56b594e951239"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31659)

  **Call shape [`glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31659):**

  ```lm2
  image.gpu\sdl\glCopyTextureImage2DEXT(input_texture input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Source: [SDL_opengl_glext.h:7381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7381) · [LMX adapter: image.lm2:31640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31640) · [gl.xml:10302](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69fe1b13c02b3655).

  <a id="reading-method-capi_69fe1b13c02b3655"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L41158)

  **Call shape [`glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L41158):**

  ```lm2
  image.gpu\sdl\glCopyTextureLevelsAPPLE(input_destinationTexture input_sourceTexture input_sourceBaseLevel input_sourceLevelCount)
  ```

  Source: [SDL_opengles2_gl2ext.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-957) · [LMX adapter: image.lm2:41148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41148) · [gl.xml:10314](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae4e6e15975c7258).

  <a id="reading-method-capi_ae4e6e15975c7258"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L36480)

  **Call shape [`glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L36480):**

  ```lm2
  image.gpu\sdl\glCopyTextureSubImage1D(input_texture input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3075) · [LMX adapter: image.lm2:36467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36467) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef62f702b8b56f5b).

  <a id="reading-method-capi_ef62f702b8b56f5b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31867)

  **Call shape [`glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L31867):**

  ```lm2
  image.gpu\sdl\glCopyTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:7382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7382) · [LMX adapter: image.lm2:31853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31853) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a7445ae904a6f95).

  <a id="reading-method-capi_4a7445ae904a6f95"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L36436)

  **Call shape [`glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L36436):**

  ```lm2
  image.gpu\sdl\glCopyTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3076) · [LMX adapter: image.lm2:36419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36419) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99bd81b6fbc1aee4).

  <a id="reading-method-capi_99bd81b6fbc1aee4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31848)

  **Call shape [`glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L31848):**

  ```lm2
  image.gpu\sdl\glCopyTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7383) · [LMX adapter: image.lm2:31832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31832) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cf1d46a9f254d31).

  <a id="reading-method-capi_8cf1d46a9f254d31"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L36414)

  **Call shape [`glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L36414):**

  ```lm2
  image.gpu\sdl\glCopyTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3077) · [LMX adapter: image.lm2:36396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36396) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5749f43f4ebbd7e5).

  <a id="reading-method-capi_5749f43f4ebbd7e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31827)

  **Call shape [`glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31827):**

  ```lm2
  image.gpu\sdl\glCopyTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7391) · [LMX adapter: image.lm2:31810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31810) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c14ea1223d58a56).

  <a id="reading-method-capi_7c14ea1223d58a56"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L12772)

  **Call shape [`glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L12772):**

  ```lm2
  image.gpu\sdl\glEGLImageTargetTexture2DOES(input_target input_image)
  ```

  Source: [SDL_opengles2_gl2ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-243) · [LMX adapter: image.lm2:12759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12759) · [gl.xml:11718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9b8b3dd06b3b20d).

  <a id="reading-method-capi_d9b8b3dd06b3b20d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L31770)

  **Call shape [`glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L31770):**

  ```lm2
  image.gpu\sdl\glExtGetTexLevelParameterivQCOM(input_texture input_face input_level input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3862) · [LMX adapter: image.lm2:31757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31757) · [gl.xml:12075](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f9d1761c0907179).

  <a id="reading-method-capi_2f9d1761c0907179"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L19464)

  **Call shape [`glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L19464):**

  ```lm2
  image.gpu\sdl\glExtGetTexSubImageQCOM(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_texels)
  ```

  Source: [SDL_opengles2_gl2ext.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3864) · [LMX adapter: image.lm2:19445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19445) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec2b1633d0ba1890).

  <a id="reading-method-capi_ec2b1633d0ba1890"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L43426)

  **Call shape [`glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L43426):**

  ```lm2
  image.gpu\sdl\glExtGetTexturesQCOM(input_textures input_maxTextures input_numTextures)
  ```

  Source: [SDL_opengles2_gl2ext.h:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3858) · [LMX adapter: image.lm2:43417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43417) · [gl.xml:12097](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12097)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b51349d9d14b4b29).

  <a id="reading-method-capi_b51349d9d14b4b29"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14782)

  **Call shape [`glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14782):**

  ```lm2
  image.gpu\sdl\glGetCompressedMultiTexImageEXT(input_texunit input_target input_lod input_img)
  ```

  Source: [SDL_opengl_glext.h:7452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7452) · [LMX adapter: image.lm2:14772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14772) · [gl.xml:13420](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_575db8714f13482d).

  <a id="reading-method-capi_575db8714f13482d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L20201)

  **Call shape [`glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L20201):**

  ```lm2
  image.gpu\sdl\glGetCompressedTexImage(input_target input_lod input_img)
  ```

  Source: [SDL_opengl.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2725) · [LMX adapter: image.lm2:20187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20187) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89065a9af16b915b).

  <a id="reading-method-capi_89065a9af16b915b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L20151)

  **Call shape [`glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L20151):**

  ```lm2
  image.gpu\sdl\glGetCompressedTexImageARB(input_target input_level input_img)
  ```

  Source: [SDL_opengl_glext.h:4680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4680) · [LMX adapter: image.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20137) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_896a46bc335dd529).

  <a id="reading-method-capi_896a46bc335dd529"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L37248)

  **Call shape [`glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L37248):**

  ```lm2
  image.gpu\sdl\glGetCompressedTextureImage(input_texture input_level input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3087) · [LMX adapter: image.lm2:37235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37235) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77f8dc3ed971ac6e).

  <a id="reading-method-capi_77f8dc3ed971ac6e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L32230)

  **Call shape [`glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L32230):**

  ```lm2
  image.gpu\sdl\glGetCompressedTextureImageEXT(input_texture input_target input_lod input_img)
  ```

  Source: [SDL_opengl_glext.h:7445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7445) · [LMX adapter: image.lm2:32219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32219) · [gl.xml:13450](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_851a74cbec4ef628).

  <a id="reading-method-capi_851a74cbec4ef628"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L36688)

  **Call shape [`glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L36688):**

  ```lm2
  image.gpu\sdl\glGetCompressedTextureSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3117) · [LMX adapter: image.lm2:36665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36665) · [glGetCompressedTextureSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTextureSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_460f408d319c72f6).

  <a id="reading-method-capi_460f408d319c72f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L24740)

  **Call shape [`glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L24740):**

  ```lm2
  image.gpu\sdl\glGetDetailTexFuncSGIS(input_target input_points)
  ```

  Source: [SDL_opengl_glext.h:12375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12375) · [LMX adapter: image.lm2:24733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24733) · [gl.xml:13571](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13571)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa4274070022c4c7).

  <a id="reading-method-capi_aa4274070022c4c7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L35506)

  **Call shape [`glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L35506):**

  ```lm2
  image.gpu\sdl\glGetImageHandleARB(input_texture input_level input_layered input_layer input_format)
  ```

  Source: [SDL_opengl_glext.h:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3234) · [LMX adapter: image.lm2:35493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35493) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76772b5304a4ee29).

  <a id="reading-method-capi_76772b5304a4ee29"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L35515)

  **Call shape [`glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L35515):**

  ```lm2
  image.gpu\sdl\glGetImageHandleNV(input_texture input_level input_layered input_layer input_format)
  ```

  Source: [SDL_opengl_glext.h:9902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9902) · [LMX adapter: image.lm2:35493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35493) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8acdd5c9f1b9c8c6).

  <a id="reading-method-capi_8acdd5c9f1b9c8c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L16169)

  **Call shape [`glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L16169):**

  ```lm2
  image.gpu\sdl\glGetImageTransformParameterfvHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9441) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a421750c24ae08c).

  <a id="reading-method-capi_3a421750c24ae08c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L16472)

  **Call shape [`glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L16472):**

  ```lm2
  image.gpu\sdl\glGetImageTransformParameterivHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9440) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e6f5336c28b006d).

  <a id="reading-method-capi_4e6f5336c28b006d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13458)

  **Call shape [`glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13458):**

  ```lm2
  image.gpu\sdl\glGetMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7404) · [LMX adapter: image.lm2:13449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13449) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d4ac6decd0a3af6).

  <a id="reading-method-capi_1d4ac6decd0a3af6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13529)

  **Call shape [`glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13529):**

  ```lm2
  image.gpu\sdl\glGetMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7405) · [LMX adapter: image.lm2:13520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13520) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1fb7294b67a7ec8).

  <a id="reading-method-capi_c1fb7294b67a7ec8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14187)

  **Call shape [`glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14187):**

  ```lm2
  image.gpu\sdl\glGetMultiTexImageEXT(input_texunit input_target input_level input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7421) · [LMX adapter: image.lm2:14174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14174) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_110cb6f02ad6df9f).

  <a id="reading-method-capi_110cb6f02ad6df9f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14321)

  **Call shape [`glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14321):**

  ```lm2
  image.gpu\sdl\glGetMultiTexLevelParameterfvEXT(input_texunit input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7424) · [LMX adapter: image.lm2:14309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14309) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08c6491daece8a35).

  <a id="reading-method-capi_08c6491daece8a35"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14338)

  **Call shape [`glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14338):**

  ```lm2
  image.gpu\sdl\glGetMultiTexLevelParameterivEXT(input_texunit input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7425) · [LMX adapter: image.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14326) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a501aee2a9cd973).

  <a id="reading-method-capi_7a501aee2a9cd973"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13537)

  **Call shape [`glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13537):**

  ```lm2
  image.gpu\sdl\glGetMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7497) · [LMX adapter: image.lm2:13520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13520) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31f43cbb881b6e37).

  <a id="reading-method-capi_31f43cbb881b6e37"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13559)

  **Call shape [`glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13559):**

  ```lm2
  image.gpu\sdl\glGetMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7498) · [LMX adapter: image.lm2:13550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13550) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27c9e38ce718c9f2).

  <a id="reading-method-capi_27c9e38ce718c9f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13466)

  **Call shape [`glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13466):**

  ```lm2
  image.gpu\sdl\glGetMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7422) · [LMX adapter: image.lm2:13449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13449) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be1f9c24dd38111c).

  <a id="reading-method-capi_be1f9c24dd38111c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13545)

  **Call shape [`glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13545):**

  ```lm2
  image.gpu\sdl\glGetMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7423) · [LMX adapter: image.lm2:13520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13520) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_947fdf77e387b623).

  <a id="reading-method-capi_947fdf77e387b623"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L24746)

  **Call shape [`glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L24746):**

  ```lm2
  image.gpu\sdl\glGetSharpenTexFuncSGIS(input_target input_points)
  ```

  Source: [SDL_opengl_glext.h:12482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12482) · [LMX adapter: image.lm2:24733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24733) · [gl.xml:15349](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebcc0cb6417733a3).

  <a id="reading-method-capi_ebcc0cb6417733a3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L24700)

  **Call shape [`glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L24700):**

  ```lm2
  image.gpu\sdl\glGetTexBumpParameterfvATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6379) · [LMX adapter: image.lm2:24693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24693)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14304889396efaec).

  <a id="reading-method-capi_14304889396efaec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L24758)

  **Call shape [`glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L24758):**

  ```lm2
  image.gpu\sdl\glGetTexBumpParameterivATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6378) · [LMX adapter: image.lm2:24751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c0d3158cb3ca8de).

  <a id="reading-method-capi_9c0d3158cb3ca8de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L16245)

  **Call shape [`glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L16245):**

  ```lm2
  image.gpu\sdl\glGetTexEnvfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1304) · [LMX adapter: image.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16194) · [glGetTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f34cab23432d4db2).

  <a id="reading-method-capi_f34cab23432d4db2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L16627)

  **Call shape [`glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L16627):**

  ```lm2
  image.gpu\sdl\glGetTexEnviv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1305) · [LMX adapter: image.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16576) · [glGetTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24dad9d14ab6d72d).

  <a id="reading-method-capi_24dad9d14ab6d72d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L15989)

  **Call shape [`glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L15989):**

  ```lm2
  image.gpu\sdl\glGetTexEnvxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5536) · [LMX adapter: image.lm2:15967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15967) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f46d9dc955d3e7c3).

  <a id="reading-method-capi_f46d9dc955d3e7c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16124)

  **Call shape [`glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16124):**

  ```lm2
  image.gpu\sdl\glGetTexFilterFuncSGIS(input_target input_filter input_weights)
  ```

  Source: [SDL_opengl_glext.h:12532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12532) · [LMX adapter: image.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16116) · [gl.xml:15440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f185380322ea09bd).

  <a id="reading-method-capi_f185380322ea09bd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L18395)

  **Call shape [`glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L18395):**

  ```lm2
  image.gpu\sdl\glGetTexImage(input_target input_level input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1339) · [LMX adapter: image.lm2:18369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18369) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_056c89d16ffeea10).

  <a id="reading-method-capi_056c89d16ffeea10"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18860)

  **Call shape [`glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18860):**

  ```lm2
  image.gpu\sdl\glGetTexLevelParameterfv(input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1321) · [LMX adapter: image.lm2:18837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18837) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42e78ec2568a0183).

  <a id="reading-method-capi_42e78ec2568a0183"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18888)

  **Call shape [`glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18888):**

  ```lm2
  image.gpu\sdl\glGetTexLevelParameteriv(input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1323) · [LMX adapter: image.lm2:18865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18865) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_595b5711bf9959a0).

  <a id="reading-method-capi_595b5711bf9959a0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L18832)

  **Call shape [`glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L18832):**

  ```lm2
  image.gpu\sdl\glGetTexLevelParameterxvOES(input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5581) · [LMX adapter: image.lm2:18821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18821) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcd96bcbfae06fec).

  <a id="reading-method-capi_fcd96bcbfae06fec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L16554)

  **Call shape [`glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L16554):**

  ```lm2
  image.gpu\sdl\glGetTexParameterIiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1553) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3da97aba84a458de).

  <a id="reading-method-capi_3da97aba84a458de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L16572)

  **Call shape [`glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L16572):**

  ```lm2
  image.gpu\sdl\glGetTexParameterIivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8825) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0449ac105254fe61).

  <a id="reading-method-capi_0449ac105254fe61"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L16675)

  **Call shape [`glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L16675):**

  ```lm2
  image.gpu\sdl\glGetTexParameterIivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-612) · [LMX adapter: image.lm2:16649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16649) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3cfc5ba18da63bfe).

  <a id="reading-method-capi_3cfc5ba18da63bfe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L16771)

  **Call shape [`glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L16771):**

  ```lm2
  image.gpu\sdl\glGetTexParameterIuiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1554) · [LMX adapter: image.lm2:16752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16752) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_baec9f44de5d811c).

  <a id="reading-method-capi_baec9f44de5d811c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L16789)

  **Call shape [`glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L16789):**

  ```lm2
  image.gpu\sdl\glGetTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8826) · [LMX adapter: image.lm2:16752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16752) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ba580f95132759c).

  <a id="reading-method-capi_4ba580f95132759c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L16812)

  **Call shape [`glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L16812):**

  ```lm2
  image.gpu\sdl\glGetTexParameterIuivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-613) · [LMX adapter: image.lm2:16793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16793) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f334e911897cc240).

  <a id="reading-method-capi_f334e911897cc240"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17427)

  **Call shape [`glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17427):**

  ```lm2
  image.gpu\sdl\glGetTexParameterPointervAPPLE(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6245) · [LMX adapter: image.lm2:17403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2faaacb1a9f299b6).

  <a id="reading-method-capi_2faaacb1a9f299b6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16263)

  **Call shape [`glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16263):**

  ```lm2
  image.gpu\sdl\glGetTexParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1316) · [LMX adapter: image.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16194) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f3f1892fbedee16).

  <a id="reading-method-capi_7f3f1892fbedee16"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16645)

  **Call shape [`glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16645):**

  ```lm2
  image.gpu\sdl\glGetTexParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1318) · [LMX adapter: image.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16576) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20989085f3f3afd4).

  <a id="reading-method-capi_20989085f3f3afd4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L15996)

  **Call shape [`glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L15996):**

  ```lm2
  image.gpu\sdl\glGetTexParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5537) · [LMX adapter: image.lm2:15967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15967) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86a8250c9383644b).

  <a id="reading-method-capi_86a8250c9383644b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9731)

  **Call shape [`glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9731):**

  ```lm2
  image.gpu\sdl\glGetTextureHandleARB(input_texture)
  ```

  Source: [SDL_opengl_glext.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3230) · [LMX adapter: image.lm2:9726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9726) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a61881f9d762ea25).

  <a id="reading-method-capi_a61881f9d762ea25"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9764)

  **Call shape [`glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9764):**

  ```lm2
  image.gpu\sdl\glGetTextureHandleIMG(input_texture)
  ```

  Source: [SDL_opengles2_gl2ext.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2387) · [LMX adapter: image.lm2:9759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9759) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44a7b9a71825f93f).

  <a id="reading-method-capi_44a7b9a71825f93f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9736)

  **Call shape [`glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9736):**

  ```lm2
  image.gpu\sdl\glGetTextureHandleNV(input_texture)
  ```

  Source: [SDL_opengl_glext.h:9898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9898) · [LMX adapter: image.lm2:9726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9726) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a3aa0d682ece619).

  <a id="reading-method-capi_1a3aa0d682ece619"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L35774)

  **Call shape [`glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L35774):**

  ```lm2
  image.gpu\sdl\glGetTextureImage(input_texture input_level input_format input_type input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3086) · [LMX adapter: image.lm2:35750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35750) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb1c55506629b066).

  <a id="reading-method-capi_eb1c55506629b066"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L31612)

  **Call shape [`glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L31612):**

  ```lm2
  image.gpu\sdl\glGetTextureImageEXT(input_texture input_target input_level input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7384) · [LMX adapter: image.lm2:31598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31598) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c5b9e9b5e46618).

  <a id="reading-method-capi_f4c5b9e9b5e46618"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35995)

  **Call shape [`glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35995):**

  ```lm2
  image.gpu\sdl\glGetTextureLevelParameterfv(input_texture input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3088) · [LMX adapter: image.lm2:35979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35979) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62eb6275bb3c66f3).

  <a id="reading-method-capi_62eb6275bb3c66f3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31752)

  **Call shape [`glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31752):**

  ```lm2
  image.gpu\sdl\glGetTextureLevelParameterfvEXT(input_texture input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7387) · [LMX adapter: image.lm2:31739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31739) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cb7e33709a26a84).

  <a id="reading-method-capi_4cb7e33709a26a84"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36016)

  **Call shape [`glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36016):**

  ```lm2
  image.gpu\sdl\glGetTextureLevelParameteriv(input_texture input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3089) · [LMX adapter: image.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36000) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0171bd0eb41d5805).

  <a id="reading-method-capi_0171bd0eb41d5805"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31787)

  **Call shape [`glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31787):**

  ```lm2
  image.gpu\sdl\glGetTextureLevelParameterivEXT(input_texture input_target input_level input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7388) · [LMX adapter: image.lm2:31774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31774) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d8c61e6d400133b).

  <a id="reading-method-capi_3d8c61e6d400133b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34132)

  **Call shape [`glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34132):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterIiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3091) · [LMX adapter: image.lm2:34115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34115) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a1312b571813258).

  <a id="reading-method-capi_3a1312b571813258"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31324)

  **Call shape [`glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31324):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterIivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7493) · [LMX adapter: image.lm2:31314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31314) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_239130c538cdd3cd).

  <a id="reading-method-capi_239130c538cdd3cd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34433)

  **Call shape [`glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34433):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterIuiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3092) · [LMX adapter: image.lm2:34416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34416) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb38ca30bbc162ce).

  <a id="reading-method-capi_cb38ca30bbc162ce"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31347)

  **Call shape [`glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31347):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterIuivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7494) · [LMX adapter: image.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31337) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b54ff7cf1a1912b).

  <a id="reading-method-capi_3b54ff7cf1a1912b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L33691)

  **Call shape [`glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L33691):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterfv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3090) · [LMX adapter: image.lm2:33674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33674) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_497d3ca026a33dce).

  <a id="reading-method-capi_497d3ca026a33dce"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31240)

  **Call shape [`glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31240):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterfvEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7385) · [LMX adapter: image.lm2:31230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31230) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_febb1a5afa9a0c08).

  <a id="reading-method-capi_febb1a5afa9a0c08"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34147)

  **Call shape [`glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34147):**

  ```lm2
  image.gpu\sdl\glGetTextureParameteriv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3093) · [LMX adapter: image.lm2:34115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34115) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ba9ba6ac6d68efa).

  <a id="reading-method-capi_5ba9ba6ac6d68efa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31332)

  **Call shape [`glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31332):**

  ```lm2
  image.gpu\sdl\glGetTextureParameterivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7386) · [LMX adapter: image.lm2:31314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31314) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30a2a967cd1b7e51).

  <a id="reading-method-capi_30a2a967cd1b7e51"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9688)

  **Call shape [`glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9688):**

  ```lm2
  image.gpu\sdl\glGetTextureSamplerHandleARB(input_texture input_sampler)
  ```

  Source: [SDL_opengl_glext.h:3231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3231) · [LMX adapter: image.lm2:9682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8ba007f67ca6cfc).

  <a id="reading-method-capi_d8ba007f67ca6cfc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9704)

  **Call shape [`glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9704):**

  ```lm2
  image.gpu\sdl\glGetTextureSamplerHandleIMG(input_texture input_sampler)
  ```

  Source: [SDL_opengles2_gl2ext.h:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2388) · [LMX adapter: image.lm2:9698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9698) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19a00c3d4b9f24a1).

  <a id="reading-method-capi_19a00c3d4b9f24a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9694)

  **Call shape [`glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9694):**

  ```lm2
  image.gpu\sdl\glGetTextureSamplerHandleNV(input_texture input_sampler)
  ```

  Source: [SDL_opengl_glext.h:9899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9899) · [LMX adapter: image.lm2:9682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45d14a1de5997357).

  <a id="reading-method-capi_45d14a1de5997357"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L36633)

  **Call shape [`glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L36633):**

  ```lm2
  image.gpu\sdl\glGetTextureSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3116) · [LMX adapter: image.lm2:36603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36603) · [glGetTextureSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTextureSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02ab6b7d5aacc871).

  <a id="reading-method-capi_02ab6b7d5aacc871"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L20053)

  **Call shape [`glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L20053):**

  ```lm2
  image.gpu\sdl\glGetnCompressedTexImage(input_target input_lod input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3119) · [LMX adapter: image.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20036) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_553e5f44a8f87b0b).

  <a id="reading-method-capi_553e5f44a8f87b0b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L20032)

  **Call shape [`glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L20032):**

  ```lm2
  image.gpu\sdl\glGetnCompressedTexImageARB(input_target input_lod input_bufSize input_img)
  ```

  Source: [SDL_opengl_glext.h:4262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4262) · [LMX adapter: image.lm2:20021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20021) · [gl.xml:16241](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fb9ecb011b18950).

  <a id="reading-method-capi_5fb9ecb011b18950"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L18364)

  **Call shape [`glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L18364):**

  ```lm2
  image.gpu\sdl\glGetnTexImage(input_target input_level input_format input_type input_bufSize input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3120) · [LMX adapter: image.lm2:18336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18336) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e81548512c2d521).

  <a id="reading-method-capi_8e81548512c2d521"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L18332)

  **Call shape [`glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L18332):**

  ```lm2
  image.gpu\sdl\glGetnTexImageARB(input_target input_level input_format input_type input_bufSize input_img)
  ```

  Source: [SDL_opengl_glext.h:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4260) · [LMX adapter: image.lm2:18318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18318) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71acd1bd3b71c833).

  <a id="reading-method-capi_71acd1bd3b71c833"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L13907)

  **Call shape [`glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L13907):**

  ```lm2
  image.gpu\sdl\glImageTransformParameterfHP(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:9437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9437) · [LMX adapter: image.lm2:13899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7608c53127c34d26).

  <a id="reading-method-capi_7608c53127c34d26"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17023)

  **Call shape [`glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17023):**

  ```lm2
  image.gpu\sdl\glImageTransformParameterfvHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9439) · [LMX adapter: image.lm2:16993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00afb300ba2c27a1).

  <a id="reading-method-capi_00afb300ba2c27a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L14083)

  **Call shape [`glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L14083):**

  ```lm2
  image.gpu\sdl\glImageTransformParameteriHP(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:9436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9436) · [LMX adapter: image.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0716ccfe1713fcf4).

  <a id="reading-method-capi_0716ccfe1713fcf4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L17194)

  **Call shape [`glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L17194):**

  ```lm2
  image.gpu\sdl\glImageTransformParameterivHP(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9438) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17e5f5ae56c6096).

  <a id="reading-method-capi_a17e5f5ae56c6096"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L35410)

  **Call shape [`glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L35410):**

  ```lm2
  image.gpu\sdl\glInvalidateTexImage(input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2778) · [LMX adapter: image.lm2:35403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35403) · [glInvalidateTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateTexImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50a6e7d2906242e0).

  <a id="reading-method-capi_50a6e7d2906242e0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L36499)

  **Call shape [`glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L36499):**

  ```lm2
  image.gpu\sdl\glInvalidateTexSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2777) · [LMX adapter: image.lm2:36485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36485) · [glInvalidateTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateTexSubImage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c53d38f3049b8169).

  <a id="reading-method-capi_c53d38f3049b8169"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8564)

  **Call shape [`glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8564):**

  ```lm2
  image.gpu\sdl\glIsImageHandleResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3242) · [LMX adapter: image.lm2:8559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8559) · [gl.xml:16943](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16943)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c24350ab0108bb89).

  <a id="reading-method-capi_c24350ab0108bb89"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8569)

  **Call shape [`glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8569):**

  ```lm2
  image.gpu\sdl\glIsImageHandleResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9910) · [LMX adapter: image.lm2:8559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8559) · [gl.xml:16947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abb8d5296f7faa7d).

  <a id="reading-method-capi_abb8d5296f7faa7d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L30026)

  **Call shape [`glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L30026):**

  ```lm2
  image.gpu\sdl\glLGPUCopyImageSubDataNVX(input_sourceGpu input_destinationGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srxY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:9831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9831) · [LMX adapter: image.lm2:29997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29997) · [gl.xml:17130](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_460f9388a6a31375).

  <a id="reading-method-capi_460f9388a6a31375"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8588)

  **Call shape [`glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8588):**

  ```lm2
  image.gpu\sdl\glMakeImageHandleNonResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3236) · [LMX adapter: image.lm2:8583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8583) · [gl.xml:17424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17424)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_960a1903036312e0).

  <a id="reading-method-capi_960a1903036312e0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8593)

  **Call shape [`glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8593):**

  ```lm2
  image.gpu\sdl\glMakeImageHandleNonResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9904) · [LMX adapter: image.lm2:8583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8583) · [gl.xml:17428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b548ef3f06fc0780).

  <a id="reading-method-capi_b548ef3f06fc0780"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L29903)

  **Call shape [`glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L29903):**

  ```lm2
  image.gpu\sdl\glMakeImageHandleResidentARB(input_handle input_access)
  ```

  Source: [SDL_opengl_glext.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3235) · [LMX adapter: image.lm2:29896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29896) · [gl.xml:17432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05a7580b85aba4ca).

  <a id="reading-method-capi_05a7580b85aba4ca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29909)

  **Call shape [`glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29909):**

  ```lm2
  image.gpu\sdl\glMakeImageHandleResidentNV(input_handle input_access)
  ```

  Source: [SDL_opengl_glext.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9903) · [LMX adapter: image.lm2:29896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29896) · [gl.xml:17437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c19b5d4ff539785).

  <a id="reading-method-capi_3c19b5d4ff539785"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `params`, `value` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Texture/sampler pairs, pass, first slot and binding/object count. |

- [`image.gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L43641)

  Binds texture-sampler pairs for use on the compute shader.

  **Call shape [`SDL_BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L43641):**

  ```lm2
  image.gpu\sdl\BindGPUComputeSamplers(input_compute_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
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

  Source: [SDL_gpu.h:3722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3722) · [LMX adapter: image.lm2:43630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43630) · [SDL_gpu.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3744) · [LMX adapter: image.lm2:43630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64fbe637ed7a6f44).

  <a id="reading-method-capi_64fbe637ed7a6f44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L44330)

  Binds texture-sampler pairs for use on the fragment shader.

  **Call shape [`SDL_BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L44330):**

  ```lm2
  image.gpu\sdl\BindGPUFragmentSamplers(input_render_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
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

  Source: [SDL_gpu.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3468) · [LMX adapter: image.lm2:44319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44319) · [SDL_gpu.h:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3490) · [LMX adapter: image.lm2:44319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f742f57bdbca2f51).

  <a id="reading-method-capi_f742f57bdbca2f51"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L44339)

  Binds texture-sampler pairs for use on the vertex shader.

  **Call shape [`SDL_BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L44339):**

  ```lm2
  image.gpu\sdl\BindGPUVertexSamplers(input_render_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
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

  Source: [SDL_gpu.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3389) · [LMX adapter: image.lm2:44319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44319) · [SDL_gpu.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3411) · [LMX adapter: image.lm2:44319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c0792e9d1a3f7fc).

  <a id="reading-method-capi_5c0792e9d1a3f7fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L9774)

  **Call shape [`glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L9774):**

  ```lm2
  image.gpu\sdl\glBindSampler(input_unit input_sampler)
  ```

  Source: [SDL_opengl_glext.h:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1873) · [LMX adapter: image.lm2:9768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9768) · [glBindSampler.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSampler.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fda5900722909be6).

  <a id="reading-method-capi_fda5900722909be6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L39906)

  **Call shape [`glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L39906):**

  ```lm2
  image.gpu\sdl\glBindSamplers(input_first input_count input_samplers)
  ```

  Source: [SDL_opengl_glext.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2852) · [LMX adapter: image.lm2:39897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39897) · [glBindSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSamplers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb5cdab2eb0865d5).

  <a id="reading-method-capi_cb5cdab2eb0865d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6360)

  **Call shape [`glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6360):**

  ```lm2
  image.gpu\sdl\glBindTextureUnitParameterEXT(input_unit input_value)
  ```

  Source: [SDL_opengl_glext.h:9314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9314) · [LMX adapter: image.lm2:6354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6354) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11de87cadf548f16).

  <a id="reading-method-capi_11de87cadf548f16"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34048)

  **Call shape [`glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34048):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterIiv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1881) · [LMX adapter: image.lm2:34036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34036) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173e6b147a0c3e14).

  <a id="reading-method-capi_173e6b147a0c3e14"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34074)

  **Call shape [`glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34074):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterIivEXT(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2119) · [LMX adapter: image.lm2:34062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34062) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd1e938962992119).

  <a id="reading-method-capi_cd1e938962992119"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34084)

  **Call shape [`glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34084):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterIivOES(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-616) · [LMX adapter: image.lm2:34062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34062) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84738d7eb22d6582).

  <a id="reading-method-capi_84738d7eb22d6582"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34386)

  **Call shape [`glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34386):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterIuiv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1883) · [LMX adapter: image.lm2:34374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34374) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba7c10d0faab1a27).

  <a id="reading-method-capi_ba7c10d0faab1a27"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34402)

  **Call shape [`glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34402):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterIuivEXT(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2120) · [LMX adapter: image.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34390) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b19ff8bff8ec52a8).

  <a id="reading-method-capi_b19ff8bff8ec52a8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34412)

  **Call shape [`glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34412):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterIuivOES(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-617) · [LMX adapter: image.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34390) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f619acd972a6f594).

  <a id="reading-method-capi_f619acd972a6f594"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L33670)

  **Call shape [`glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L33670):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameterfv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1882) · [LMX adapter: image.lm2:33658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33658) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a466e07df63c67f6).

  <a id="reading-method-capi_a466e07df63c67f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34058)

  **Call shape [`glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34058):**

  ```lm2
  image.gpu\sdl\glGetSamplerParameteriv(input_sampler input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1880) · [LMX adapter: image.lm2:34036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34036) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16926a1ac743e64e).

  <a id="reading-method-capi_16926a1ac743e64e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L9628)

  **Call shape [`glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L9628):**

  ```lm2
  image.gpu\sdl\glIsSampler(input_sampler)
  ```

  <a id="worked-capi_e3f3984576eaa08b"></a>
  **LMX example · `glIsSampler`**

  Collect the inputs of `glIsSampler` in one method description.

  ```lm2
  ReadGlIsSampler:
      sampler :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glIsSampler(sampler)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1872) · [LMX adapter: image.lm2:9623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9623) · [glIsSampler.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSampler.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f3984576eaa08b).

  <a id="reading-method-capi_e3f3984576eaa08b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `count`, `n` | Consecutive binding count or number of objects to check. |
| `handle`, `residences` | Bindless handle and output texture-residency flags. |

- [`image.gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L6297)

  texture_border_clamp

  **Call shape [`glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L6297):**

  ```lm2
  image.gpu\sdl\glActiveTexture(input_texture)
  ```

  <a id="worked-capi_7d8d2d8066da3a42"></a>
  **LMX example · `glActiveTexture`**

  Count calls to `glActiveTexture` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glActiveTexture(texture)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2704) · [LMX adapter: image.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6289) · [SDL_opengl.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2709) · [LMX adapter: image.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8d2d8066da3a42).

  <a id="reading-method-capi_7d8d2d8066da3a42"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L6305)

  GL_ARB_multitexture (ARB extension 1 and OpenGL 1.2.1)

  **Call shape [`glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L6305):**

  ```lm2
  image.gpu\sdl\glActiveTextureARB(input_texture)
  ```

  Source: [SDL_opengl.h:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2913) · [LMX adapter: image.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6289) · [SDL_opengl.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2957) · [LMX adapter: image.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fdf28983e80d5af).

  <a id="reading-method-capi_4fdf28983e80d5af"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L29594)

  **Call shape [`glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L29594):**

  ```lm2
  image.gpu\sdl\glAreTexturesResident(input_n input_textures input_residences)
  ```

  Source: [SDL_opengl.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1356) · [LMX adapter: image.lm2:29584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29584) · [glAreTexturesResident.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAreTexturesResident.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63ab095e07acc3ff).

  <a id="reading-method-capi_63ab095e07acc3ff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L29580)

  **Call shape [`glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L29580):**

  ```lm2
  image.gpu\sdl\glAreTexturesResidentEXT(input_n input_textures input_residences)
  ```

  Source: [SDL_opengl_glext.h:8860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8860) · [LMX adapter: image.lm2:29571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29571) · [gl.xml:7350](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_863b361a8dbc0b8d).

  <a id="reading-method-capi_863b361a8dbc0b8d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L15429)

  **Call shape [`glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L15429):**

  ```lm2
  image.gpu\sdl\glBindMultiTextureEXT(input_texunit input_target input_texture)
  ```

  Source: [SDL_opengl_glext.h:7392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7392) · [LMX adapter: image.lm2:15421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15421) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55744567f833ef51).

  <a id="reading-method-capi_55744567f833ef51"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L22529)

  **Call shape [`glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L22529):**

  ```lm2
  image.gpu\sdl\glBindTexture(input_target input_texture)
  ```

  Source: [SDL_opengl.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1350) · [LMX adapter: image.lm2:22519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22519) · [glBindTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_187af6af0897d6b8).

  <a id="reading-method-capi_187af6af0897d6b8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L22515)

  **Call shape [`glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L22515):**

  ```lm2
  image.gpu\sdl\glBindTextureEXT(input_target input_texture)
  ```

  Source: [SDL_opengl_glext.h:8861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8861) · [LMX adapter: image.lm2:22505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22505) · [glBindTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fab96b2e1e02b0e1).

  <a id="reading-method-capi_fab96b2e1e02b0e1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L9784)

  **Call shape [`glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L9784):**

  ```lm2
  image.gpu\sdl\glBindTextureUnit(input_unit input_texture)
  ```

  Source: [SDL_opengl_glext.h:3085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3085) · [LMX adapter: image.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9778) · [glBindTextureUnit.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTextureUnit.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_662254826485dc54).

  <a id="reading-method-capi_662254826485dc54"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L39926)

  **Call shape [`glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L39926):**

  ```lm2
  image.gpu\sdl\glBindTextures(input_first input_count input_textures)
  ```

  Source: [SDL_opengl_glext.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2851) · [LMX adapter: image.lm2:39910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39910) · [glBindTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_369407a3f1e90e58).

  <a id="reading-method-capi_369407a3f1e90e58"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L6312)

  **Call shape [`glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L6312):**

  ```lm2
  image.gpu\sdl\glClientActiveTexture(input_texture)
  ```

  Source: [SDL_opengl.h:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2711) · [LMX adapter: image.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6289) · [glClientActiveTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClientActiveTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ec23cef59327869).

  <a id="reading-method-capi_8ec23cef59327869"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L6319)

  **Call shape [`glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L6319):**

  ```lm2
  image.gpu\sdl\glClientActiveTextureARB(input_texture)
  ```

  Source: [SDL_opengl.h:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2958) · [LMX adapter: image.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6289) · [glClientActiveTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClientActiveTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dfbb8d1e36a977e).

  <a id="reading-method-capi_9dfbb8d1e36a977e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8574)

  **Call shape [`glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8574):**

  ```lm2
  image.gpu\sdl\glIsTextureHandleResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3241) · [LMX adapter: image.lm2:8559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8559) · [gl.xml:17088](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ce36636dab56650).

  <a id="reading-method-capi_6ce36636dab56650"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8579)

  **Call shape [`glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8579):**

  ```lm2
  image.gpu\sdl\glIsTextureHandleResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9909) · [LMX adapter: image.lm2:8559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8559) · [gl.xml:17092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c70e5b83a9cea32a).

  <a id="reading-method-capi_c70e5b83a9cea32a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8598)

  **Call shape [`glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8598):**

  ```lm2
  image.gpu\sdl\glMakeTextureHandleNonResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3233) · [LMX adapter: image.lm2:8583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8583) · [gl.xml:17451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89a940c75d2dfde1).

  <a id="reading-method-capi_89a940c75d2dfde1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8603)

  **Call shape [`glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8603):**

  ```lm2
  image.gpu\sdl\glMakeTextureHandleNonResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9901) · [LMX adapter: image.lm2:8583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8583) · [gl.xml:17455](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8609e2917c19863b).

  <a id="reading-method-capi_8609e2917c19863b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8608)

  **Call shape [`glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8608):**

  ```lm2
  image.gpu\sdl\glMakeTextureHandleResidentARB(input_handle)
  ```

  Source: [SDL_opengl_glext.h:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3232) · [LMX adapter: image.lm2:8583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8583) · [gl.xml:17459](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f6d26bcd7940170).

  <a id="reading-method-capi_3f6d26bcd7940170"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8613)

  **Call shape [`glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8613):**

  ```lm2
  image.gpu\sdl\glMakeTextureHandleResidentNV(input_handle)
  ```

  Source: [SDL_opengl_glext.h:9900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9900) · [LMX adapter: image.lm2:8583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8583) · [gl.xml:17463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17463)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_436d4ebf545b6ab3).

  <a id="reading-method-capi_436d4ebf545b6ab3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `v`, `coords` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture` | Texture unit or object whose coordinates are set/read. |

- [`image.gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L12322)

  **Call shape [`glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L12322):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1bOES(input_texture input_s)
  ```

  Source: [SDL_opengl_glext.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5378) · [LMX adapter: image.lm2:12315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12315) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7da5da1c394f6044).

  <a id="reading-method-capi_7da5da1c394f6044"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L24893)

  **Call shape [`glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L24893):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5379) · [LMX adapter: image.lm2:24886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_001efa16009f6674).

  <a id="reading-method-capi_001efa16009f6674"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L12440)

  **Call shape [`glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L12440):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1d(input_target input_s)
  ```

  <a id="worked-capi_5344e82c447862b9"></a>
  **LMX example · `glMultiTexCoord1d`**

  Count calls to `glMultiTexCoord1d` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glMultiTexCoord1d(target s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2727) · [LMX adapter: image.lm2:12430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12430) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5344e82c447862b9).

  <a id="reading-method-capi_5344e82c447862b9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L12449)

  **Call shape [`glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L12449):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1dARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2959) · [LMX adapter: image.lm2:12430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12430) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdee9cd9dca630c1).

  <a id="reading-method-capi_cdee9cd9dca630c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L25015)

  **Call shape [`glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L25015):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2729) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c7f471fd6431e1e).

  <a id="reading-method-capi_5c7f471fd6431e1e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L25024)

  **Call shape [`glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L25024):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2960) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1167ed2643c1a258).

  <a id="reading-method-capi_1167ed2643c1a258"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L17746)

  **Call shape [`glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L17746):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1f(input_target input_s)
  ```

  Source: [SDL_opengl.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2731) · [LMX adapter: image.lm2:17736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17736) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ca2c82b61ec9e04).

  <a id="reading-method-capi_4ca2c82b61ec9e04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L17755)

  **Call shape [`glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L17755):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1fARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2961) · [LMX adapter: image.lm2:17736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17736) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be53934328a12701).

  <a id="reading-method-capi_be53934328a12701"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L25383)

  **Call shape [`glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L25383):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2733) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1923e16917c0fc0).

  <a id="reading-method-capi_f1923e16917c0fc0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L25392)

  **Call shape [`glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L25392):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2962) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba412fd0e12bc438).

  <a id="reading-method-capi_ba412fd0e12bc438"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L18043)

  **Call shape [`glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L18043):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1hNV(input_target input_s)
  ```

  Source: [SDL_opengl_glext.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10605) · [LMX adapter: image.lm2:18036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18036) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8eec9127e0a828a).

  <a id="reading-method-capi_d8eec9127e0a828a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L25458)

  **Call shape [`glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L25458):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10606) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5199c84cb4f8bdd2).

  <a id="reading-method-capi_5199c84cb4f8bdd2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L18304)

  **Call shape [`glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L18304):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1i(input_target input_s)
  ```

  Source: [SDL_opengl.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2735) · [LMX adapter: image.lm2:18294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18294) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fde5fa682fb7af9c).

  <a id="reading-method-capi_fde5fa682fb7af9c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L18313)

  **Call shape [`glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L18313):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1iARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2963) · [LMX adapter: image.lm2:18294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18294) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1f4a33e72bfcf60).

  <a id="reading-method-capi_b1f4a33e72bfcf60"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L25602)

  **Call shape [`glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L25602):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2737) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b47a6a667b97c47c).

  <a id="reading-method-capi_b47a6a667b97c47c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L25611)

  **Call shape [`glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L25611):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2964) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_097b559f7fc140bb).

  <a id="reading-method-capi_097b559f7fc140bb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L20517)

  **Call shape [`glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L20517):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1s(input_target input_s)
  ```

  Source: [SDL_opengl.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2739) · [LMX adapter: image.lm2:20507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20507) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43c3dc492d272370).

  <a id="reading-method-capi_43c3dc492d272370"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L20526)

  **Call shape [`glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L20526):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1sARB(input_target input_s)
  ```

  Source: [SDL_opengl.h:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2965) · [LMX adapter: image.lm2:20507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20507) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1adc93321f4cb5e).

  <a id="reading-method-capi_c1adc93321f4cb5e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L25758)

  **Call shape [`glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L25758):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2741) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f69447d3395c9b1).

  <a id="reading-method-capi_7f69447d3395c9b1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L25767)

  **Call shape [`glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L25767):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2966) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc3cd4095f13c47).

  <a id="reading-method-capi_afc3cd4095f13c47"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L17503)

  **Call shape [`glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L17503):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1xOES(input_texture input_s)
  ```

  Source: [SDL_opengl_glext.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5590) · [LMX adapter: image.lm2:17496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17496) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0ace90067a32b9).

  <a id="reading-method-capi_bb0ace90067a32b9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L25129)

  **Call shape [`glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L25129):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord1xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5591) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d45448f265e6b1f).

  <a id="reading-method-capi_7d45448f265e6b1f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L12335)

  **Call shape [`glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L12335):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2bOES(input_texture input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5380) · [LMX adapter: image.lm2:12327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12327) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d01829cfa7a3544).

  <a id="reading-method-capi_7d01829cfa7a3544"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L24899)

  **Call shape [`glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L24899):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5381) · [LMX adapter: image.lm2:24886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7b35dcda3587ed9).

  <a id="reading-method-capi_e7b35dcda3587ed9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L12478)

  **Call shape [`glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L12478):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2d(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2743) · [LMX adapter: image.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12466) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01e6b0005f1b8722).

  <a id="reading-method-capi_01e6b0005f1b8722"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L12489)

  **Call shape [`glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L12489):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2dARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2967) · [LMX adapter: image.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12466) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e52c898afef0e5b).

  <a id="reading-method-capi_1e52c898afef0e5b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L25033)

  **Call shape [`glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L25033):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2745) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a283adfcefa3e924).

  <a id="reading-method-capi_a283adfcefa3e924"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L44993)

  Copy a portion of the texture to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L44993):**

  ```lm2
  image.gpu\sdl\RenderTexture(input_renderer input_texture input_srcrect input_dstrect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTextureRotated
  sa: SDL_RenderTextureTiled

  </details>

  **C implementation:** [SDL_render.c:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4078)

  Source: [SDL_render.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2258) · [LMX adapter: image.lm2:44981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44981) · [SDL_render.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2278) · [LMX adapter: image.lm2:44981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9a15e3a833c66b6).

  <a id="reading-method-capi_e9a15e3a833c66b6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L44955)

  Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L44955):**

  ```lm2
  image.gpu\sdl\RenderTexture9Grid(input_renderer input_texture input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_dstrect)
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

  Source: [SDL_render.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2368) · [LMX adapter: image.lm2:44934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44934) · [SDL_render.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2401) · [LMX adapter: image.lm2:44934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd8a33304f1022f8).

  <a id="reading-method-capi_bd8a33304f1022f8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L44929)

  Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L44929):**

  ```lm2
  image.gpu\sdl\RenderTexture9GridTiled(input_renderer input_texture input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_dstrect input_tileScale)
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

  Source: [SDL_render.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2403) · [LMX adapter: image.lm2:44905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44905) · [SDL_render.h:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2439) · [LMX adapter: image.lm2:44905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44905)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0819b3e91e9479).

  <a id="reading-method-capi_6f0819b3e91e9479"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L45017)

  Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L45017):**

  ```lm2
  image.gpu\sdl\RenderTextureAffine(input_renderer input_texture input_srcrect input_origin input_right input_down)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: You may only call this function from the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **C implementation:** [SDL_render.c:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4117)

  Source: [SDL_render.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2311) · [LMX adapter: image.lm2:44998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44998) · [SDL_render.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2337) · [LMX adapter: image.lm2:44998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44998)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ab100cf852d2197).

  <a id="reading-method-capi_5ab100cf852d2197"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L45043)

  Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L45043):**

  ```lm2
  image.gpu\sdl\RenderTextureRotated(input_renderer input_texture input_srcrect input_dstrect input_angle input_center input_flip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **C implementation:** [SDL_render.c:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4232)

  Source: [SDL_render.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2280) · [LMX adapter: image.lm2:45022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45022) · [SDL_render.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2306) · [LMX adapter: image.lm2:45022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45022)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f02acc166f37e90c).

  <a id="reading-method-capi_f02acc166f37e90c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L44976)

  Tile a portion of the texture to the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L44976):**

  ```lm2
  image.gpu\sdl\RenderTextureTiled(input_renderer input_texture input_srcrect input_scale input_dstrect)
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

  Source: [SDL_render.h:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2341) · [LMX adapter: image.lm2:44960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44960) · [SDL_render.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2366) · [LMX adapter: image.lm2:44960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97feda4e31d32c1b).

  <a id="reading-method-capi_97feda4e31d32c1b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L44521)

  Set the texture addressing mode used in SDL_RenderGeometry().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L44521):**

  ```lm2
  image.gpu\sdl\SetRenderTextureAddressMode(input_renderer input_u_mode input_v_mode)
  ```

  <a id="worked-capi_7646a9ceda3349c8"></a>
  **LMX example · `SDL_SetRenderTextureAddressMode`**

  Record the answer from `SetRenderTextureAddressMode` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\SetRenderTextureAddressMode(renderer u_mode v_mode)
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

  Source: [SDL_render.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2505) · [LMX adapter: image.lm2:44509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44509) · [SDL_render.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2524) · [LMX adapter: image.lm2:44509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7646a9ceda3349c8).

  <a id="reading-method-capi_7646a9ceda3349c8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L40876)

  **Call shape [`glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L40876):**

  ```lm2
  image.gpu\sdl\glDrawTextureNV(input_texture input_sampler input_x0 input_y0 input_x1 input_y1 input_z input_s0 input_t0 input_s1 input_t1)
  ```

  Source: [SDL_opengl_glext.h:10168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10168) · [LMX adapter: image.lm2:40860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40860) · [gl.xml:11637](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11637)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a233b32bd1a00728).

  <a id="reading-method-capi_a233b32bd1a00728"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Texture, mip level and modified region; surface receives a surface for pixel writes. |
| `pixels`, `pitch`, `stride` | Pixel storage and row stride in bytes. Lock returns the address/stride; Update reads the supplied buffer. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | YUV planes and byte stride of each plane; UVplane stores interleaved components. |
| `access`, `layout` | Native-resource access mode and required image layout. |

- [`image.gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L45580)

  Lock a portion of the texture for **write-only** pixel access.

  **Result:** true on success or false if the texture is not valid or was not
  created with `SDL_TEXTUREACCESS_STREAMING`; call SDL_GetError()
  for more information.

  **Call shape [`SDL_LockTexture`](../../docs/core_catalog/bindings/image.lm2#L45580):**

  ```lm2
  image.gpu\sdl\LockTexture(input_texture input_rect input_pixels input_pitch)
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

  Source: [SDL_render.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1396) · [LMX adapter: image.lm2:45563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45563) · [SDL_render.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1426) · [LMX adapter: image.lm2:45563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dfde10da2591cf6).

  <a id="reading-method-capi_0dfde10da2591cf6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L45558)

  Lock a portion of the texture for **write-only** pixel access, and expose it as a SDL surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L45558):**

  ```lm2
  image.gpu\sdl\LockTextureToSurface(input_texture input_rect input_surface)
  ```

  <a id="worked-capi_5f9ba76207d29464"></a>
  **LMX example · `SDL_LockTextureToSurface`**

  Record the answer from `LockTextureToSurface` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\LockTextureToSurface(texture rect surface)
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

  Source: [SDL_render.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1430) · [LMX adapter: image.lm2:45544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45544) · [SDL_render.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1464) · [LMX adapter: image.lm2:45544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f9ba76207d29464).

  <a id="reading-method-capi_5f9ba76207d29464"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L46722)

  Unlock a texture, uploading the changes to video memory, if needed.

  **Call shape [`SDL_UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L46722):**

  ```lm2
  image.gpu\sdl\UnlockTexture(input_texture)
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

  Source: [SDL_render.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1466) · [LMX adapter: image.lm2:46711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46711) · [SDL_render.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1485) · [LMX adapter: image.lm2:46711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46711)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f323dad2575df75).

  <a id="reading-method-capi_8f323dad2575df75"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L45539)

  Update a rectangle within a planar NV12 or NV21 texture with new pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L45539):**

  ```lm2
  image.gpu\sdl\UpdateNVTexture(input_texture input_rect input_Yplane input_Ypitch input_UVplane input_UVpitch)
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

  Source: [SDL_render.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1365) · [LMX adapter: image.lm2:45522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45522) · [SDL_render.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1391) · [LMX adapter: image.lm2:45522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ffcb8b6d028dc3be).

  <a id="reading-method-capi_ffcb8b6d028dc3be"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L45491)

  Update the given texture rectangle with new pixel data.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L45491):**

  ```lm2
  image.gpu\sdl\UpdateTexture(input_texture input_rect input_pixels input_pitch)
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

  Source: [SDL_render.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1295) · [LMX adapter: image.lm2:45477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45477) · [SDL_render.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1327) · [LMX adapter: image.lm2:45477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45477)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50958ef997950b97).

  <a id="reading-method-capi_50958ef997950b97"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L45517)

  Update a rectangle within a planar YV12 or IYUV texture with new pixel data.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L45517):**

  ```lm2
  image.gpu\sdl\UpdateYUVTexture(input_texture input_rect input_Yplane input_Ypitch input_Uplane input_Upitch input_Vplane input_Vpitch)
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

  Source: [SDL_render.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1329) · [LMX adapter: image.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45496) · [SDL_render.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1359) · [LMX adapter: image.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45496)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6871d052e77aedeb).

  <a id="reading-method-capi_6871d052e77aedeb"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L35488)

  **Call shape [`glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L35488):**

  ```lm2
  image.gpu\sdl\glMapTexture2DINTEL(input_texture input_level input_access input_stride input_layout)
  ```

  Source: [SDL_opengl_glext.h:9590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9590) · [LMX adapter: image.lm2:35475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35475) · [gl.xml:17670](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17670)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6eaeaa8cfb846d53).

  <a id="reading-method-capi_6eaeaa8cfb846d53"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L44504)

  Set default scale mode for new textures for given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L44504):**

  ```lm2
  image.gpu\sdl\SetDefaultTextureScaleMode(input_renderer input_scale_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a renderer is created, scale_mode defaults to SDL_SCALEMODE_LINEAR.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_GetDefaultTextureScaleMode

  </details>

  **C implementation:** [SDL_render.c:6065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6065)

  Source: [SDL_render.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2886) · [LMX adapter: image.lm2:44495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44495) · [SDL_render.h:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2902) · [LMX adapter: image.lm2:44495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73de293b42ea9191).

  <a id="reading-method-capi_73de293b42ea9191"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L43956)

  Sets an arbitrary string constant to label a texture.

  **Call shape [`SDL_SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L43956):**

  ```lm2
  image.gpu\sdl\SetGPUTextureName(input_device input_texture input_text)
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

  Source: [SDL_gpu.h:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2961) · [LMX adapter: image.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43947) · [SDL_gpu.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2979) · [LMX adapter: image.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1ffa5bbbcfc3053).

  <a id="reading-method-capi_d1ffa5bbbcfc3053"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L45354)

  Set an additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L45354):**

  ```lm2
  image.gpu\sdl\SetTextureAlphaMod(input_texture input_alpha)
  ```

  <a id="worked-capi_255fc04d8077bb72"></a>
  **LMX example · `SDL_SetTextureAlphaMod`**

  Record the answer from `SetTextureAlphaMod` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\SetTextureAlphaMod(texture alpha)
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

  Source: [SDL_render.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1133) · [LMX adapter: image.lm2:45345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45345) · [SDL_render.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1157) · [LMX adapter: image.lm2:45345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45345)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_255fc04d8077bb72).

  <a id="reading-method-capi_255fc04d8077bb72"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L45384)

  Set an additional alpha value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L45384):**

  ```lm2
  image.gpu\sdl\SetTextureAlphaModFloat(input_texture input_alpha)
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

  Source: [SDL_render.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1159) · [LMX adapter: image.lm2:45375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45375) · [SDL_render.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1183) · [LMX adapter: image.lm2:45375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_803a2dbf4618f3a0).

  <a id="reading-method-capi_803a2dbf4618f3a0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L45326)

  Set the blend mode for a texture, used by SDL_RenderTexture().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L45326):**

  ```lm2
  image.gpu\sdl\SetTextureBlendMode(input_texture input_blendMode)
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

  Source: [SDL_render.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1221) · [LMX adapter: image.lm2:45317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45317) · [SDL_render.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1241) · [LMX adapter: image.lm2:45317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e15f8ea04ba47e57).

  <a id="reading-method-capi_e15f8ea04ba47e57"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L45370)

  Set an additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L45370):**

  ```lm2
  image.gpu\sdl\SetTextureColorMod(input_texture input_r input_g input_b)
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

  Source: [SDL_render.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1033) · [LMX adapter: image.lm2:45359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45359) · [SDL_render.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1060) · [LMX adapter: image.lm2:45359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5376899b42fc693c).

  <a id="reading-method-capi_5376899b42fc693c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L45400)

  Set an additional color value multiplied into render copy operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L45400):**

  ```lm2
  image.gpu\sdl\SetTextureColorModFloat(input_texture input_r input_g input_b)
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

  Source: [SDL_render.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1063) · [LMX adapter: image.lm2:45389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45389) · [SDL_render.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1090) · [LMX adapter: image.lm2:45389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa42955623817226).

  <a id="reading-method-capi_aa42955623817226"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L45428)

  Set the palette used by a texture.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L45428):**

  ```lm2
  image.gpu\sdl\SetTexturePalette(input_texture input_palette)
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

  Source: [SDL_render.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-996) · [LMX adapter: image.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45419) · [SDL_render.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1016) · [LMX adapter: image.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ce660aa52236fa3).

  <a id="reading-method-capi_2ce660aa52236fa3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L45340)

  Set the scale mode used for texture scale operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L45340):**

  ```lm2
  image.gpu\sdl\SetTextureScaleMode(input_texture input_scaleMode)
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

  Source: [SDL_render.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1259) · [LMX adapter: image.lm2:45331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45331) · [SDL_render.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1277) · [LMX adapter: image.lm2:45331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45331)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a94df8c6ad2e0cd2).

  <a id="reading-method-capi_a94df8c6ad2e0cd2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21912)

  **Call shape [`glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21912):**

  ```lm2
  image.gpu\sdl\glDetailTexFuncSGIS(input_target input_n input_points)
  ```

  Source: [SDL_opengl_glext.h:12374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12374) · [LMX adapter: image.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21903) · [gl.xml:11066](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11066)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1665f86525715b0d).

  <a id="reading-method-capi_1665f86525715b0d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L14133)

  **Call shape [`glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L14133):**

  ```lm2
  image.gpu\sdl\glExtTexObjectStateOverrideiQCOM(input_target input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3863) · [LMX adapter: image.lm2:14125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3e5786d56c81afb).

  <a id="reading-method-capi_b3e5786d56c81afb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |

- [`image.gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13208)

  **Call shape [`glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13208):**

  ```lm2
  image.gpu\sdl\glMultiTexBufferEXT(input_texunit input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_6cce9c0c99addc1d"></a>
  **LMX example · `glMultiTexBufferEXT`**

  Count calls to `glMultiTexBufferEXT` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glMultiTexBufferEXT(texunit target internalformat buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7490) · [LMX adapter: image.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13199) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cce9c0c99addc1d).

  <a id="reading-method-capi_6cce9c0c99addc1d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-state"></a>
### Texture state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `mode` | Texture to inspect or prepare mipmaps for, and the selected preparation mode. |

- [`image.gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L5737)

  **Call shape [`glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L5737):**

  ```lm2
  image.gpu\sdl\glApplyTextureEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:8035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8035) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [gl.xml:7326](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_312bafccaf79e76e).

  <a id="reading-method-capi_312bafccaf79e76e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L9722)

  **Call shape [`glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L9722):**

  ```lm2
  image.gpu\sdl\glIsTexture(input_texture)
  ```

  <a id="worked-capi_243084fa425571c5"></a>
  **LMX example · `glIsTexture`**

  Collect the inputs of `glIsTexture` in one method description.

  ```lm2
  ReadGlIsTexture:
      texture :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_GLAPIENTRY
      run:
          return: image.gpu\sdl\glIsTexture(texture)
  ```

  Calling `run` yields a `GLAPI_GLboolean_GLAPIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1360) · [LMX adapter: image.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9717) · [glIsTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_243084fa425571c5).

  <a id="reading-method-capi_243084fa425571c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L9713)

  **Call shape [`glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L9713):**

  ```lm2
  image.gpu\sdl\glIsTextureEXT(input_texture)
  ```

  Source: [SDL_opengl_glext.h:8864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8864) · [LMX adapter: image.lm2:9708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9708) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0977986f859a7b11).

  <a id="reading-method-capi_0977986f859a7b11"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src1`, `src2`, `output` | Two preceding frames in chronological order and the output-frame texture. All three textures share dimensions/format; the base mip level is used. |
| `scaleFactor` | Prediction time beyond src2 measured in src1→src2 intervals: 1.0 advances one interval, 0.5 half an interval. The value must be nonzero. |

- [`image.gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L41520)

  **Call shape [`glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L41520):**

  ```lm2
  image.gpu\sdl\glExtrapolateTex2DQCOM(input_src1 input_src2 input_output input_scaleFactor)
  ```

  <a id="worked-capi_eec9a79225fb4d8f"></a>
  **LMX example · `glExtrapolateTex2DQCOM`**

  Count calls to `glExtrapolateTex2DQCOM` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glExtrapolateTex2DQCOM(src1 src2 output scaleFactor)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengles2_gl2ext.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3887) · [LMX adapter: image.lm2:41511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41511) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eec9a79225fb4d8f).

  <a id="reading-method-capi_eec9a79225fb4d8f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
