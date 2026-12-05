# Textures, images and samplers — 1

Textures, images and samplers — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\SDL_BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43748) — Binds storage textures as readonly for use on the compute pipeline.
- [`image\gpu\SDL_BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43793) — Binds storage textures for use on the fragment shader.
- [`image\gpu\SDL_BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43880) — Binds storage textures for use on the vertex shader.
- [`image\gpu\SDL_CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44035) — Calculate the size in bytes of a texture format with dimensions.
- [`image\gpu\SDL_CreateGPUSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44715) — Creates a sampler object to be used when binding textures in a graphics workflow.
- [`image\gpu\SDL_CreateGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44741) — Creates a texture object to be used in graphics or compute workflows.
- [`image\gpu\SDL_CreateTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44983) — Create a texture for a rendering context.
- [`image\gpu\SDL_CreateTextureFromSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44999) — Create a texture from an existing surface.
- [`image\gpu\SDL_CreateTextureWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45012) — Create a texture for a rendering context with the specified properties.
- [`image\gpu\SDL_DestroyTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45415) — Destroy the specified texture.
- [`image\gpu\SDL_GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46145) — Obtains the texel block size for a texture format.
- [`image\gpu\SDL_GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46157) — Determines whether a texture format is supported for a given type and usage.
- [`image\gpu\SDL_GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46172) — Determines if a sample count for a texture format is supported.
- [`image\gpu\SDL_GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46275) — Generates mipmaps for the given texture.
- [`image\gpu\SDL_GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47384) — Get the GPU texture format corresponding to an SDL pixel format.
- [`image\gpu\SDL_GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48958) — Get the SDL pixel format corresponding to a GPU texture format.
- [`image\gpu\SDL_GetTextureSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50124) — Get the size of a texture, as floating point values.
- [`image\gpu\SDL_ReleaseGPUSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52998) — Frees the given sampler as soon as it is safe to do so.
- [`image\gpu\SDL_ReleaseGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53024) — Frees the given texture as soon as it is safe to do so.
- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62194)
- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63874)
- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67229)
- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67347)
- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68059)
- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68134)
- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68147)
- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69677)
- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69712)
- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69739)
- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72455)
- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72496)
- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72509)
- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72599)
- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72611)
- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72623)
- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72636)
- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72648)
- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75069)
- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75084)
- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75099)
- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75942)
- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75956)
- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76184)
- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76197)
- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77573)
- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77587)
- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77601)
- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77615)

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

- [`image\gpu\SDL_BlitGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43895) — Blits from a source texture region to a destination texture region.
- [`image\gpu\SDL_CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44474) — Performs a texture-to-texture copy.
- [`image\gpu\SDL_DownloadFromGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45541) — Copies data from a texture to a transfer buffer on the GPU timeline.
- [`image\gpu\SDL_GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47039) — Get default texture scale mode of the given renderer.
- [`image\gpu\SDL_GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49494) — Get the texture addressing mode used in SDL_RenderGeometry().
- [`image\gpu\SDL_GetTextureAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50018) — Get the additional alpha value multiplied into render copy operations.
- [`image\gpu\SDL_GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50031) — Get the additional alpha value multiplied into render copy operations.
- [`image\gpu\SDL_GetTextureBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50044) — Get the blend mode used for texture copy operations.
- [`image\gpu\SDL_GetTextureColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50057) — Get the additional color value multiplied into render copy operations.
- [`image\gpu\SDL_GetTextureColorModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50072) — Get the additional color value multiplied into render copy operations.
- [`image\gpu\SDL_GetTexturePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50087) — Get the palette used by a texture.
- [`image\gpu\SDL_GetTextureProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50099) — Get the properties associated with a texture.
- [`image\gpu\SDL_GetTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50111) — Get the scale mode used for texture scale operations.
- [`image\gpu\SDL_UploadToGPUTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56636) — Uploads data from a transfer buffer to a texture.
- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61977)
- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61995)
- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62013)
- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63900)
- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63916)
- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63932)
- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63954)
- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65378)
- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65397)
- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65417)
- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65438)
- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65457)
- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65478)
- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65501)
- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65519)
- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65537)
- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65556)
- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65575)
- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65595)
- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65615)
- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65635)
- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65653)
- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65671)
- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65691)
- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65711)
- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65733)
- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65755)
- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65777)
- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65796)
- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65816)
- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65837)
- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65855)
- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65874)
- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65894)
- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65915)
- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65937)
- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66358)
- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66384)
- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66410)
- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66436)
- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66462)
- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66481)
- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66501)
- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66519)
- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66539)
- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66605)
- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66623)
- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66641)
- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66660)
- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66679)
- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66696)
- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66713)
- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66732)
- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66751)
- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66771)
- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66791)
- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66811)
- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66830)
- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66850)
- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66865)
- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66882)
- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66900)
- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66919)
- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66939)
- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66959)
- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69726)
- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70627)
- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70643)
- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70665)
- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73389)
- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73404)
- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73418)
- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73432)
- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73447)
- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73462)
- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73671)
- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74323)
- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74339)
- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74355)
- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74369)
- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75039)
- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75054)
- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75114)
- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75131)
- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75147)
- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75163)
- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75178)
- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75193)
- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75208)
- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77381)
- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77491)
- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77504)
- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77517)
- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77531)
- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77545)
- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77559)
- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77629)
- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77645)
- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77660)
- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77675)
- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77690)
- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77704)
- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77718)
- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77732)
- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77746)
- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77760)
- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77774)
- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77788)
- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77802)
- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77816)
- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77830)
- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77842)
- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77854)
- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77866)
- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77883)
- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77900)
- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77915)
- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77931)
- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77946)
- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77962)
- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77976)
- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77991)
- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78005)
- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78020)
- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78034)
- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78049)
- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78063)
- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78078)
- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78091)
- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78104)
- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78117)
- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79219)
- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79234)
- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79587)
- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79604)
- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80011)
- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80025)
- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80039)
- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80053)
- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80577)
- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80590)
- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80794)
- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80806)
- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81271)
- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81859)
- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81871)
- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81883)
- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81896)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `params`, `value` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Texture/sampler pairs, pass, first slot and binding/object count. |

- [`image\gpu\SDL_BindGPUComputeSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43718) — Binds texture-sampler pairs for use on the compute shader.
- [`image\gpu\SDL_BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43763) — Binds texture-sampler pairs for use on the fragment shader.
- [`image\gpu\SDL_BindGPUVertexSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43850) — Binds texture-sampler pairs for use on the vertex shader.
- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62155)
- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62168)
- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62247)
- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77104)
- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77118)
- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77132)
- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77146)
- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77160)
- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77174)
- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77188)
- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77202)
- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81065)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `count`, `n` | Consecutive binding count or number of objects to check. |
| `handle`, `residences` | Bindless handle and output texture-residency flags. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61116)
- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61128)
- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61301)
- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61315)
- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62053)
- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62208)
- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62221)
- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62234)
- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62260)
- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63976)
- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63988)
- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81161)
- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81173)
- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81934)
- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81946)
- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81958)
- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81970)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `v`, `coords` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture` | Texture unit or object whose coordinates are set/read. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83631)
- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83644)
- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83657)
- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83670)
- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83683)
- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83696)
- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83709)
- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83722)
- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83735)
- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83748)
- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83761)
- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83774)
- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83787)
- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83800)
- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83813)
- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83826)
- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83839)
- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83852)
- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83865)
- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83878)
- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83891)
- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83904)
- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83917)
- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83931)
- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83944)
- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83958)
- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83972)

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

- [`image\gpu\SDL_RenderTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53453) — Copy a portion of the texture to the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderTexture9Grid`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53468) — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderTexture9GridTiled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53488) — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderTextureAffine`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53509) — Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.
- [`image\gpu\SDL_RenderTextureRotated`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53526) — Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.
- [`image\gpu\SDL_RenderTextureTiled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53544) — Tile a portion of the texture to the current rendering target at subpixel precision.
- [`image\gpu\SDL_SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55017) — Set the texture addressing mode used in SDL_RenderGeometry().
- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69559)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Texture, mip level and modified region; surface receives a surface for pixel writes. |
| `pixels`, `pitch`, `stride` | Pixel storage and row stride in bytes. Lock returns the address/stride; Update reads the supplied buffer. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | YUV planes and byte stride of each plane; UVplane stores interleaved components. |
| `access`, `layout` | Native-resource access mode and required image layout. |

- [`image\gpu\SDL_LockTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51715) — Lock a portion of the texture for **write-only** pixel access.
- [`image\gpu\SDL_LockTextureToSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51730) — Lock a portion of the texture for **write-only** pixel access, and expose it as a SDL surface.
- [`image\gpu\SDL_UnlockTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56492) — Unlock a texture, uploading the changes to video memory, if needed.
- [`image\gpu\SDL_UpdateNVTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56544) — Update a rectangle within a planar NV12 or NV21 texture with new pixels.
- [`image\gpu\SDL_UpdateTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56561) — Update the given texture rectangle with new pixel data.
- [`image\gpu\SDL_UpdateYUVTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56602) — Update a rectangle within a planar YV12 or IYUV texture with new pixel data.
- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82373)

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

- [`image\gpu\SDL_SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54237) — Set default scale mode for new textures for given renderer.
- [`image\gpu\SDL_SetGPUTextureName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54440) — Sets an arbitrary string constant to label a texture.
- [`image\gpu\SDL_SetTextureAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55219) — Set an additional alpha value multiplied into render copy operations.
- [`image\gpu\SDL_SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55232) — Set an additional alpha value multiplied into render copy operations.
- [`image\gpu\SDL_SetTextureBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55245) — Set the blend mode for a texture, used by SDL_RenderTexture().
- [`image\gpu\SDL_SetTextureColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55258) — Set an additional color value multiplied into render copy operations.
- [`image\gpu\SDL_SetTextureColorModFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55273) — Set an additional color value multiplied into render copy operations.
- [`image\gpu\SDL_SetTexturePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55288) — Set the palette used by a texture.
- [`image\gpu\SDL_SetTextureScaleMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55301) — Set the scale mode used for texture scale operations.
- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68490)
- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70691)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83616)

<a id="family-textures-state"></a>
### Texture state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `mode` | Texture to inspect or prepare mipmaps for, and the selected preparation mode. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61275)
- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81137)
- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81149)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src1`, `src2`, `output` | Two preceding frames in chronological order and the output-frame texture. All three textures share dimensions/format; the base mip level is used. |
| `scaleFactor` | Prediction time beyond src2 measured in src1→src2 intervals: 1.0 advances one interval, 0.5 half an interval. The value must be nonzero. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70719)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
