# Textures, images and samplers — 1

Textures, images and samplers — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L77923) — Binds storage textures as readonly for use on the compute pipeline.
- [`image\gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L77926) — Binds storage textures for use on the fragment shader.
- [`image\gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L77932) — Binds storage textures for use on the vertex shader.
- [`image\gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L77934) — Calculate the size in bytes of a texture format with dimensions.
- [`image\gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L77948) — Creates a sampler object to be used when binding textures in a graphics workflow.
- [`image\gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77950) — Creates a texture object to be used in graphics or compute workflows.
- [`image\gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L77955) — Create a texture for a rendering context.
- [`image\gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L77956) — Create a texture from an existing surface.
- [`image\gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L77957) — Create a texture for a rendering context with the specified properties.
- [`image\gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L77962) — Destroy the specified texture.
- [`image\gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L77979) — Obtains the texel block size for a texture format.
- [`image\gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L77980) — Determines whether a texture format is supported for a given type and usage.
- [`image\gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L77981) — Determines if a sample count for a texture format is supported.
- [`image\gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77982) — Generates mipmaps for the given texture.
- [`image\gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L77991) — Get the GPU texture format corresponding to an SDL pixel format.
- [`image\gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L77994) — Get the SDL pixel format corresponding to a GPU texture format.
- [`image\gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L78025) — Get the size of a texture, as floating point values.
- [`image\gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L78043) — Frees the given sampler as soon as it is safe to do so.
- [`image\gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L78045) — Frees the given texture as soon as it is safe to do so.
- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78365)
- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L78482)
- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L78693)
- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L78702)
- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L78753)
- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L78759)
- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L78760)
- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L78867)
- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L78869)
- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L78871)
- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L79074)
- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L79077)
- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L79078)
- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L79085)
- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L79086)
- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L79087)
- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L79088)
- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L79089)
- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L79257)
- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79258)
- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L79259)
- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L79316)
- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L79317)
- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L79332)
- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L79333)
- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L79429)
- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L79430)
- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L79431)
- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L79432)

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

- [`image\gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77933) — Blits from a source texture region to a destination texture region.
- [`image\gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L77940) — Performs a texture-to-texture copy.
- [`image\gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L77966) — Copies data from a texture to a transfer buffer on the GPU timeline.
- [`image\gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L77984) — Get default texture scale mode of the given renderer.
- [`image\gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L78009) — Get the texture addressing mode used in SDL_RenderGeometry().
- [`image\gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L78017) — Get the additional alpha value multiplied into render copy operations.
- [`image\gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L78018) — Get the additional alpha value multiplied into render copy operations.
- [`image\gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L78019) — Get the blend mode used for texture copy operations.
- [`image\gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L78020) — Get the additional color value multiplied into render copy operations.
- [`image\gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L78021) — Get the additional color value multiplied into render copy operations.
- [`image\gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L78022) — Get the palette used by a texture.
- [`image\gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L78023) — Get the properties associated with a texture.
- [`image\gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L78024) — Get the scale mode used for texture scale operations.
- [`image\gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L78110) — Uploads data from a transfer buffer to a texture.
- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L78349)
- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78350)
- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L78351)
- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L78484)
- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L78485)
- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L78486)
- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L78487)
- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78587)
- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78588)
- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78589)
- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78590)
- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78591)
- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78592)
- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L78593)
- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L78594)
- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L78595)
- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L78596)
- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L78597)
- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L78598)
- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L78599)
- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78600)
- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L78601)
- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78602)
- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L78603)
- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78604)
- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L78605)
- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L78606)
- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78607)
- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78608)
- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78609)
- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78610)
- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78611)
- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78612)
- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78613)
- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78614)
- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78615)
- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L78642)
- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L78643)
- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L78644)
- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L78645)
- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78646)
- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78647)
- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78648)
- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78649)
- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78650)
- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L78654)
- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78655)
- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L78656)
- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78657)
- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78658)
- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78659)
- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78660)
- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78661)
- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78662)
- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78663)
- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L78664)
- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78665)
- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78666)
- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78667)
- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L78668)
- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L78669)
- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L78670)
- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L78671)
- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L78672)
- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L78673)
- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L78870)
- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L78942)
- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L78943)
- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L78944)
- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79139)
- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L79140)
- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L79141)
- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L79142)
- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79143)
- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L79144)
- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79157)
- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79205)
- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L79206)
- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L79207)
- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L79208)
- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79255)
- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L79256)
- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79260)
- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79261)
- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79262)
- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79263)
- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79264)
- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79265)
- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79266)
- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79415)
- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L79423)
- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L79424)
- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L79425)
- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L79426)
- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L79427)
- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L79428)
- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L79433)
- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79434)
- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79435)
- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L79436)
- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L79437)
- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79438)
- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L79439)
- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L79440)
- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79441)
- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L79442)
- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79443)
- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79444)
- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79445)
- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L79446)
- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79447)
- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L79448)
- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L79449)
- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L79450)
- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L79451)
- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79452)
- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79453)
- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79454)
- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79455)
- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L79456)
- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79457)
- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L79458)
- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79459)
- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79460)
- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79461)
- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79462)
- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79463)
- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79464)
- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L79465)
- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L79466)
- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L79467)
- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L79544)
- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L79545)
- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L79568)
- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L79569)
- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L79598)
- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L79599)
- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L79600)
- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L79601)
- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L79640)
- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L79641)
- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79657)
- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79658)
- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L79696)
- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79740)
- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79741)
- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79742)
- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79743)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `params`, `value` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Texture/sampler pairs, pass, first slot and binding/object count. |

- [`image\gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L77921) — Binds texture-sampler pairs for use on the compute shader.
- [`image\gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L77924) — Binds texture-sampler pairs for use on the fragment shader.
- [`image\gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L77930) — Binds texture-sampler pairs for use on the vertex shader.
- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L78362)
- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L78363)
- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78369)
- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L79396)
- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79397)
- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L79398)
- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L79399)
- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79400)
- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L79401)
- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79402)
- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79403)
- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L79679)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `count`, `n` | Consecutive binding count or number of objects to check. |
| `handle`, `residences` | Bindless handle and output texture-residency flags. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L78288)
- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L78289)
- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L78301)
- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L78302)
- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78354)
- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L78366)
- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78367)
- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L78368)
- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L78370)
- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L78488)
- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L78489)
- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79687)
- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79688)
- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79746)
- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79747)
- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L79748)
- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79749)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `v`, `coords` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture` | Texture unit or object whose coordinates are set/read. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L79862)
- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L79863)
- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L79864)
- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L79865)
- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L79866)
- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L79867)
- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L79868)
- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L79869)
- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L79870)
- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L79871)
- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L79872)
- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L79873)
- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L79874)
- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L79875)
- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L79876)
- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L79877)
- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L79878)
- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L79879)
- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L79880)
- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L79881)
- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L79882)
- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L79883)
- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L79884)
- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L79885)
- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L79886)
- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L79887)
- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L79888)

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

- [`image\gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L78066) — Copy a portion of the texture to the current rendering target at subpixel precision.
- [`image\gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L78067) — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- [`image\gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L78068) — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- [`image\gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L78069) — Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.
- [`image\gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L78070) — Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.
- [`image\gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L78071) — Tile a portion of the texture to the current rendering target at subpixel precision.
- [`image\gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L78092) — Set the texture addressing mode used in SDL_RenderGeometry().
- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L78859)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Texture, mip level and modified region; surface receives a surface for pixel writes. |
| `pixels`, `pitch`, `stride` | Pixel storage and row stride in bytes. Lock returns the address/stride; Update reads the supplied buffer. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | YUV planes and byte stride of each plane; UVplane stores interleaved components. |
| `access`, `layout` | Native-resource access mode and required image layout. |

- [`image\gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L78027) — Lock a portion of the texture for **write-only** pixel access.
- [`image\gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L78028) — Lock a portion of the texture for **write-only** pixel access, and expose it as a SDL surface.
- [`image\gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L78104) — Unlock a texture, uploading the changes to video memory, if needed.
- [`image\gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L78106) — Update a rectangle within a planar NV12 or NV21 texture with new pixels.
- [`image\gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L78107) — Update the given texture rectangle with new pixel data.
- [`image\gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L78108) — Update a rectangle within a planar YV12 or IYUV texture with new pixel data.
- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L79775)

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

- [`image\gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L78073) — Set default scale mode for new textures for given renderer.
- [`image\gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L78082) — Sets an arbitrary string constant to label a texture.
- [`image\gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L78095) — Set an additional alpha value multiplied into render copy operations.
- [`image\gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L78096) — Set an additional alpha value multiplied into render copy operations.
- [`image\gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L78097) — Set the blend mode for a texture, used by SDL_RenderTexture().
- [`image\gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L78098) — Set an additional color value multiplied into render copy operations.
- [`image\gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L78099) — Set an additional color value multiplied into render copy operations.
- [`image\gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L78100) — Set the palette used by a texture.
- [`image\gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L78101) — Set the scale mode used for texture scale operations.
- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L78786)
- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L78946)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79861)

<a id="family-textures-state"></a>
### Texture state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `mode` | Texture to inspect or prepare mipmaps for, and the selected preparation mode. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L78299)
- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L79685)
- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L79686)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src1`, `src2`, `output` | Two preceding frames in chronological order and the output-frame texture. All three textures share dimensions/format; the base mip level is used. |
| `scaleFactor` | Prediction time beyond src2 measured in src1→src2 intervals: 1.0 advances one interval, 0.5 half an interval. The value must be nonzero. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L78948)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
