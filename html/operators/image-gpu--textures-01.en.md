# Textures, images and samplers — 1

Textures, images and samplers — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L7660) — Binds storage textures as readonly for use on the compute pipeline.
- [`image\gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L7717) — Binds storage textures for use on the fragment shader.
- [`image\gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L7722) — Binds storage textures for use on the vertex shader.
- [`image\gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L25598) — Calculate the size in bytes of a texture format with dimensions.
- [`image\gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L27309) — Creates a sampler object to be used when binding textures in a graphics workflow.
- [`image\gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L27319) — Creates a texture object to be used in graphics or compute workflows.
- [`image\gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L7768) — Create a texture for a rendering context.
- [`image\gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L28025) — Create a texture from an existing surface.
- [`image\gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L7552) — Create a texture for a rendering context with the specified properties.
- [`image\gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L28210) — Destroy the specified texture.
- [`image\gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L25575) — Obtains the texel block size for a texture format.
- [`image\gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L7824) — Determines whether a texture format is supported for a given type and usage.
- [`image\gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L7879) — Determines if a sample count for a texture format is supported.
- [`image\gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L26972) — Generates mipmaps for the given texture.
- [`image\gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L25580) — Get the GPU texture format corresponding to an SDL pixel format.
- [`image\gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L25585) — Get the SDL pixel format corresponding to a GPU texture format.
- [`image\gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L28334) — Get the size of a texture, as floating point values.
- [`image\gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L27362) — Frees the given sampler as soon as it is safe to do so.
- [`image\gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L27384) — Frees the given texture as soon as it is safe to do so.
- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L32362)
- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L4124)
- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L5070)
- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L11786)
- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L4623)
- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L5134)
- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L5139)
- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L7055)
- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14953)
- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14965)
- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L4628)
- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L5144)
- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L5149)
- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L31569)
- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L31574)
- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32208)
- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L32044)
- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32118)
- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L23818)
- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23823)
- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L23828)
- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L21746)
- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L21751)
- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L16110)
- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L16115)
- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L20087)
- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L20092)
- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L20097)
- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L20102)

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

- [`image\gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L26939) — Blits from a source texture region to a destination texture region.
- [`image\gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L8255) — Performs a texture-to-texture copy.
- [`image\gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L27194) — Copies data from a texture to a transfer buffer on the GPU timeline.
- [`image\gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L28003) — Get default texture scale mode of the given renderer.
- [`image\gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L28076) — Get the texture addressing mode used in SDL_RenderGeometry().
- [`image\gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L28241) — Get the additional alpha value multiplied into render copy operations.
- [`image\gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L28246) — Get the additional alpha value multiplied into render copy operations.
- [`image\gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L28257) — Get the blend mode used for texture copy operations.
- [`image\gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L28281) — Get the additional color value multiplied into render copy operations.
- [`image\gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L28286) — Get the additional color value multiplied into render copy operations.
- [`image\gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L28220) — Get the palette used by a texture.
- [`image\gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L28225) — Get the properties associated with a texture.
- [`image\gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L28322) — Get the scale mode used for texture scale operations.
- [`image\gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L8007) — Uploads data from a transfer buffer to a texture.
- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L18979)
- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L18962)
- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L11292)
- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L13658)
- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L13663)
- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L9976)
- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L9981)
- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19237)
- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19202)
- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19165)
- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18246)
- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18004)
- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17827)
- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L12802)
- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L12807)
- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L12755)
- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L12760)
- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L12706)
- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L12711)
- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L12716)
- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L10231)
- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L10236)
- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L10075)
- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L10080)
- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9853)
- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L9858)
- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L9863)
- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19220)
- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19184)
- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19146)
- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L10252)
- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18229)
- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L10098)
- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17985)
- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9883)
- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17806)
- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L18140)
- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L18145)
- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L18174)
- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L18150)
- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19089)
- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19126)
- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L17665)
- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17702)
- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17741)
- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L12659)
- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L12664)
- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L12682)
- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L12687)
- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L9580)
- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L9585)
- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L9618)
- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L9623)
- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9676)
- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L9681)
- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L9686)
- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19072)
- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19108)
- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17525)
- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L9600)
- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L17649)
- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L9640)
- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L17684)
- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9704)
- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17722)
- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L13948)
- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L19334)
- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L9926)
- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L7466)
- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L18696)
- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L11745)
- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L11733)
- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L10707)
- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L18683)
- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L9747)
- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16439)
- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L12400)
- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L12405)
- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L21465)
- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L21470)
- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23856)
- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L23861)
- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L19523)
- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L19367)
- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L19372)
- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23866)
- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23871)
- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23876)
- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23881)
- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16444)
- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L16009)
- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L16014)
- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L21545)
- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L21550)
- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L21555)
- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21078)
- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L13644)
- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L13230)
- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L13235)
- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L13240)
- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L21560)
- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L21565)
- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L21570)
- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L21575)
- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L21580)
- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L21585)
- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21590)
- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21595)
- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21600)
- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L21605)
- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L32049)
- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L32054)
- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L32059)
- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L13629)
- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L19508)
- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L13253)
- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L19348)
- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L13258)
- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L19353)
- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L21780)
- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23770)
- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L21785)
- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23775)
- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21790)
- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23780)
- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21795)
- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23785)
- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L32097)
- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L32102)
- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L32107)
- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L9905)
- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L10694)
- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L10681)
- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L13614)
- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L13599)
- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L19672)
- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L21610)
- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L17467)
- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L21615)
- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L9024)
- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L9657)
- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25608)
- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25613)
- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L24207)
- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25628)
- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25633)
- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L6973)
- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6978)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `params`, `value` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Texture/sampler pairs, pass, first slot and binding/object count. |

- [`image\gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L7673) — Binds texture-sampler pairs for use on the compute shader.
- [`image\gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L7735) — Binds texture-sampler pairs for use on the fragment shader.
- [`image\gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L7740) — Binds texture-sampler pairs for use on the vertex shader.
- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L32373)
- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L11280)
- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L32395)
- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L20951)
- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L20956)
- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L20961)
- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L20966)
- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L20971)
- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L20976)
- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L20981)
- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20986)
- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L31373)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `count`, `n` | Consecutive binding count or number of objects to check. |
| `handle`, `residences` | Bindless handle and output texture-residency flags. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L32019)
- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L32024)
- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L5417)
- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L5422)
- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32245)
- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L32004)
- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32009)
- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L32384)
- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L11297)
- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L32034)
- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L32039)
- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25618)
- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25623)
- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25638)
- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25643)
- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L25648)
- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L25653)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `v`, `coords` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture` | Texture unit or object whose coordinates are set/read. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L13985)
- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L16641)
- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L8403)
- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L8408)
- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L16455)
- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L16460)
- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L13959)
- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L13964)
- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L16465)
- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L16470)
- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L24446)
- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L16475)
- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L8997)
- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L9002)
- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L16480)
- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L16485)
- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L13969)
- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L13974)
- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L16490)
- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L16495)
- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L13990)
- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L16646)
- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L14866)
- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L16651)
- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L8482)
- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L8487)
- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L16500)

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

- [`image\gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L28049) — Copy a portion of the texture to the current rendering target at subpixel precision.
- [`image\gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L8139) — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- [`image\gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L8087) — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- [`image\gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L28064) — Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.
- [`image\gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L8272) — Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.
- [`image\gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L8216) — Tile a portion of the texture to the current rendering target at subpixel precision.
- [`image\gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L7891) — Set the texture addressing mode used in SDL_RenderGeometry().
- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L19898)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Texture, mip level and modified region; surface receives a surface for pixel writes. |
| `pixels`, `pitch`, `stride` | Pixel storage and row stride in bytes. Lock returns the address/stride; Update reads the supplied buffer. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | YUV planes and byte stride of each plane; UVplane stores interleaved components. |
| `access`, `layout` | Native-resource access mode and required image layout. |

- [`image\gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L28299) — Lock a portion of the texture for **write-only** pixel access.
- [`image\gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L28311) — Lock a portion of the texture for **write-only** pixel access, and expose it as a SDL surface.
- [`image\gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L28230) — Unlock a texture, uploading the changes to video memory, if needed.
- [`image\gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L8067) — Update a rectangle within a planar NV12 or NV21 texture with new pixels.
- [`image\gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L8021) — Update the given texture rectangle with new pixel data.
- [`image\gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L8120) — Update a rectangle within a planar YV12 or IYUV texture with new pixel data.
- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L13410)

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

- [`image\gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L7563) — Set default scale mode for new textures for given renderer.
- [`image\gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L27396) — Sets an arbitrary string constant to label a texture.
- [`image\gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L7574) — Set an additional alpha value multiplied into render copy operations.
- [`image\gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L7184) — Set an additional alpha value multiplied into render copy operations.
- [`image\gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L7585) — Set the blend mode for a texture, used by SDL_RenderTexture().
- [`image\gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L7850) — Set an additional color value multiplied into render copy operations.
- [`image\gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L7223) — Set an additional color value multiplied into render copy operations.
- [`image\gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L28268) — Set the palette used by a texture.
- [`image\gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L7596) — Set the scale mode used for texture scale operations.
- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L11769)
- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L17452)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32221)

<a id="family-textures-state"></a>
### Texture state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `mode` | Texture to inspect or prepare mipmaps for, and the selected preparation mode. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L30434)
- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L32064)
- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L32069)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src1`, `src2`, `output` | Two preceding frames in chronological order and the output-frame texture. All three textures share dimensions/format; the base mip level is used. |
| `scaleFactor` | Prediction time beyond src2 measured in src1→src2 intervals: 1.0 advances one interval, 0.5 half an interval. The value must be nonzero. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L23107)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
