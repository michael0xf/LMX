# Textures, images and samplers — 1

Textures, images and samplers — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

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

- `image\gpu\SDL_BindGPUComputeStorageTextures` — Binds storage textures as readonly for use on the compute pipeline.
- `image\gpu\SDL_BindGPUFragmentStorageTextures` — Binds storage textures for use on the fragment shader.
- `image\gpu\SDL_BindGPUVertexStorageTextures` — Binds storage textures for use on the vertex shader.
- `image\gpu\SDL_CalculateGPUTextureFormatSize` — Calculate the size in bytes of a texture format with dimensions.
- `image\gpu\SDL_CreateGPUSampler` — Creates a sampler object to be used when binding textures in a graphics workflow.
- `image\gpu\SDL_CreateGPUTexture` — Creates a texture object to be used in graphics or compute workflows.
- `image\gpu\SDL_CreateTexture` — Create a texture for a rendering context.
- `image\gpu\SDL_CreateTextureFromSurface` — Create a texture from an existing surface.
- `image\gpu\SDL_CreateTextureWithProperties` — Create a texture for a rendering context with the specified properties.
- `image\gpu\SDL_DestroyTexture` — Destroy the specified texture.
- `image\gpu\SDL_GPUTextureFormatTexelBlockSize` — Obtains the texel block size for a texture format.
- `image\gpu\SDL_GPUTextureSupportsFormat` — Determines whether a texture format is supported for a given type and usage.
- `image\gpu\SDL_GPUTextureSupportsSampleCount` — Determines if a sample count for a texture format is supported.
- `image\gpu\SDL_GenerateMipmapsForGPUTexture` — Generates mipmaps for the given texture.
- `image\gpu\SDL_GetGPUTextureFormatFromPixelFormat` — Get the GPU texture format corresponding to an SDL pixel format.
- `image\gpu\SDL_GetPixelFormatFromGPUTextureFormat` — Get the SDL pixel format corresponding to a GPU texture format.
- `image\gpu\SDL_GetTextureSize` — Get the size of a texture, as floating point values.
- `image\gpu\SDL_ReleaseGPUSampler` — Frees the given sampler as soon as it is safe to do so.
- `image\gpu\SDL_ReleaseGPUTexture` — Frees the given texture as soon as it is safe to do so.
- `image\gpu\glBindTexGenParameterEXT`
- `image\gpu\glClearPixelLocalStorageuiEXT`
- `image\gpu\glCreateSamplers`
- `image\gpu\glCreateTextures`
- `image\gpu\glDeleteSamplers`
- `image\gpu\glDeleteTextures`
- `image\gpu\glDeleteTexturesEXT`
- `image\gpu\glDrawVkImageNV`
- `image\gpu\glEGLImageTargetTexStorageEXT`
- `image\gpu\glEGLImageTargetTextureStorageEXT`
- `image\gpu\glGenSamplers`
- `image\gpu\glGenTextures`
- `image\gpu\glGenTexturesEXT`
- `image\gpu\glGenerateMipmap`
- `image\gpu\glGenerateMipmapEXT`
- `image\gpu\glGenerateMultiTexMipmapEXT`
- `image\gpu\glGenerateTextureMipmap`
- `image\gpu\glGenerateTextureMipmapEXT`
- `image\gpu\glGetMultiTexGendvEXT`
- `image\gpu\glGetMultiTexGenfvEXT`
- `image\gpu\glGetMultiTexGenivEXT`
- `image\gpu\glGetPathTexGenfvNV`
- `image\gpu\glGetPathTexGenivNV`
- `image\gpu\glGetPixelTexGenParameterfvSGIS`
- `image\gpu\glGetPixelTexGenParameterivSGIS`
- `image\gpu\glGetTexGendv`
- `image\gpu\glGetTexGenfv`
- `image\gpu\glGetTexGeniv`
- `image\gpu\glGetTexGenxvOES`

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

- `image\gpu\SDL_BlitGPUTexture` — Blits from a source texture region to a destination texture region.
- `image\gpu\SDL_CopyGPUTextureToTexture` — Performs a texture-to-texture copy.
- `image\gpu\SDL_DownloadFromGPUTexture` — Copies data from a texture to a transfer buffer on the GPU timeline.
- `image\gpu\SDL_GetDefaultTextureScaleMode` — Get default texture scale mode of the given renderer.
- `image\gpu\SDL_GetRenderTextureAddressMode` — Get the texture addressing mode used in SDL_RenderGeometry().
- `image\gpu\SDL_GetTextureAlphaMod` — Get the additional alpha value multiplied into render copy operations.
- `image\gpu\SDL_GetTextureAlphaModFloat` — Get the additional alpha value multiplied into render copy operations.
- `image\gpu\SDL_GetTextureBlendMode` — Get the blend mode used for texture copy operations.
- `image\gpu\SDL_GetTextureColorMod` — Get the additional color value multiplied into render copy operations.
- `image\gpu\SDL_GetTextureColorModFloat` — Get the additional color value multiplied into render copy operations.
- `image\gpu\SDL_GetTexturePalette` — Get the palette used by a texture.
- `image\gpu\SDL_GetTextureProperties` — Get the properties associated with a texture.
- `image\gpu\SDL_GetTextureScaleMode` — Get the scale mode used for texture scale operations.
- `image\gpu\SDL_UploadToGPUTexture` — Uploads data from a transfer buffer to a texture.
- `image\gpu\glBindImageTexture`
- `image\gpu\glBindImageTextureEXT`
- `image\gpu\glBindImageTextures`
- `image\gpu\glClearTexImage`
- `image\gpu\glClearTexImageEXT`
- `image\gpu\glClearTexSubImage`
- `image\gpu\glClearTexSubImageEXT`
- `image\gpu\glCompressedMultiTexImage1DEXT`
- `image\gpu\glCompressedMultiTexImage2DEXT`
- `image\gpu\glCompressedMultiTexImage3DEXT`
- `image\gpu\glCompressedMultiTexSubImage1DEXT`
- `image\gpu\glCompressedMultiTexSubImage2DEXT`
- `image\gpu\glCompressedMultiTexSubImage3DEXT`
- `image\gpu\glCompressedTexImage1D`
- `image\gpu\glCompressedTexImage1DARB`
- `image\gpu\glCompressedTexImage2D`
- `image\gpu\glCompressedTexImage2DARB`
- `image\gpu\glCompressedTexImage3D`
- `image\gpu\glCompressedTexImage3DARB`
- `image\gpu\glCompressedTexImage3DOES`
- `image\gpu\glCompressedTexSubImage1D`
- `image\gpu\glCompressedTexSubImage1DARB`
- `image\gpu\glCompressedTexSubImage2D`
- `image\gpu\glCompressedTexSubImage2DARB`
- `image\gpu\glCompressedTexSubImage3D`
- `image\gpu\glCompressedTexSubImage3DARB`
- `image\gpu\glCompressedTexSubImage3DOES`
- `image\gpu\glCompressedTextureImage1DEXT`
- `image\gpu\glCompressedTextureImage2DEXT`
- `image\gpu\glCompressedTextureImage3DEXT`
- `image\gpu\glCompressedTextureSubImage1D`
- `image\gpu\glCompressedTextureSubImage1DEXT`
- `image\gpu\glCompressedTextureSubImage2D`
- `image\gpu\glCompressedTextureSubImage2DEXT`
- `image\gpu\glCompressedTextureSubImage3D`
- `image\gpu\glCompressedTextureSubImage3DEXT`
- `image\gpu\glCopyImageSubData`
- `image\gpu\glCopyImageSubDataEXT`
- `image\gpu\glCopyImageSubDataNV`
- `image\gpu\glCopyImageSubDataOES`
- `image\gpu\glCopyMultiTexImage1DEXT`
- `image\gpu\glCopyMultiTexImage2DEXT`
- `image\gpu\glCopyMultiTexSubImage1DEXT`
- `image\gpu\glCopyMultiTexSubImage2DEXT`
- `image\gpu\glCopyMultiTexSubImage3DEXT`
- `image\gpu\glCopyTexImage1D`
- `image\gpu\glCopyTexImage1DEXT`
- `image\gpu\glCopyTexImage2D`
- `image\gpu\glCopyTexImage2DEXT`
- `image\gpu\glCopyTexSubImage1D`
- `image\gpu\glCopyTexSubImage1DEXT`
- `image\gpu\glCopyTexSubImage2D`
- `image\gpu\glCopyTexSubImage2DEXT`
- `image\gpu\glCopyTexSubImage3D`
- `image\gpu\glCopyTexSubImage3DEXT`
- `image\gpu\glCopyTexSubImage3DOES`
- `image\gpu\glCopyTextureImage1DEXT`
- `image\gpu\glCopyTextureImage2DEXT`
- `image\gpu\glCopyTextureLevelsAPPLE`
- `image\gpu\glCopyTextureSubImage1D`
- `image\gpu\glCopyTextureSubImage1DEXT`
- `image\gpu\glCopyTextureSubImage2D`
- `image\gpu\glCopyTextureSubImage2DEXT`
- `image\gpu\glCopyTextureSubImage3D`
- `image\gpu\glCopyTextureSubImage3DEXT`
- `image\gpu\glEGLImageTargetTexture2DOES`
- `image\gpu\glExtGetTexLevelParameterivQCOM`
- `image\gpu\glExtGetTexSubImageQCOM`
- `image\gpu\glExtGetTexturesQCOM`
- `image\gpu\glGetCompressedMultiTexImageEXT`
- `image\gpu\glGetCompressedTexImage`
- `image\gpu\glGetCompressedTexImageARB`
- `image\gpu\glGetCompressedTextureImage`
- `image\gpu\glGetCompressedTextureImageEXT`
- `image\gpu\glGetCompressedTextureSubImage`
- `image\gpu\glGetDetailTexFuncSGIS`
- `image\gpu\glGetImageHandleARB`
- `image\gpu\glGetImageHandleNV`
- `image\gpu\glGetImageTransformParameterfvHP`
- `image\gpu\glGetImageTransformParameterivHP`
- `image\gpu\glGetMultiTexEnvfvEXT`
- `image\gpu\glGetMultiTexEnvivEXT`
- `image\gpu\glGetMultiTexImageEXT`
- `image\gpu\glGetMultiTexLevelParameterfvEXT`
- `image\gpu\glGetMultiTexLevelParameterivEXT`
- `image\gpu\glGetMultiTexParameterIivEXT`
- `image\gpu\glGetMultiTexParameterIuivEXT`
- `image\gpu\glGetMultiTexParameterfvEXT`
- `image\gpu\glGetMultiTexParameterivEXT`
- `image\gpu\glGetSharpenTexFuncSGIS`
- `image\gpu\glGetTexBumpParameterfvATI`
- `image\gpu\glGetTexBumpParameterivATI`
- `image\gpu\glGetTexEnvfv`
- `image\gpu\glGetTexEnviv`
- `image\gpu\glGetTexEnvxvOES`
- `image\gpu\glGetTexFilterFuncSGIS`
- `image\gpu\glGetTexImage`
- `image\gpu\glGetTexLevelParameterfv`
- `image\gpu\glGetTexLevelParameteriv`
- `image\gpu\glGetTexLevelParameterxvOES`
- `image\gpu\glGetTexParameterIiv`
- `image\gpu\glGetTexParameterIivEXT`
- `image\gpu\glGetTexParameterIivOES`
- `image\gpu\glGetTexParameterIuiv`
- `image\gpu\glGetTexParameterIuivEXT`
- `image\gpu\glGetTexParameterIuivOES`
- `image\gpu\glGetTexParameterPointervAPPLE`
- `image\gpu\glGetTexParameterfv`
- `image\gpu\glGetTexParameteriv`
- `image\gpu\glGetTexParameterxvOES`
- `image\gpu\glGetTextureHandleARB`
- `image\gpu\glGetTextureHandleIMG`
- `image\gpu\glGetTextureHandleNV`
- `image\gpu\glGetTextureImage`
- `image\gpu\glGetTextureImageEXT`
- `image\gpu\glGetTextureLevelParameterfv`
- `image\gpu\glGetTextureLevelParameterfvEXT`
- `image\gpu\glGetTextureLevelParameteriv`
- `image\gpu\glGetTextureLevelParameterivEXT`
- `image\gpu\glGetTextureParameterIiv`
- `image\gpu\glGetTextureParameterIivEXT`
- `image\gpu\glGetTextureParameterIuiv`
- `image\gpu\glGetTextureParameterIuivEXT`
- `image\gpu\glGetTextureParameterfv`
- `image\gpu\glGetTextureParameterfvEXT`
- `image\gpu\glGetTextureParameteriv`
- `image\gpu\glGetTextureParameterivEXT`
- `image\gpu\glGetTextureSamplerHandleARB`
- `image\gpu\glGetTextureSamplerHandleIMG`
- `image\gpu\glGetTextureSamplerHandleNV`
- `image\gpu\glGetTextureSubImage`
- `image\gpu\glGetnCompressedTexImage`
- `image\gpu\glGetnCompressedTexImageARB`
- `image\gpu\glGetnTexImage`
- `image\gpu\glGetnTexImageARB`
- `image\gpu\glImageTransformParameterfHP`
- `image\gpu\glImageTransformParameterfvHP`
- `image\gpu\glImageTransformParameteriHP`
- `image\gpu\glImageTransformParameterivHP`
- `image\gpu\glInvalidateTexImage`
- `image\gpu\glInvalidateTexSubImage`
- `image\gpu\glIsImageHandleResidentARB`
- `image\gpu\glIsImageHandleResidentNV`
- `image\gpu\glLGPUCopyImageSubDataNVX`
- `image\gpu\glMakeImageHandleNonResidentARB`
- `image\gpu\glMakeImageHandleNonResidentNV`
- `image\gpu\glMakeImageHandleResidentARB`
- `image\gpu\glMakeImageHandleResidentNV`

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

- `image\gpu\SDL_BindGPUComputeSamplers` — Binds texture-sampler pairs for use on the compute shader.
- `image\gpu\SDL_BindGPUFragmentSamplers` — Binds texture-sampler pairs for use on the fragment shader.
- `image\gpu\SDL_BindGPUVertexSamplers` — Binds texture-sampler pairs for use on the vertex shader.
- `image\gpu\glBindSampler`
- `image\gpu\glBindSamplers`
- `image\gpu\glBindTextureUnitParameterEXT`
- `image\gpu\glGetSamplerParameterIiv`
- `image\gpu\glGetSamplerParameterIivEXT`
- `image\gpu\glGetSamplerParameterIivOES`
- `image\gpu\glGetSamplerParameterIuiv`
- `image\gpu\glGetSamplerParameterIuivEXT`
- `image\gpu\glGetSamplerParameterIuivOES`
- `image\gpu\glGetSamplerParameterfv`
- `image\gpu\glGetSamplerParameteriv`
- `image\gpu\glIsSampler`

<a id="family-textures-binding"></a>
### Texture bindings

- `image\gpu\glActiveTexture`
- `image\gpu\glActiveTextureARB`
- `image\gpu\glAreTexturesResident`
- `image\gpu\glAreTexturesResidentEXT`
- `image\gpu\glBindMultiTextureEXT`
- `image\gpu\glBindTexture`
- `image\gpu\glBindTextureEXT`
- `image\gpu\glBindTextureUnit`
- `image\gpu\glBindTextures`
- `image\gpu\glClientActiveTexture`
- `image\gpu\glClientActiveTextureARB`
- `image\gpu\glIsTextureHandleResidentARB`
- `image\gpu\glIsTextureHandleResidentNV`
- `image\gpu\glMakeTextureHandleNonResidentARB`
- `image\gpu\glMakeTextureHandleNonResidentNV`
- `image\gpu\glMakeTextureHandleResidentARB`
- `image\gpu\glMakeTextureHandleResidentNV`

<a id="family-textures-coordinates"></a>
### Texture coordinates

- `image\gpu\glMultiTexCoord1bOES`
- `image\gpu\glMultiTexCoord1bvOES`
- `image\gpu\glMultiTexCoord1d`
- `image\gpu\glMultiTexCoord1dARB`
- `image\gpu\glMultiTexCoord1dv`
- `image\gpu\glMultiTexCoord1dvARB`
- `image\gpu\glMultiTexCoord1f`
- `image\gpu\glMultiTexCoord1fARB`
- `image\gpu\glMultiTexCoord1fv`
- `image\gpu\glMultiTexCoord1fvARB`
- `image\gpu\glMultiTexCoord1hNV`
- `image\gpu\glMultiTexCoord1hvNV`
- `image\gpu\glMultiTexCoord1i`
- `image\gpu\glMultiTexCoord1iARB`
- `image\gpu\glMultiTexCoord1iv`
- `image\gpu\glMultiTexCoord1ivARB`
- `image\gpu\glMultiTexCoord1s`
- `image\gpu\glMultiTexCoord1sARB`
- `image\gpu\glMultiTexCoord1sv`
- `image\gpu\glMultiTexCoord1svARB`
- `image\gpu\glMultiTexCoord1xOES`
- `image\gpu\glMultiTexCoord1xvOES`
- `image\gpu\glMultiTexCoord2bOES`
- `image\gpu\glMultiTexCoord2bvOES`
- `image\gpu\glMultiTexCoord2d`
- `image\gpu\glMultiTexCoord2dARB`
- `image\gpu\glMultiTexCoord2dv`

<a id="family-textures-drawing"></a>
### Drawing a texture

- `image\gpu\SDL_RenderTexture` — Copy a portion of the texture to the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderTexture9Grid` — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderTexture9GridTiled` — Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderTextureAffine` — Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.
- `image\gpu\SDL_RenderTextureRotated` — Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.
- `image\gpu\SDL_RenderTextureTiled` — Tile a portion of the texture to the current rendering target at subpixel precision.
- `image\gpu\SDL_SetRenderTextureAddressMode` — Set the texture addressing mode used in SDL_RenderGeometry().
- `image\gpu\glDrawTextureNV`

<a id="family-textures-access"></a>
### Pixel access and updates

- `image\gpu\SDL_LockTexture` — Lock a portion of the texture for **write-only** pixel access.
- `image\gpu\SDL_LockTextureToSurface` — Lock a portion of the texture for **write-only** pixel access, and expose it as a SDL surface.
- `image\gpu\SDL_UnlockTexture` — Unlock a texture, uploading the changes to video memory, if needed.
- `image\gpu\SDL_UpdateNVTexture` — Update a rectangle within a planar NV12 or NV21 texture with new pixels.
- `image\gpu\SDL_UpdateTexture` — Update the given texture rectangle with new pixel data.
- `image\gpu\SDL_UpdateYUVTexture` — Update a rectangle within a planar YV12 or IYUV texture with new pixel data.
- `image\gpu\glMapTexture2DINTEL`

<a id="family-textures-settings"></a>
### Color, sampling and environment settings

- `image\gpu\SDL_SetDefaultTextureScaleMode` — Set default scale mode for new textures for given renderer.
- `image\gpu\SDL_SetGPUTextureName` — Sets an arbitrary string constant to label a texture.
- `image\gpu\SDL_SetTextureAlphaMod` — Set an additional alpha value multiplied into render copy operations.
- `image\gpu\SDL_SetTextureAlphaModFloat` — Set an additional alpha value multiplied into render copy operations.
- `image\gpu\SDL_SetTextureBlendMode` — Set the blend mode for a texture, used by SDL_RenderTexture().
- `image\gpu\SDL_SetTextureColorMod` — Set an additional color value multiplied into render copy operations.
- `image\gpu\SDL_SetTextureColorModFloat` — Set an additional color value multiplied into render copy operations.
- `image\gpu\SDL_SetTexturePalette` — Set the palette used by a texture.
- `image\gpu\SDL_SetTextureScaleMode` — Set the scale mode used for texture scale operations.
- `image\gpu\glDetailTexFuncSGIS`
- `image\gpu\glExtTexObjectStateOverrideiQCOM`

<a id="family-textures-view"></a>
### Views and memory placement

- `image\gpu\glMultiTexBufferEXT`

<a id="family-textures-state"></a>
### Texture state

- `image\gpu\glApplyTextureEXT`
- `image\gpu\glIsTexture`
- `image\gpu\glIsTextureEXT`

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

- `image\gpu\glExtrapolateTex2DQCOM`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
