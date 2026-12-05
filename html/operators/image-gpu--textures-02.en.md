# Textures, images and samplers — 2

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

- `image\gpu\glMultiTexGendEXT`
- `image\gpu\glMultiTexGendvEXT`
- `image\gpu\glMultiTexGenfEXT`
- `image\gpu\glMultiTexGenfvEXT`
- `image\gpu\glMultiTexGeniEXT`
- `image\gpu\glMultiTexGenivEXT`
- `image\gpu\glPathTexGenNV`
- `image\gpu\glPixelTexGenParameterfSGIS`
- `image\gpu\glPixelTexGenParameterfvSGIS`
- `image\gpu\glPixelTexGenParameteriSGIS`
- `image\gpu\glPixelTexGenParameterivSGIS`
- `image\gpu\glPixelTexGenSGIX`
- `image\gpu\glTexGend`
- `image\gpu\glTexGendv`
- `image\gpu\glTexGenf`
- `image\gpu\glTexGenfv`
- `image\gpu\glTexGeni`
- `image\gpu\glTexGeniv`
- `image\gpu\glTexGenxOES`
- `image\gpu\glTexGenxvOES`
- `image\gpu\glTexImage2DMultisampleCoverageNV`
- `image\gpu\glTexImage3DMultisampleCoverageNV`
- `image\gpu\glTexStorage1D`
- `image\gpu\glTexStorage1DEXT`
- `image\gpu\glTexStorage2D`
- `image\gpu\glTexStorage2DEXT`
- `image\gpu\glTexStorage2DMultisample`
- `image\gpu\glTexStorage3D`
- `image\gpu\glTexStorage3DEXT`
- `image\gpu\glTexStorage3DMultisample`
- `image\gpu\glTexStorage3DMultisampleOES`
- `image\gpu\glTexStorageAttribs2DEXT`
- `image\gpu\glTexStorageAttribs3DEXT`
- `image\gpu\glTexStorageMem1DEXT`
- `image\gpu\glTexStorageMem2DEXT`
- `image\gpu\glTexStorageMem2DMultisampleEXT`
- `image\gpu\glTexStorageMem3DEXT`
- `image\gpu\glTexStorageMem3DMultisampleEXT`
- `image\gpu\glTexStorageSparseAMD`
- `image\gpu\glTextureImage2DMultisampleCoverageNV`
- `image\gpu\glTextureImage3DMultisampleCoverageNV`

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

- `image\gpu\glMultiTexImage1DEXT`
- `image\gpu\glMultiTexImage2DEXT`
- `image\gpu\glMultiTexImage3DEXT`
- `image\gpu\glMultiTexSubImage1DEXT`
- `image\gpu\glMultiTexSubImage2DEXT`
- `image\gpu\glMultiTexSubImage3DEXT`
- `image\gpu\glMulticastCopyImageSubDataNV`
- `image\gpu\glTexImage1D`
- `image\gpu\glTexImage2D`
- `image\gpu\glTexImage2DMultisample`
- `image\gpu\glTexImage3D`
- `image\gpu\glTexImage3DEXT`
- `image\gpu\glTexImage3DMultisample`
- `image\gpu\glTexImage3DOES`
- `image\gpu\glTexImage4DSGIS`
- `image\gpu\glTexSubImage1D`
- `image\gpu\glTexSubImage1DEXT`
- `image\gpu\glTexSubImage2D`
- `image\gpu\glTexSubImage2DEXT`
- `image\gpu\glTexSubImage3D`
- `image\gpu\glTexSubImage3DEXT`
- `image\gpu\glTexSubImage3DOES`
- `image\gpu\glTexSubImage4DSGIS`
- `image\gpu\glTextureImage1DEXT`
- `image\gpu\glTextureImage2DEXT`
- `image\gpu\glTextureImage2DMultisampleNV`
- `image\gpu\glTextureImage3DEXT`
- `image\gpu\glTextureImage3DMultisampleNV`

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

- `image\gpu\glMultiTexParameterIivEXT`
- `image\gpu\glMultiTexParameterIuivEXT`
- `image\gpu\glMultiTexParameterfEXT`
- `image\gpu\glMultiTexParameterfvEXT`
- `image\gpu\glMultiTexParameteriEXT`
- `image\gpu\glMultiTexParameterivEXT`
- `image\gpu\glSamplerParameterIiv`
- `image\gpu\glSamplerParameterIivEXT`
- `image\gpu\glSamplerParameterIivOES`
- `image\gpu\glSamplerParameterIuiv`
- `image\gpu\glSamplerParameterIuivEXT`
- `image\gpu\glSamplerParameterIuivOES`
- `image\gpu\glSamplerParameterf`
- `image\gpu\glSamplerParameterfv`
- `image\gpu\glSamplerParameteri`
- `image\gpu\glSamplerParameteriv`
- `image\gpu\glTexBumpParameterfvATI`
- `image\gpu\glTexBumpParameterivATI`
- `image\gpu\glTexFilterFuncSGIS`
- `image\gpu\glTexParameterIiv`
- `image\gpu\glTexParameterIivEXT`
- `image\gpu\glTexParameterIivOES`
- `image\gpu\glTexParameterIuiv`
- `image\gpu\glTexParameterIuivEXT`
- `image\gpu\glTexParameterIuivOES`
- `image\gpu\glTexParameterf`
- `image\gpu\glTexParameterfv`
- `image\gpu\glTexParameteri`
- `image\gpu\glTexParameteriv`
- `image\gpu\glTexParameterxOES`
- `image\gpu\glTexParameterxvOES`
- `image\gpu\glTextureFoveationParametersQCOM`
- `image\gpu\glTextureParameterIiv`

<a id="family-textures-coordinates"></a>
### Texture coordinates

- `image\gpu\glMultiTexCoord2dvARB`
- `image\gpu\glMultiTexCoord2f`
- `image\gpu\glMultiTexCoord2fARB`
- `image\gpu\glMultiTexCoord2fv`
- `image\gpu\glMultiTexCoord2fvARB`
- `image\gpu\glMultiTexCoord2hNV`
- `image\gpu\glMultiTexCoord2hvNV`
- `image\gpu\glMultiTexCoord2i`
- `image\gpu\glMultiTexCoord2iARB`
- `image\gpu\glMultiTexCoord2iv`
- `image\gpu\glMultiTexCoord2ivARB`
- `image\gpu\glMultiTexCoord2s`
- `image\gpu\glMultiTexCoord2sARB`
- `image\gpu\glMultiTexCoord2sv`
- `image\gpu\glMultiTexCoord2svARB`
- `image\gpu\glMultiTexCoord2xOES`
- `image\gpu\glMultiTexCoord2xvOES`
- `image\gpu\glMultiTexCoord3bOES`
- `image\gpu\glMultiTexCoord3bvOES`
- `image\gpu\glMultiTexCoord3d`
- `image\gpu\glMultiTexCoord3dARB`
- `image\gpu\glMultiTexCoord3dv`
- `image\gpu\glMultiTexCoord3dvARB`
- `image\gpu\glMultiTexCoord3f`
- `image\gpu\glMultiTexCoord3fARB`
- `image\gpu\glMultiTexCoord3fv`
- `image\gpu\glMultiTexCoord3fvARB`
- `image\gpu\glMultiTexCoord3hNV`
- `image\gpu\glMultiTexCoord3hvNV`
- `image\gpu\glMultiTexCoord3i`
- `image\gpu\glMultiTexCoord3iARB`
- `image\gpu\glMultiTexCoord3iv`
- `image\gpu\glMultiTexCoord3ivARB`
- `image\gpu\glMultiTexCoord3s`
- `image\gpu\glMultiTexCoord3sARB`
- `image\gpu\glMultiTexCoord3sv`
- `image\gpu\glMultiTexCoord3svARB`
- `image\gpu\glMultiTexCoord3xOES`
- `image\gpu\glMultiTexCoord3xvOES`
- `image\gpu\glMultiTexCoord4bOES`
- `image\gpu\glMultiTexCoord4bvOES`
- `image\gpu\glMultiTexCoord4d`
- `image\gpu\glMultiTexCoord4dARB`
- `image\gpu\glMultiTexCoord4dv`
- `image\gpu\glMultiTexCoord4dvARB`
- `image\gpu\glMultiTexCoord4f`
- `image\gpu\glMultiTexCoord4fARB`
- `image\gpu\glMultiTexCoord4fv`
- `image\gpu\glMultiTexCoord4fvARB`
- `image\gpu\glMultiTexCoord4hNV`
- `image\gpu\glMultiTexCoord4hvNV`
- `image\gpu\glMultiTexCoord4i`
- `image\gpu\glMultiTexCoord4iARB`
- `image\gpu\glMultiTexCoord4iv`
- `image\gpu\glMultiTexCoord4ivARB`
- `image\gpu\glMultiTexCoord4s`
- `image\gpu\glMultiTexCoord4sARB`
- `image\gpu\glMultiTexCoord4sv`
- `image\gpu\glMultiTexCoord4svARB`
- `image\gpu\glMultiTexCoord4xOES`
- `image\gpu\glMultiTexCoord4xvOES`
- `image\gpu\glMultiTexCoordP1ui`
- `image\gpu\glMultiTexCoordP1uiv`
- `image\gpu\glMultiTexCoordP2ui`
- `image\gpu\glMultiTexCoordP2uiv`
- `image\gpu\glMultiTexCoordP3ui`
- `image\gpu\glMultiTexCoordP3uiv`
- `image\gpu\glMultiTexCoordP4ui`
- `image\gpu\glMultiTexCoordP4uiv`
- `image\gpu\glMultiTexCoordPointerEXT`
- `image\gpu\glPassTexCoordATI`
- `image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`
- `image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`
- `image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`
- `image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`
- `image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`
- `image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`
- `image\gpu\glTexCoord1bOES`
- `image\gpu\glTexCoord1bvOES`
- `image\gpu\glTexCoord1d`
- `image\gpu\glTexCoord1dv`
- `image\gpu\glTexCoord1f`
- `image\gpu\glTexCoord1fv`
- `image\gpu\glTexCoord1hNV`
- `image\gpu\glTexCoord1hvNV`
- `image\gpu\glTexCoord1i`
- `image\gpu\glTexCoord1iv`
- `image\gpu\glTexCoord1s`
- `image\gpu\glTexCoord1sv`
- `image\gpu\glTexCoord1xOES`
- `image\gpu\glTexCoord1xvOES`
- `image\gpu\glTexCoord2bOES`
- `image\gpu\glTexCoord2bvOES`
- `image\gpu\glTexCoord2d`
- `image\gpu\glTexCoord2dv`
- `image\gpu\glTexCoord2f`
- `image\gpu\glTexCoord2fColor3fVertex3fSUN`
- `image\gpu\glTexCoord2fColor3fVertex3fvSUN`
- `image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`
- `image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`
- `image\gpu\glTexCoord2fColor4ubVertex3fSUN`
- `image\gpu\glTexCoord2fColor4ubVertex3fvSUN`
- `image\gpu\glTexCoord2fNormal3fVertex3fSUN`
- `image\gpu\glTexCoord2fNormal3fVertex3fvSUN`
- `image\gpu\glTexCoord2fVertex3fSUN`
- `image\gpu\glTexCoord2fVertex3fvSUN`
- `image\gpu\glTexCoord2fv`
- `image\gpu\glTexCoord2hNV`
- `image\gpu\glTexCoord2hvNV`
- `image\gpu\glTexCoord2i`
- `image\gpu\glTexCoord2iv`
- `image\gpu\glTexCoord2s`
- `image\gpu\glTexCoord2sv`
- `image\gpu\glTexCoord2xOES`
- `image\gpu\glTexCoord2xvOES`
- `image\gpu\glTexCoord3bOES`
- `image\gpu\glTexCoord3bvOES`
- `image\gpu\glTexCoord3d`
- `image\gpu\glTexCoord3dv`
- `image\gpu\glTexCoord3f`
- `image\gpu\glTexCoord3fv`
- `image\gpu\glTexCoord3hNV`
- `image\gpu\glTexCoord3hvNV`
- `image\gpu\glTexCoord3i`
- `image\gpu\glTexCoord3iv`
- `image\gpu\glTexCoord3s`
- `image\gpu\glTexCoord3sv`
- `image\gpu\glTexCoord3xOES`
- `image\gpu\glTexCoord3xvOES`
- `image\gpu\glTexCoord4bOES`
- `image\gpu\glTexCoord4bvOES`
- `image\gpu\glTexCoord4d`
- `image\gpu\glTexCoord4dv`
- `image\gpu\glTexCoord4f`
- `image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`
- `image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`
- `image\gpu\glTexCoord4fVertex4fSUN`
- `image\gpu\glTexCoord4fVertex4fvSUN`
- `image\gpu\glTexCoord4fv`
- `image\gpu\glTexCoord4hNV`
- `image\gpu\glTexCoord4hvNV`
- `image\gpu\glTexCoord4i`
- `image\gpu\glTexCoord4iv`
- `image\gpu\glTexCoord4s`
- `image\gpu\glTexCoord4sv`
- `image\gpu\glTexCoord4xOES`
- `image\gpu\glTexCoord4xvOES`
- `image\gpu\glTexCoordFormatNV`
- `image\gpu\glTexCoordP1ui`
- `image\gpu\glTexCoordP1uiv`
- `image\gpu\glTexCoordP2ui`
- `image\gpu\glTexCoordP2uiv`
- `image\gpu\glTexCoordP3ui`
- `image\gpu\glTexCoordP3uiv`
- `image\gpu\glTexCoordP4ui`
- `image\gpu\glTexCoordP4uiv`
- `image\gpu\glTexCoordPointer`
- `image\gpu\glTexCoordPointerEXT`
- `image\gpu\glTexCoordPointerListIBM`
- `image\gpu\glTexCoordPointervINTEL`

<a id="family-textures-settings"></a>
### Color, sampling and environment settings

- `image\gpu\glMultiTexEnvfEXT`
- `image\gpu\glMultiTexEnvfvEXT`
- `image\gpu\glMultiTexEnviEXT`
- `image\gpu\glMultiTexEnvivEXT`
- `image\gpu\glPrioritizeTextures`
- `image\gpu\glPrioritizeTexturesEXT`
- `image\gpu\glPrioritizeTexturesxOES`
- `image\gpu\glSharpenTexFuncSGIS`
- `image\gpu\glTexEnvf`
- `image\gpu\glTexEnvfv`
- `image\gpu\glTexEnvi`
- `image\gpu\glTexEnviv`
- `image\gpu\glTexEnvxOES`
- `image\gpu\glTexEnvxvOES`
- `image\gpu\glTextureColorMaskSGIS`
- `image\gpu\glTextureLightEXT`
- `image\gpu\glTextureMaterialEXT`
- `image\gpu\glTextureNormalEXT`

<a id="family-textures-view"></a>
### Views and memory placement

- `image\gpu\glTexAttachMemoryNV`
- `image\gpu\glTexBuffer`
- `image\gpu\glTexBufferARB`
- `image\gpu\glTexBufferEXT`
- `image\gpu\glTexBufferOES`
- `image\gpu\glTexBufferRange`
- `image\gpu\glTexBufferRangeEXT`
- `image\gpu\glTexBufferRangeOES`
- `image\gpu\glTexPageCommitmentARB`
- `image\gpu\glTexPageCommitmentEXT`
- `image\gpu\glTexPageCommitmentMemNV`
- `image\gpu\glTextureAttachMemoryNV`
- `image\gpu\glTextureBuffer`
- `image\gpu\glTextureBufferEXT`
- `image\gpu\glTextureBufferRange`
- `image\gpu\glTextureBufferRangeEXT`
- `image\gpu\glTexturePageCommitmentEXT`
- `image\gpu\glTexturePageCommitmentMemNV`

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

- `image\gpu\glTexEstimateMotionQCOM`
- `image\gpu\glTexEstimateMotionRegionsQCOM`

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

- `image\gpu\sgl_t2f`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
