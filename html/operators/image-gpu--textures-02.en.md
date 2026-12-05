# Textures, images and samplers — 2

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
| `texture`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `colorSamples`, `coverageSamples`, `fixedSampleLocations`, `fixedsamplelocations` | Texture dimensions, layers and mip levels. level/lod selects a level; samples is the multisample count, and fixedSampleLocations controls sample positions. SDL depth_or_layer_count is 3D depth or array-layer count. |
| `internalformat`, `internalFormat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `attrib_list`, `flags` | Texture/sampler description, storage usage and allowed access. |
| `memory`, `offset` | External memory object with byte offset, or an existing native image/surface. |
| `coord`, `texCoordSet`, `genMode`, `coeffs`, `components`, `mode`, `param`, `params`, `pname` | Coordinate generation or a selected texture property: coordinate set/components, coefficients and value. |

- [`image\gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L22307)
- [`image\gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L23833)
- [`image\gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L23151)
- [`image\gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23838)
- [`image\gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L22423)
- [`image\gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L23843)
- [`image\gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L18670)
- [`image\gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L13865)
- [`image\gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L16150)
- [`image\gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L8870)
- [`image\gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L16155)
- [`image\gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L30489)
- [`image\gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L17208)
- [`image\gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L20107)
- [`image\gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L19548)
- [`image\gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L20112)
- [`image\gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L17285)
- [`image\gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L20117)
- [`image\gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L19553)
- [`image\gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L20122)
- [`image\gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L10056)
- [`image\gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L10019)
- [`image\gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L12496)
- [`image\gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L12501)
- [`image\gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L12548)
- [`image\gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L12553)
- [`image\gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L12975)
- [`image\gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L12622)
- [`image\gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L12627)
- [`image\gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L12845)
- [`image\gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L12850)
- [`image\gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L12954)
- [`image\gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L12823)
- [`image\gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13146)
- [`image\gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13042)
- [`image\gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L13008)
- [`image\gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L12921)
- [`image\gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L12885)
- [`image\gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L18115)
- [`image\gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L17948)
- [`image\gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L17889)

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth` | Region origin and dimensions in pixels or texels. src/dst refer to source and destination images; 3D regions also have depth. |
| `format`, `internalformat`, `internalFormat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pixels` | Pixel storage: input to Upload/Image/SubImage and output of Get/Read. With a pixel-buffer object bound, the pointer can specify a buffer offset. |
| `size4d`, `border`, `woffset` | Readback capacity in bytes, compressed-image size, fourth-dimension extent/offset and the operation’s border. |
| `level`, `dstLevel`, `srcLevel` | Mip level, layer or cubemap face; sourceBaseLevel/sourceLevelCount selects a mip-level range. |
| `srcName`, `dstName`, `srcTarget`, `dstTarget`, `srcGpu`, `dstGpuMask` | Copy pass and source/destination images or region descriptions; multi-GPU copies select source GPU and destination mask separately. |
| `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Multisample count/positions, or scaling filter for a copy. |

- [`image\gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18211)
- [`image\gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18062)
- [`image\gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17930)
- [`image\gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18281)
- [`image\gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18081)
- [`image\gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17870)
- [`image\gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L24233)
- [`image\gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L10176)
- [`image\gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L10117)
- [`image\gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L12970)
- [`image\gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L10039)
- [`image\gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L12780)
- [`image\gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L12840)
- [`image\gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L12785)
- [`image\gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L12737)
- [`image\gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L10269)
- [`image\gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L10274)
- [`image\gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L10135)
- [`image\gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L10140)
- [`image\gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L9946)
- [`image\gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L9951)
- [`image\gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L9956)
- [`image\gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L9727)
- [`image\gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L18193)
- [`image\gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L18024)
- [`image\gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L18098)
- [`image\gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L17910)
- [`image\gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L17965)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `sampler`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `n` | Texture/sampler pairs, pass, first slot and binding/object count. |
| `filter`, `weights` | Selected filter and its weight array. |
| `layer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Foveated-rendering layer/focal point: position, per-axis gain and high-detail area. |

- [`image\gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23896)
- [`image\gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23901)
- [`image\gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L23169)
- [`image\gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23906)
- [`image\gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L22441)
- [`image\gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L23911)
- [`image\gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L20904)
- [`image\gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L20909)
- [`image\gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L20914)
- [`image\gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L20919)
- [`image\gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L20924)
- [`image\gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L20929)
- [`image\gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L19638)
- [`image\gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L20934)
- [`image\gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L17423)
- [`image\gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20939)
- [`image\gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L16024)
- [`image\gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L16029)
- [`image\gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L18506)
- [`image\gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L21655)
- [`image\gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L21660)
- [`image\gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L21665)
- [`image\gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L21670)
- [`image\gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L21675)
- [`image\gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L21680)
- [`image\gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L19692)
- [`image\gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21685)
- [`image\gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L17482)
- [`image\gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21690)
- [`image\gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L19697)
- [`image\gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L21695)
- [`image\gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L23237)
- [`image\gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L21800)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `r`, `q`, `v`, `w`, `x`, `y`, `z`, `coords`, `p` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture`, `texunit` | Texture unit or object whose coordinates are set/read. |
| `pointer`, `ptr`, `stride`, `ptrstride`, `size`, `type` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |
| `coord`, `count`, `n`, `tc`, `rc`, `swizzle`, `dst` | Selected coordinate, record count, component swizzle and result storage. |
| `nx`, `ny`, `nz`, `g`, `b`, `a`, `c` | Additional normal or color in combined vertex-submission methods. |

- [`image\gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L16505)
- [`image\gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L14839)
- [`image\gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L14844)
- [`image\gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L16510)
- [`image\gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L16515)
- [`image\gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L24471)
- [`image\gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L16520)
- [`image\gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L9267)
- [`image\gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L9272)
- [`image\gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L16525)
- [`image\gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L16530)
- [`image\gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L14849)
- [`image\gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L14854)
- [`image\gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L16535)
- [`image\gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L16540)
- [`image\gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L14871)
- [`image\gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L16656)
- [`image\gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L14330)
- [`image\gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L16661)
- [`image\gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L8578)
- [`image\gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L8583)
- [`image\gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L16545)
- [`image\gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L16550)
- [`image\gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L14302)
- [`image\gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L14307)
- [`image\gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L16555)
- [`image\gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L16560)
- [`image\gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L24498)
- [`image\gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L16565)
- [`image\gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L9410)
- [`image\gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L9415)
- [`image\gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L16570)
- [`image\gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L16575)
- [`image\gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L14312)
- [`image\gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L14317)
- [`image\gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L16580)
- [`image\gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L16585)
- [`image\gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L14335)
- [`image\gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L16666)
- [`image\gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L14625)
- [`image\gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L16671)
- [`image\gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L8660)
- [`image\gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L8665)
- [`image\gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L16590)
- [`image\gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L16595)
- [`image\gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L14596)
- [`image\gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L14601)
- [`image\gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L16600)
- [`image\gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L16605)
- [`image\gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L24527)
- [`image\gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L16610)
- [`image\gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L9520)
- [`image\gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L9525)
- [`image\gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L16615)
- [`image\gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L16620)
- [`image\gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L14606)
- [`image\gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L14611)
- [`image\gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L16625)
- [`image\gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L16630)
- [`image\gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L14630)
- [`image\gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L16676)
- [`image\gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L32182)
- [`image\gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L21817)
- [`image\gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L32187)
- [`image\gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L21822)
- [`image\gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L32192)
- [`image\gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L21827)
- [`image\gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L32197)
- [`image\gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L21832)
- [`image\gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L13130)
- [`image\gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L29629)
- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14046)
- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27717)
- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14375)
- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27730)
- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14411)
- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27742)
- [`image\gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L26065)
- [`image\gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L27102)
- [`image\gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L2993)
- [`image\gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L28684)
- [`image\gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L26070)
- [`image\gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L28689)
- [`image\gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L32646)
- [`image\gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L28694)
- [`image\gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L3480)
- [`image\gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L28699)
- [`image\gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L26075)
- [`image\gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L28704)
- [`image\gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L26080)
- [`image\gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L27107)
- [`image\gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L26091)
- [`image\gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L27112)
- [`image\gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L3004)
- [`image\gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L28709)
- [`image\gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L26096)
- [`image\gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26247)
- [`image\gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28167)
- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26212)
- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28150)
- [`image\gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26230)
- [`image\gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28172)
- [`image\gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26123)
- [`image\gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28184)
- [`image\gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26289)
- [`image\gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28195)
- [`image\gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L28714)
- [`image\gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L32657)
- [`image\gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L28719)
- [`image\gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L3491)
- [`image\gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L28724)
- [`image\gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L26101)
- [`image\gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L28729)
- [`image\gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L26106)
- [`image\gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L27117)
- [`image\gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L26176)
- [`image\gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L27122)
- [`image\gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L3016)
- [`image\gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L28734)
- [`image\gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L26181)
- [`image\gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L28739)
- [`image\gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L32669)
- [`image\gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L28744)
- [`image\gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L3503)
- [`image\gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L28749)
- [`image\gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L26186)
- [`image\gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L28754)
- [`image\gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L26191)
- [`image\gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L27127)
- [`image\gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L26260)
- [`image\gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L27132)
- [`image\gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L3029)
- [`image\gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L28759)
- [`image\gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L26265)
- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L26147)
- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28155)
- [`image\gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L26164)
- [`image\gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L28200)
- [`image\gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L28764)
- [`image\gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L32682)
- [`image\gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L28769)
- [`image\gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L3516)
- [`image\gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L28774)
- [`image\gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L26270)
- [`image\gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L28779)
- [`image\gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L26275)
- [`image\gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L27137)
- [`image\gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L5583)
- [`image\gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L32303)
- [`image\gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L16713)
- [`image\gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L32308)
- [`image\gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L16718)
- [`image\gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L32313)
- [`image\gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L16723)
- [`image\gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L32318)
- [`image\gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L16728)
- [`image\gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L5665)
- [`image\gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L5608)
- [`image\gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L5695)
- [`image\gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L5754)

<a id="family-textures-settings"></a>
### Color, sampling and environment settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `textures`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `alpha`, `red`, `green`, `blue` | Texture color-modulation factors. |
| `mode`, `face` | Blend/scale mode or selected face/texture-environment mode. |
| `n`, `priorities`, `points` | Texture count and priorities, color/control-point table or texture debug name. |

- [`image\gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L23164)
- [`image\gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23886)
- [`image\gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L22436)
- [`image\gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L23891)
- [`image\gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L5395)
- [`image\gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L5400)
- [`image\gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L5405)
- [`image\gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L11774)
- [`image\gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L19682)
- [`image\gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L21640)
- [`image\gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L17477)
- [`image\gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L21645)
- [`image\gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L19687)
- [`image\gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L21650)
- [`image\gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L29121)
- [`image\gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L31034)
- [`image\gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L29698)
- [`image\gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L30529)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer`, `memory`, `offset`, `size` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Sparse-texture region and whether its pages are committed or released. |

- [`image\gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L19655)
- [`image\gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L31930)
- [`image\gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31935)
- [`image\gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31940)
- [`image\gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L31945)
- [`image\gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23276)
- [`image\gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L23281)
- [`image\gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L23286)
- [`image\gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L9809)
- [`image\gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L9814)
- [`image\gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L9769)
- [`image\gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L19726)
- [`image\gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32086)
- [`image\gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32131)
- [`image\gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23300)
- [`image\gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L24322)
- [`image\gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L9832)
- [`image\gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L9790)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ref`, `target` | Equal-sized input images: GL_R8 or an EGLImage with a luminance plane. Dimensions are multiples of the motion-search block size. |
| `output` | GL_RGBA16F output texture with one texel per search block. R/G receives X/Y displacement in pixels. |
| `mask` | GL_R8UI texture matching output dimensions. Zero skips the corresponding block; a nonzero texel enables it. |

- [`image\gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L31287)
- [`image\gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L31300)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `u`, `v` | Two texture coordinates of the current vertex. The texture-matrix selection method takes no arguments. |

- [`image\gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L62962)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
